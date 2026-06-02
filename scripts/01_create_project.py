#!/usr/bin/env python3
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def slugify(value):
    value = value.strip().lower()
    value = re.sub(r"[^a-z0-9\u4e00-\u9fff]+", "-", value)
    value = re.sub(r"-+", "-", value).strip("-")
    return value or "untitled-short"


def load_brief(path):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)


def write_json(path, data):
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def default_scenes(brief):
    duration = int(brief.get("duration_sec", 30))
    beats = brief.get("structure") or ["hook", "problem", "solution", "proof", "call_to_action"]
    count = max(1, len(beats))
    base = duration // count
    remainder = duration % count
    scenes = []
    start = 0
    for idx, beat in enumerate(beats):
        scene_duration = base + (1 if idx < remainder else 0)
        caption = brief.get("hook") if idx == 0 else beat.replace("_", " ")
        scenes.append({
            "id": f"s{idx + 1:02d}",
            "start": start,
            "duration": scene_duration,
            "title": beat.replace("_", " ").title(),
            "caption": caption,
            "visual_asset": "",
            "notes": f"围绕 {beat} 设计画面；由 Codex 根据 brief 和素材细化。"
        })
        start += scene_duration
    return scenes


def srt_time(seconds):
    millis = int(round(seconds * 1000))
    h = millis // 3_600_000
    millis %= 3_600_000
    m = millis // 60_000
    millis %= 60_000
    s = millis // 1000
    ms = millis % 1000
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def captions_from_scenes(scenes):
    blocks = []
    for idx, scene in enumerate(scenes, start=1):
        start = float(scene["start"])
        end = start + float(scene["duration"])
        caption = scene.get("caption") or scene.get("title") or ""
        blocks.append(f"{idx}\n{srt_time(start)} --> {srt_time(end)}\n{caption}\n")
    return "\n".join(blocks)


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/01_create_project.py inbox/briefs/my-video.json", file=sys.stderr)
        return 2

    brief_path = Path(sys.argv[1])
    if not brief_path.is_absolute():
        brief_path = ROOT / brief_path
    if not brief_path.exists():
        print(f"Brief not found: {brief_path}", file=sys.stderr)
        return 1

    brief = load_brief(brief_path)
    slug = slugify(brief.get("project_slug") or brief.get("title") or brief_path.stem)
    project_dir = ROOT / "projects" / slug
    project_dir.mkdir(parents=True, exist_ok=True)
    (project_dir / "assets").mkdir(exist_ok=True)
    (project_dir / "preproduction").mkdir(exist_ok=True)
    (project_dir / "renders").mkdir(exist_ok=True)

    shutil.copy2(brief_path, project_dir / "brief.json")

    template = json.loads((ROOT / "templates" / "vertical-short" / "template.json").read_text(encoding="utf-8"))
    project = {
        "slug": slug,
        "title": brief.get("title", slug),
        "created_at": datetime.now().isoformat(timespec="seconds"),
        "template": "vertical-short",
        "width": template["width"],
        "height": template["height"],
        "fps": int(brief.get("export", {}).get("fps", template["fps"])),
        "duration_sec": int(brief.get("duration_sec", template["default_duration_sec"])),
        "source_brief": str(brief_path.relative_to(ROOT))
    }
    write_json(project_dir / "project.json", project)

    scenes = default_scenes(brief)
    timeline = {
        "duration_sec": project["duration_sec"],
        "fps": project["fps"],
        "scenes": scenes,
        "music": brief.get("music", {"file": "", "style": ""})
    }
    write_json(project_dir / "timeline.json", timeline)

    script_md = f"""# {project["title"]} 脚本

> 这是自动创建的初稿骨架。让 Codex 根据 `brief.json` 和素材继续细化。

## 核心信息

{brief.get("core_message", "")}

## 字幕/口播草案

"""
    for scene in scenes:
        script_md += f"- {scene['start']:>2}s-{scene['start'] + scene['duration']:>2}s｜{scene['caption']}\n"
    (project_dir / "preproduction" / "script.md").write_text(script_md, encoding="utf-8")

    storyboard_md = f"""# {project["title"]} 分镜

| 镜头 | 时间 | 画面 | 字幕 | 备注 |
| --- | ---: | --- | --- | --- |
"""
    for scene in scenes:
        storyboard_md += (
            f"| {scene['id']} | {scene['start']}s-{scene['start'] + scene['duration']}s | "
            f"{scene['title']} | {scene['caption']} | {scene['notes']} |\n"
        )
    (project_dir / "preproduction" / "storyboard.md").write_text(storyboard_md, encoding="utf-8")
    (project_dir / "preproduction" / "voiceover.md").write_text("# 口播\n\n按 brief 设置，当前默认无需配音。\n", encoding="utf-8")
    (project_dir / "preproduction" / "asset-needs.md").write_text("# 素材检查\n\n请让 Codex 根据 brief 和 `inbox/assets` 检查素材是否齐全。\n", encoding="utf-8")
    (project_dir / "captions.srt").write_text(captions_from_scenes(scenes), encoding="utf-8")

    prompt = f"""# Codex 执行入口

请读取本工程并直接完成短视频制作：

- 工程：`projects/{slug}`
- brief：`projects/{slug}/brief.json`
- 脚本提示词：`prompts/01-script.md`
- 分镜提示词：`prompts/02-storyboard.md`
- 剪辑导出提示词：`prompts/03-edit-and-export.md`

执行目标：

1. 根据 brief 和素材完善 `preproduction/script.md`。
2. 完善 `preproduction/storyboard.md`。
3. 更新 `timeline.json` 与 `captions.srt`。
4. 运行 `python3 scripts/02_compile_composition.py {slug}`。
5. 如环境已安装，运行 `bash scripts/03_render_hyperframes.sh {slug}` 和 `bash scripts/04_export_ffmpeg.sh {slug}`。
6. 最终成片输出到 `exports/{slug}.mp4`。
"""
    (project_dir / "prompt_for_codex.md").write_text(prompt, encoding="utf-8")

    print(f"Project created: projects/{slug}")
    print(f"Next: python3 scripts/02_compile_composition.py {slug}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
