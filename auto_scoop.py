#!/usr/bin/env python3
"""
自动从 GitHub Trending 发现热门仓库，过滤非软件项目，
仅挑选 Windows 安装包/压缩包，利用已有哈希，生成 Scoop manifest。
"""

import os
import re
import json
import hashlib
import sys
import tarfile
import tempfile
import time
import zipfile
from datetime import timezone, datetime
from collections import defaultdict
from pathlib import Path

import requests
from pyquery import PyQuery as pq

GITHUB_API = "https://api.github.com"
BASE_URL = "https://github.com/trending"
HEADERS = {"Accept": "application/vnd.github.v3+json"}

BUCKET_SUBDIR = "bucket"

# 下载验证上限（与 AGENTS.md 审核口径一致）：超限资产不下载、不生成，
# 避免生成器把没验证过的 manifest 写进 bucket。
MAX_ASSET_BYTES = 2 * 1024 * 1024 * 1024  # 2GB (runner ~14GB disk; one asset at a time, deleted after verify)

SKIP_LANGUAGES = {
    "markdown", "html", "css", "shell", "dockerfile",
    "makefile", "roff", "tex", "powershell",
}

SKIP_TOPICS = {"awesome-list", "cheatsheet", "config", "dotfiles"}

VARIANT_KEYWORDS = ["desktop", "client", "server", "lite", "console"]

NON_WINDOWS_TERMS = [
    "darwin", "mac", "linux", "android", "ios",
    "freebsd", "openbsd", "solaris", "aix", "hpux",
    "snap", "appimage", "flatpak"
]


def get_token():
    return os.environ.get("GITHUB_TOKEN")


def api_get(url, token):
    headers = HEADERS.copy()
    if token:
        headers["Authorization"] = f"token {token}"
    try:
        resp = requests.get(url, headers=headers, timeout=30)
        resp.raise_for_status()
        return resp.json()
    except requests.exceptions.HTTPError as e:
        print(f"  ⚠️ API 请求失败 ({e.response.status_code}): {url}")
        return None
    except Exception as e:
        print(f"  ⚠️ 请求异常: {e}")
        return None


def fetch_trending_repos(periods):
    all_repos = set()
    for period in periods:
        url = f"{BASE_URL}?since={period}"
        print(f"  📡 正在抓取: {url}")
        try:
            resp = requests.get(url, timeout=30)
            resp.raise_for_status()
        except Exception as e:
            print(f"    ⚠️ 抓取失败: {e}")
            continue

        doc = pq(resp.text)
        count = 0
        for article in doc("article.Box-row").items():
            h2 = article("h2 a")
            if h2:
                text = h2.text().strip().replace(" ", "").replace("\n", "")
                if "/" in text:
                    all_repos.add(text)
                    count += 1
        print(f"    获取到 {count} 个仓库")
    return list(all_repos)


def get_repo_info(owner, repo, token):
    url = f"{GITHUB_API}/repos/{owner}/{repo}"
    return api_get(url, token)


def is_software_project(repo_info):
    if not repo_info:
        return False
    language = (repo_info.get("language") or "").lower()
    if language in SKIP_LANGUAGES:
        print(f"    🚫 语言排除 ({language})")
        return False
    topics = [t.lower() for t in repo_info.get("topics", [])]
    if any(t in SKIP_TOPICS for t in topics):
        print(f"    🚫 主题排除")
        return False
    if repo_info.get("archived", False):
        print("    🚫 已归档")
        return False
    return True


def get_latest_release(owner, repo, token):
    url = f"{GITHUB_API}/repos/{owner}/{repo}/releases/latest"
    return api_get(url, token)


def is_windows_asset(name):
    name_lower = name.lower()
    # 源码包不是 Windows 应用（如 techo5 的 *-source.tar.gz、xgboost 的
    # *-src-*.tar.gz 被误判为 64bit，盖过了真正的 windows-amd64.exe）；
    # resource/sourcery 之类不误伤
    if re.search(r"(^|[-_.])(sources?|src)([-_.]|$)", name_lower):
        return False
    for term in NON_WINDOWS_TERMS:
        if term in name_lower:
            return False
    win_exts = (".exe", ".msi", ".msix", ".appx", ".zip", ".7z", ".tar.gz", ".tar.xz", ".tgz")
    return name_lower.endswith(win_exts)


