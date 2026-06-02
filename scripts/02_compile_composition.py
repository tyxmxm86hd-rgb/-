#!/usr/bin/env python3
import html
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def asset_path(project_slug, filename):
    if not filename:
        return ""
    project_asset = ROOT / "projects" / project_slug / "assets" / filename
    inbox_asset = ROOT / "inbox" / "assets" / filename
    if project_asset.exists():
        return f"assets/{filename}"
    if inbox_asset.exists():
        return f"../../inbox/assets/{filename}"
    return ""


def media_html(project_slug, scene):
    filename = scene.get("visual_asset", "")
    src = asset_path(project_slug, filename)
    if not src:
        label = html.escape(scene.get("notes") or scene.get("title") or "素材占位")
        return f'<div class="media placeholder">{label}</div>'
    suffix = Path(filename).suffix.lower()
    escaped = html.escape(src)
    if suffix in [".mp4", ".mov", ".webm", ".m4v"]:
        return f'<video class="media" src="{escaped}" muted playsinline></video>'
    if suffix in [".jpg", ".jpeg", ".png", ".webp", ".gif"]:
        return f'<img class="media" src="{escaped}" alt="">'
    return f'<div class="media placeholder">不支持的素材类型：{html.escape(filename)}</div>'


def audio_html(timeline):
    music = timeline.get("music") or {}
    filename = music.get("file") or ""
    if not filename:
        return ""
    src = asset_path("_unused", filename)
    if not src:
        inbox = ROOT / "inbox" / "assets" / filename
        if inbox.exists():
            src = f"../../inbox/assets/{filename}"
    if not src:
        return ""
    return f'    <audio src="{html.escape(src)}"></audio>\n'


def main():
    if len(sys.argv) != 2:
        print("Usage: python3 scripts/02_compile_composition.py <project_slug>", file=sys.stderr)
        return 2

    slug = sys.argv[1]
    project_dir = ROOT / "projects" / slug
    if not project_dir.exists():
        print(f"Project not found: {project_dir}", file=sys.stderr)
        return 1

    project = json.loads((project_dir / "project.json").read_text(encoding="utf-8"))
    timeline = json.loads((project_dir / "timeline.json").read_text(encoding="utf-8"))
    template = (ROOT / "templates" / "vertical-short" / "composition.template.html").read_text(encoding="utf-8")

    duration = float(timeline.get("duration_sec") or project.get("duration_sec") or 30)
    scenes_html = []
    for scene in timeline.get("scenes", []):
        start = float(scene.get("start", 0))
        scene_duration = float(scene.get("duration", 3))
        title = html.escape(scene.get("title", ""))
        caption = html.escape(scene.get("caption", ""))
        media = media_html(slug, scene)
        style = f"animation-delay:{start}s; animation-duration:{scene_duration}s;"
        scenes_html.append(f"""    <section class="scene" data-start="{start:g}" data-duration="{scene_duration:g}" style="{style}">
      {media}
      <div class="shade"></div>
      <div class="kicker">{title}</div>
      <div class="caption">{caption}</div>
    </section>""")

    output = (
        template
        .replace("{{TITLE}}", html.escape(project.get("title", slug)))
        .replace("{{DURATION}}", f"{duration:g}")
        .replace("{{SCENES}}", "\n".join(scenes_html))
        .replace("{{AUDIO}}", audio_html(timeline).rstrip())
    )
    (project_dir / "composition.html").write_text(output, encoding="utf-8")
    print(f"Composition written: projects/{slug}/composition.html")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
