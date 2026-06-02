# Codex 分镜提示词

读取当前项目的 `brief.json` 和 `preproduction/script.md`，输出：

1. `preproduction/storyboard.md`：每个镜头的画面、动作、字幕、声音说明。
2. `timeline.json`：可被脚本读取的剪辑时间线。
3. `captions.srt`：与 timeline 匹配的字幕文件。

`timeline.json` 必须使用这个结构：

```json
{
  "duration_sec": 30,
  "fps": 30,
  "scenes": [
    {
      "id": "s01",
      "start": 0,
      "duration": 4,
      "title": "Hook",
      "caption": "第一句字幕",
      "visual_asset": "",
      "notes": "画面说明"
    }
  ],
  "music": {
    "file": "",
    "style": "clean upbeat"
  }
}
```

要求：

- `start + duration` 不要超过总时长。
- 所有 scene 首尾相接，不留空。
- 有素材文件时，`visual_asset` 填 `inbox/assets` 里的文件名。
- 没有素材时留空，渲染时会使用占位画面。