def classify_arch(asset_name):
    name = asset_name.lower()
    # 64 位标记必须先判：x86_64 包含 x86，先判 x86 会误判为 32bit；
    # arm 用词边界，避免误伤 alarm 之类含 arm 子串的词
    if any(k in name for k in ("arm64", "aarch64")) or re.search(r"(?<![a-z])arm(?![a-z])", name):
        return "arm64"
    if any(k in name for k in ("amd64", "x86_64", "x64", "win64", "64bit", "64-bit")):
        return "64bit"
    if any(k in name for k in ("i686", "i386", "386", "x86", "win32", "32bit", "32-bit")):
        return "32bit"
    return "64bit"


def normalize_version(tag_name):
    version = tag_name.rsplit("/", 1)[-1]
    return version[1:] if version.lower().startswith("v") else version


def extract_hash_map_from_assets(assets):
    hash_map = {}
    for a in assets:
        name = a["name"].lower()
        if name.endswith((".sha256", ".sha256sum", ".sha256.txt", ".sha256sums")):
            print(f"  🔑 发现哈希文件: {a['name']}")
            try:
                resp = requests.get(a["browser_download_url"], timeout=30)
                resp.raise_for_status()
                content = resp.text
            except Exception as e:
                print(f"    ⚠️ 下载哈希文件失败: {e}")
                continue

            for line in content.splitlines():
                line = line.strip()
                if not line:
                    continue
                parts = line.split()
                if len(parts) >= 2:
                    h = parts[0].lower()
                    if re.fullmatch(r"[0-9a-f]{64}", h):
                        fname = parts[-1].strip("*")
                        hash_map[fname.lower()] = h
    return hash_map


def archive_has_windows_exe(path, filename):
    """压缩包内是否有 Windows 可执行文件。True/False 可判定，None 无法判定（如 7z）。
    仅凭 .zip/.tar.gz 扩展名不能证明是 Windows 应用：bootstrap 的 CSS/JS dist 包、
    NOCA 的 skill/文档 tar 包都曾因此被误收（2026-12-24 PR #165 审核）。"""
    lower = filename.lower()
    try:
        if lower.endswith(".exe"):
            return True
        if lower.endswith(".zip"):
            with zipfile.ZipFile(path) as zf:
                names = zf.namelist()
        elif lower.endswith((".tar.gz", ".tar.xz", ".tgz")):
            with tarfile.open(path) as tf:
                names = tf.getnames()
        else:
            return None
    except Exception as e:
        print(f"    ⚠️ 无法列出压缩包内容 ({e})，按未知处理: {filename}")
        return None
    return any(_is_plausible_windows_exe(n) for n in names)


# 包内深处第三方/测试目录里的 exe/bat 不能证明这是 Windows 应用：
# n8n-assistant tar 包只有 node_modules/ssh2/util/pagent.exe，
# xgboost-src 源码包只有 dmlc-core/tracker/yarn/build.bat（2026-12-25 PR #166），
# or-tools 源码包只有 tools/make.exe 与 tools/win/*.exe 辅助工具（2026-12-28 PR #168）。
_JUNK_DIRS = {"node_modules", ".git", ".github", "__pycache__",
              "test", "tests", "example", "examples", "tools",
              "vendor", "third_party", "third-party", "deps"}


def _is_plausible_windows_exe(name):
    parts = [p for p in name.replace("\\", "/").split("/") if p not in ("", ".")]
    if not parts:
        return False
    if any(p.lower() in _JUNK_DIRS for p in parts[:-1]):
        return False
    lower = parts[-1].lower()
    if lower.endswith(".exe"):
        # 只认根目录/应用顶层/其 bin 子目录（深度<=3）的 exe，
        # 深处的多半是源码树里的辅助工具或第三方组件
        return len(parts) <= 3
    # .bat/.cmd 只认根目录或应用顶层目录下的启动脚本，深处的多半是构建脚本
    if lower.endswith((".bat", ".cmd")):
        return len(parts) <= 2
    return False


