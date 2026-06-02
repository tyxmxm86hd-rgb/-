# Codex 短视频脚本提示词

读取当前项目的 `brief.json`，输出：

1. `preproduction/script.md`：完整短视频文案，按时间段拆分。
2. `preproduction/voiceover.md`：如 brief 需要配音，写出口播稿；否则写“无需配音”。
3. `preproduction/asset-needs.md`：列出素材缺口和替代方案。

要求：

- 总时长严格贴合 brief 的 `duration_sec`。
- 开头 3 秒必须直接承接 brief 的 `hook`。
- 每 4-7 秒给一个明确的信息推进。
- 字幕句子要短，优先 8-18 个中文字。
- 不要写空泛形容词，能具体就具体。
