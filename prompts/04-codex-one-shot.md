# 一次性执行提示词

你是我的短视频自动剪辑助手。请读取 `projects/<project_slug>/brief.json` 和素材目录，完成脚本、分镜、字幕、HyperFrames composition、渲染和导出。

执行顺序：

1. 检查素材是否存在，缺失时先用占位画面完成工程。
2. 生成或更新 `preproduction/script.md`。
3. 生成或更新 `preproduction/storyboard.md`。
4. 生成或更新 `timeline.json` 和 `captions.srt`。
5. 运行 `scripts/02_compile_composition.py <project_slug>`。
6. 如果本机已安装 HyperFrames 和 FFmpeg，导出到 `exports/<project_slug>.mp4`。
7. 报告缺失素材、导出结果和下一步建议。

不要只给方案，直接改文件并执行可执行步骤。