def archive_windows_exes(path, filename):
    """包内可信 Windows exe 的相对路径列表；无法列包（如 .7z）返回 None。
    验证不了就不生成 manifest（AGENTS.md：bin 必须解包确认真实存在）。"""
    lower = filename.lower()
    try:
        if lower.endswith(".exe"):
            return [filename]
        if lower.endswith(".zip"):
            with zipfile.ZipFile(path) as zf:
                names = zf.namelist()
        elif lower.endswith((".tar.gz", ".tar.xz", ".tgz")):
            with tarfile.open(path) as tf:
                names = tf.getnames()
        else:
            return None
    except Exception as e:
        print(f"    ⚠️ 无法列出压缩包内容 ({e})，按未验证处理: {filename}")
        return None
    return [n.replace("\\", "/") for n in names
            if n.lower().endswith(".exe") and _is_plausible_windows_exe(n)]


def archive_file_list(path, filename):
    """包内完整文件列表（写 audit 草稿用，避免审核时重新下载）。
    单 exe 返回 [filename]；无法列包返回 None。"""
    lower = filename.lower()
    try:
        if lower.endswith(".exe"):
            return [filename]
        if lower.endswith(".zip"):
            with zipfile.ZipFile(path) as zf:
                return [n.replace("\\", "/") for n in zf.namelist() if not n.endswith("/")]
        if lower.endswith((".tar.gz", ".tar.xz", ".tgz")):
            with tarfile.open(path) as tf:
                return [n.replace("\\", "/") for n in tf.getnames()]
    except Exception:
        return None
    return None


def pick_bin(exes, app_name):
    """从包内 exe 里挑主程序：优先文件名与 app 名相关、路径最浅的。"""
    if not exes:
        return None
    def score(p):
        stem = Path(p).stem.lower()
        match = 0 if (app_name.lower() in stem or stem in app_name.lower()) else 1
        return (match, p.count("/"), len(p))
    return sorted(exes, key=score)[0]


def arch_matches_asset(arch, asset_name):
    """架构标注必须与资产名一致：名字里有冲突标记就拒绝，
    没有任何架构标记的资产不猜（默认 64bit 正是 ai-memory 类错误的来源）。"""
    name = asset_name.lower()
    has64 = any(k in name for k in ("amd64", "x86_64", "x64", "win64", "64bit", "64-bit"))
    has32 = any(k in name for k in ("i686", "i386", "win32", "32bit", "32-bit")) \
        or bool(re.search(r"(?<![0-9a-z])386(?![0-9])", name))
    hasarm = any(k in name for k in ("arm64", "aarch64")) \
        or bool(re.search(r"(?<![a-z])arm(?![a-z])", name))
    if arch == "64bit":
        return has64 and not has32 and not hasarm
    if arch == "32bit":
        return has32 and not has64 and not hasarm
    if arch == "arm64":
        return hasarm and not has64 and not has32
    return False


def get_sha256(url, filename, hash_map, app_name, asset_size=None):
    """下载资产验证，返回 (sha256, 包内主程序 exe 相对路径, 包内文件列表)。
    超限/下载失败/哈希不符/包内无可信 exe/无法解包验证 → (None, None, None)，
    调用方跳过该架构，绝不生成未验证的 manifest。
    即使已有哈希文件也要下载验包内容，否则无 exe 的 dist/文档包会被误收。"""
    if asset_size and asset_size > MAX_ASSET_BYTES:
        print(f"    🚫 资产 {asset_size // 1048576}MB 超过 {MAX_ASSET_BYTES // 1048576}MB 验证上限，跳过: {filename}")
        return None, None, None
    print(f"  ⬇️ 下载计算哈希并验包: {url}")
    try:
        resp = requests.get(url, stream=True, timeout=60)
        resp.raise_for_status()
    except Exception as e:
        print(f"    ❌ 下载失败: {e}")
        return None, None, None
    hasher = hashlib.sha256()
    fd, tmp_path = tempfile.mkstemp()
    try:
        total = 0
        with os.fdopen(fd, "wb") as f:
            for chunk in resp.iter_content(chunk_size=1024*1024):
                total += len(chunk)
                if total > MAX_ASSET_BYTES:
                    print(f"    🚫 下载超过验证上限，跳过: {filename}")
                    return None, None, None
                f.write(chunk)
                hasher.update(chunk)
        sha = hasher.hexdigest()
        expected = hash_map.get(filename.lower())
        if expected and expected != sha:
            print(f"    ❌ 哈希与上游哈希文件不一致，跳过: {filename}")
            return None, None, None
        exes = archive_windows_exes(tmp_path, filename)
        if not exes:
            print(f"    🚫 包内无可信 Windows exe 或无法解包验证，不收: {filename}")
            return None, None, None
        return sha, pick_bin(exes, app_name), archive_file_list(tmp_path, filename)
    except Exception as e:
        print(f"    ❌ 处理下载内容失败: {e}")
        return None, None, None
    finally:
        if os.path.exists(tmp_path):
            os.unlink(tmp_path)


