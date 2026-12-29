# mujoco

Upstream: https://github.com/google-deepmind/mujoco

## 2026-12-29 audit

### 证据链接（2026-12-29 回填）

- 审计版本 release: https://github.com/google-deepmind/mujoco/releases/tag/4.2.0
- Windows 安装说明: https://github.com/google-deepmind/mujoco#installation
- 安装脚本: 无安装脚本
- 资产直链:
  - https://github.com/google-deepmind/mujoco/releases/download/4.2.0/mujoco-4.2.0-windows-x86_64.zip

- Version: 4.2.0
- Conclusion: fixed
- Changes: bin expanded from verified contents (studio + simulate), env_add_path bin, notes added.
- Official install: Prebuilt release zip from GitHub (Windows x86-64 only) is the recommended way; Python bindings via `pip install mujoco`. The zip is a library distribution: bin/ (simulate viewer, MuJoCo Studio), include/, lib/, model/.
- Install script notes: No installer script. Old manifest only shimmed bin/mujoco_studio.exe; verified zip contents and added the simulate viewer shim, env_add_path bin (so the DLLs beside the exes resolve) and notes that this is primarily a library - use pip for Python.
- Verified bin: `[["bin/mujoco_studio.exe", "mujoco_studio"], ["bin/simulate.exe", "simulate"]]`
- Verified extract_dir: `null`

### Assets

| filename | size (bytes) | sha256 | hash_source |
| --- | ---: | --- | --- |
| mujoco-4.2.0-windows-x86_64.zip | 21825434 | 3e423ba77687a34cdca54d25db443542708c746a46373e7e0673006c699872ff | download |

### File listing (top level / bin layer, truncated)

Asset `64bit` - 601 files total, showing first 60:

```text
bin\basic.exe
bin\compile.exe
bin\dependencies.exe
bin\mujoco.dll
bin\mujoco_filament.dll
bin\mujoco_studio.exe
bin\render.exe
bin\simulate.exe
bin\testspeed.exe
bin\assets\AtkinsonHyperlegibleMono-Regular.ttf
bin\assets\AtkinsonHyperlegibleNext[wght].ttf
bin\assets\decor.filamat
bin\assets\decor_fade.filamat
bin\assets\fontawesome-webfont.ttf
bin\assets\haze.filamat
bin\assets\ibl.ktx
bin\assets\outline_composite.filamat
bin\assets\outline_flatten.filamat
bin\assets\outline_jumpflood.filamat
bin\assets\pbr.filamat
bin\assets\pbr_packed.filamat
bin\assets\pbr_packed_reflect.filamat
bin\assets\pbr_packed_transparent.filamat
bin\assets\pbr_reflect.filamat
bin\assets\pbr_transparent.filamat
bin\assets\phong_2d.filamat
bin\assets\phong_2d_fade.filamat
bin\assets\phong_2d_uv.filamat
bin\assets\phong_2d_uv_fade.filamat
bin\assets\phong_2d_uv_reflect.filamat
bin\assets\phong_color.filamat
bin\assets\phong_color_fade.filamat
bin\assets\phong_color_reflect.filamat
bin\assets\phong_cube.filamat
bin\assets\phong_cube_fade.filamat
bin\assets\phong_cube_reflect.filamat
bin\assets\unlit_depth.filamat
bin\assets\unlit_segmentation.filamat
bin\assets\unlit_ui.filamat
bin\mujoco_plugin\actuator.dll
bin\mujoco_plugin\sdf_plugin.dll
bin\mujoco_plugin\sensor.dll
include\misc\
include\imconfig.h
include\imgui.h
include\imgui_internal.h
include\implot.h
include\implot_internal.h
include\imstb_rectpack.h
include\imstb_textedit.h
include\imstb_truetype.h
include\math\compiler.h
include\math\fast.h
include\math\half.h
include\math\mat2.h
include\math\mat3.h
include\math\mat4.h
include\math\mathfwd.h
include\math\norm.h
include\math\quat.h
```
