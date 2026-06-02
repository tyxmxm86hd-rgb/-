# Codex + HyperFrames + FFmpeg 短视频自动剪辑工作流

目标：以后只需要填写一份 brief，把素材放入 `inbox/assets`，即可让 Codex 生成脚本、分镜、字幕、HyperFrames composition，并通过 FFmpeg 导出成片。

## 目录

- `inbox/assets/`：原始素材。
- `inbox/briefs/`：视频 brief。
- `projects/`：每条视频的独立工程。
- `templates/vertical-short/`：9:16 竖屏短视频模版。
- `exports/`：成片导出位置。
- `scripts/`：自动化脚本。
- `workflow/`：工作流说明。
- `prompts/`：给 Codex 使用的提示词模版。

## 第一次使用

1. 安装依赖：

```bash
bash scripts/setup_macos.sh
```

如果你更喜欢全局安装 HyperFrames，也可以使用 `npm install -g hyperframes`。

2. 复制并填写 brief：

```bash
cp inbox/briefs/brief-template.json inbox/briefs/my-video.json
```

3. 把素材放进：

```bash
inbox/assets/
```

4. 创建独立工程：

```bash
python3 scripts/01_create_project.py inbox/briefs/my-video.json
```

5. 让 Codex 执行：

```text
请读取 projects/my-video/prompt_for_codex.md，并直接完成这条视频的脚本、分镜、字幕、剪辑和导出。
```

## 手动脚本链路

```bash
bash scripts/00_check_environment.sh
python3 scripts/01_create_project.py inbox/briefs/sample-vertical-short.json
python3 scripts/02_compile_composition.py sample-vertical-short
bash scripts/03_render_hyperframes.sh sample-vertical-short
bash scripts/04_export_ffmpeg.sh sample-vertical-short
```

安装 npm 依赖后，也可以使用：

```bash
npm run check
npm run workflow -- inbox/briefs/sample-vertical-short.json
```

如果 `hyperframes` 或 `ffmpeg` 尚未安装，前两个 Python 步骤仍可运行，用于完成工程和 HTML composition 的搭建。
