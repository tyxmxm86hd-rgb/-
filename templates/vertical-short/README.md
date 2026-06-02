# vertical-short 模版

这是 9:16 竖屏短视频模版，用于把 brief 和 timeline 转成 HyperFrames HTML composition，再交给 HyperFrames 与 FFmpeg 导出。

默认规格：

- 画幅：1080x1920
- 帧率：30fps
- 安全区：上下各预留 180px，避免字幕和平台 UI 冲突
- 结构：Hook / 重点信息 / 证明或展示 / CTA

工程生成后，主要编辑这些文件：

- `preproduction/script.md`：口播或字幕脚本
- `preproduction/storyboard.md`：分镜说明
- `timeline.json`：剪辑时间线
- `captions.srt`：字幕
- `composition.html`：HyperFrames 渲染入口