def decide_manifest_name(repo, asset_name):
    stem = Path(asset_name).stem.lower()
    if re.search(r'\bportable\b', stem):
        return f"{repo}-portable"
    for kw in VARIANT_KEYWORDS:
        if re.search(r'\b' + re.escape(kw) + r'\b', stem):
            if kw not in repo.lower():
                return f"{repo}-{kw}"
    return repo


def is_installer_asset(name):
    """安装器资产：msi/msix/appx，或文件名带 setup/install 的 exe。
    这类资产的静默参数因打包工具而异（NSIS /S、Inno /VERYSILENT、MSI 参数），
    猜错就弹向导或装失败，因此一律不收，只收 portable。"""
    lower = name.lower()
    if lower.endswith((".msi", ".msix", ".appx")):
        return True
    return lower.endswith(".exe") and bool(re.search(r"setup|install", lower))


def choose_best_asset_for_arch(assets_list):
    # 只选 portable：优先压缩包，其次单 exe（无 setup/install 字样）
    for a in assets_list:
        if a["name"].lower().endswith((".zip", ".7z", ".tar.gz", ".tar.xz", ".tgz")):
            return a
    for a in assets_list:
        if a["name"].lower().endswith(".exe") and not is_installer_asset(a["name"]):
            return a
    return None


def generate_manifest(app_name, version, assets_info, description, homepage, tag_name=None, license_spdx=None):
    # repo_info["license"]["spdx_id"] from the GitHub API; "NOASSERTION"/missing
    # means GitHub could not detect a license, keep "unknown" rather than guess.
    if not license_spdx or license_spdx == "NOASSERTION":
        license_spdx = "unknown"
    manifest = {
        "version": version,
        "description": description,
        "homepage": homepage,
        "license": license_spdx,
    }
    if not assets_info:
        return None

    def make_entry(asset, sha, bin_path):
        # 不猜 installer 静默参数、不写空 extract_dir；bin 是下载解包后
        # 确认真实存在的主程序 exe（见 get_sha256）。
        # 单 exe portable：用 #/ 片段把下载重命名为 <app>.exe，
        # 这样 bin 稳定、autoupdate 换版本后 shim 不失效。
        url = asset["browser_download_url"]
        entry = {"url": url, "hash": f"sha256:{sha}"}
        if asset["name"].lower().endswith(".exe"):
            entry["url"] = f"{url}#/{app_name}.exe"
            entry["bin"] = f"{app_name}.exe"
        else:
            entry["bin"] = bin_path
        return entry

    if len(assets_info) == 1 and next(iter(assets_info)) == "64bit":
        arch, (asset, sha, bin_path, _listing) = next(iter(assets_info.items()))
        manifest.update(make_entry(asset, sha, bin_path))
    else:
        # 单个 arm64/32bit 资产也必须写 architecture，否则 Scoop 会把
        # arm64 二进制当默认架构装到 x64 机器上（如 hugo 2026-12-25 PR #166）
        manifest["architecture"] = {
            arch: make_entry(asset, sha, bin_path)
            for arch, (asset, sha, bin_path, _listing) in assets_info.items()
        }

    # checkver/autoupdate：仅当能可靠推导时才加，避免生成坏的更新模板。
    # 条件：homepage 是 GitHub 仓库、version 是纯数字点分版本、
    # tag 是 v<version> 或 <version>、每个 url 都含 version 可替换为 $version。
    urls = []
    if "url" in manifest:
        urls = [manifest["url"]]
    else:
        urls = [e["url"] for e in manifest["architecture"].values()]
    if (re.fullmatch(r"https://github\.com/[^/]+/[^/]+/?", homepage or "")
            and re.fullmatch(r"\d+(\.\d+)+([-.+][0-9A-Za-z.-]+)?", version or "")
            and (tag_name is None or tag_name in (version, "v" + version, "V" + version))
            and all(version in u for u in urls)):
        manifest["checkver"] = {"github": homepage}
        if "url" in manifest:
            manifest["autoupdate"] = {"url": manifest["url"].replace(version, "$version")}
        else:
            manifest["autoupdate"] = {"architecture": {
                arch: {"url": e["url"].replace(version, "$version")}
                for arch, e in manifest["architecture"].items()}}
    return manifest


