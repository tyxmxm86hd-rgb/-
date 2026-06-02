# Codex 剪辑与导出提示词

读取当前项目的 `timeline.json`、`captions.srt` 和素材清单，完成：

1. 运行 `scripts/02_compile_composition.py <project_slug>` 生成 `composition.html`。
2. 使用 HyperFrames 渲染工程预览 MP4。
3. 使用 FFmpeg 做最终封装、音频混合、字幕烧录或压制。
4. 把成片输出到 `exports/<project_slug>.mp4`。

质量检查：

- 画幅必须是 1080x1920。
- 字幕不能超出安全区。
- 所有字幕时间码必须递增。
- 视频总时长和 brief 的 `duration_sec` 误差不超过 0.5 秒。
- 导出后运行 `ffprobe` 验证分辨率、时长、音频流。
