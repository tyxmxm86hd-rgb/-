# Codex 执行入口

请读取本工程并直接完成短视频制作：

- 工程：`projects/sample-vertical-short`
- brief：`projects/sample-vertical-short/brief.json`
- 脚本提示词：`prompts/01-script.md`
- 分镜提示词：`prompts/02-storyboard.md`
- 剪辑导出提示词：`prompts/03-edit-and-export.md`

执行目标：

1. 根据 brief 和素材完善 `preproduction/script.md`。
2. 完善 `preproduction/storyboard.md`。
3. 更新 `timeline.json` 与 `captions.srt`。
4. 运行 `python3 scripts/02_compile_composition.py sample-vertical-short`。
5. 如环境已安装，运行 `bash scripts/03_render_hyperframes.sh sample-vertical-short` 和 `bash scripts/04_export_ffmpeg.sh sample-vertical-short`。
6. 最终成片输出到 `exports/sample-vertical-short.mp4`。