def is_existing(repo_full, bucket_subdir):
    # Scan deprecated/ too: a retired app must not be re-added (it may also
    # collide case-insensitively with a live manifest on Windows).
    dirs = [bucket_subdir, bucket_subdir.parent / "deprecated"]
    files = [f for d in dirs if d.exists() for f in d.glob("*.json")]
    for f in files:
        try:
            with open(f, "r", encoding="utf-8") as fh:
                data = json.load(fh)
            if "homepage" in data and repo_full in data["homepage"]:
                return f.stem
            if "url" in data and repo_full in data["url"]:
                return f.stem
            for arch in data.get("architecture", {}).values():
                if "url" in arch and repo_full in arch["url"]:
                    return f.stem
        except Exception:
            continue
    return None



AUDIT_LISTING_LIMIT = 200


def write_audit_draft(repo_root, app_name, homepage, version, release, assets_info):
    """生成器下载验证时同步写 audit/<app>.md 草稿：文件列表/hash/证据链接
    都记下来，审核时版本未变就不用重新下载。已有报告则在标题后追加新记录。"""
    audit_dir = repo_root / "audit"
    audit_dir.mkdir(exist_ok=True)
    today = datetime.now(timezone.utc).strftime("%Y-%m-%d")
    lines = [f"## {today} — 生成器草稿，待审核补安装说明解读", ""]
    lines.append("### 证据链接")
    lines.append("")
    lines.append(f"- 审计版本 release: {release.get('html_url', homepage)}")
    lines.append("- Windows 安装说明: 待审核补（生成器未解读上游 README/安装脚本）")
    lines.append("- 资产直链:")
    for arch, (asset, sha, bin_path, listing) in sorted(assets_info.items()):
        lines.append(f"  - {asset['browser_download_url']}")
    lines.append("")
    lines.append(f"- Version: {version}")
    lines.append("- Conclusion: **generator draft** — 下载验证通过，待人工审核（安装脚本/官方安装方式/persist 等未解读）")
    lines.append("- Assets (downloaded, sha256 measured):")
    for arch, (asset, sha, bin_path, listing) in sorted(assets_info.items()):
        lines.append(f"  - `{asset['name']}` ({arch}, {asset.get('size')} bytes, sha256 `{sha}`, hash_source: download)")
    for arch, (asset, sha, bin_path, listing) in sorted(assets_info.items()):
        if listing:
            shown = listing[:AUDIT_LISTING_LIMIT]
            trunc = f"，截断显示前 {AUDIT_LISTING_LIMIT} 个" if len(listing) > AUDIT_LISTING_LIMIT else ""
            lines.append(f"- File listing ({arch}, total_files={len(listing)}{trunc}):")
            for name in shown:
                lines.append(f"  - `{name}`")
        else:
            lines.append(f"- File listing ({arch}): 无法列包")
        lines.append(f"- bin ({arch}): `{bin_path}`")
    lines.append("")
    record = "\n".join(lines) + "\n"

    audit_file = audit_dir / f"{app_name}.md"
    if audit_file.exists():
        old = audit_file.read_text(encoding="utf-8")
        # 插到标题行之后、已有记录之前（新记录在最上）
        m = re.match(r"(# [^\n]*\n)", old)
        if m:
            new = old[:m.end()] + "\n" + record + "\n" + old[m.end():].lstrip("\n")
        else:
            new = record + "\n" + old
        audit_file.write_text(new, encoding="utf-8")
    else:
        audit_file.write_text(f"# {app_name}\n\nUpstream: {homepage}\n\n" + record, encoding="utf-8")
    print(f"📝 已写 audit 草稿 audit/{app_name}.md")


def main():
    repo_root = Path.cwd()
    bucket_dir = repo_root / BUCKET_SUBDIR
    bucket_dir.mkdir(exist_ok=True)

    token = get_token()
    periods_str = os.environ.get("TRENDING_PERIODS", "daily,weekly,monthly")
    periods = [p.strip() for p in periods_str.split(",") if p.strip()]

    print(f"🌐 抓取 GitHub Trending (周期: {', '.join(periods)}) ...")
    trending = fetch_trending_repos(periods)
    print(f"📊 去重后共 {len(trending)} 个热门仓库")

    max_new = int(os.environ.get("MAX_APPS", "0"))  # 0 = no daily cap
    added = 0

    for repo_full in trending:
        if max_new and added >= max_new:
            break

        try:
            existing = is_existing(repo_full, bucket_dir)
            if existing:
                print(f"⏭️  {repo_full} 已存在 ({existing})")
                continue

            print(f"\n🔍 检查新项目: {repo_full}")
            owner, repo = repo_full.split("/")

            repo_info = get_repo_info(owner, repo, token)
            if not repo_info:
                print("  无法获取仓库信息，跳过")
                continue
            if not is_software_project(repo_info):
                continue

            release = get_latest_release(owner, repo, token)
            if not release:
                print("  无法获取 release，跳过")
                continue

            version = normalize_version(release["tag_name"])
            assets = release.get("assets", [])
            if not assets:
                print("  无发布资产，跳过")
                continue

            hash_map = extract_hash_map_from_assets(assets)

            # 挑选 Windows 资产
            candidates = []
            for a in assets:
                name = a["name"]
                if is_windows_asset(name) and "checksum" not in name.lower() and "sha" not in name.lower():
                    if is_installer_asset(name):
                        print(f"    🚫 安装器资产不收 (portable-only): {name}")
                        continue
                    candidates.append(a)

            if not candidates:
                print("  无 portable Windows 资产，跳过")
                continue

            # 按 manifest 名和架构分组
            manifest_groups = defaultdict(lambda: defaultdict(list))
            for a in candidates:
                mname = decide_manifest_name(repo, a["name"])
                arch = classify_arch(a["name"])
                manifest_groups[mname][arch].append(a)

            description = (repo_info.get("description") or "")[:200]
            homepage = repo_info.get("html_url") or f"https://github.com/{owner}/{repo}"

            for mname, arch_dict in manifest_groups.items():
                assets_info = {}
                for arch, asset_list in arch_dict.items():
                    best = choose_best_asset_for_arch(asset_list)
                    if best is None:
                        continue
                    if not arch_matches_asset(arch, best["name"]):
                        print(f"    🚫 架构 {arch} 与资产名不一致或无架构标记，不猜，跳过: {best['name']}")
                        continue
                    sha, bin_path, listing = get_sha256(best["browser_download_url"], best["name"],
                                               hash_map, mname, best.get("size"))
                    if sha is None or not bin_path:
                        print(f"    ⚠️ 下载验证未通过，跳过架构 {arch} 的 {best['name']}")
                        continue
                    assets_info[arch] = (best, sha, bin_path, listing)

                if not assets_info:
                    print(f"  ⚠️ 无有效哈希，跳过 manifest: {mname}")
                    continue

                # 修正：去掉多余的 None 参数
                manifest = generate_manifest(mname, version, assets_info, description, homepage, release.get("tag_name"), (repo_info.get("license") or {}).get("spdx_id"))
                if not manifest:
                    continue

                manifest_file = bucket_dir / f"{mname}.json"
                if manifest_file.exists():
                    print(f"⏭️  {manifest_file.name} 已存在，跳过")
                    continue
                with open(manifest_file, "w", encoding="utf-8") as f:
                    json.dump(manifest, f, indent=4, ensure_ascii=False)
                    f.write("\n")
                print(f"✅ 已生成 {manifest_file.relative_to(repo_root)}")
                write_audit_draft(repo_root, mname, homepage, version, release, assets_info)
                added += 1
                time.sleep(0.5)

        except Exception as e:
            print(f"  ❌ 处理仓库 {repo_full} 时发生未预期错误: {e}")
            continue

    if added > 0:
        print(f"\n🎉 共生成 {added} 个新 manifest，等待 Git 操作。")
    else:
        print("没有添加新应用。")


if __name__ == "__main__":
    main()
