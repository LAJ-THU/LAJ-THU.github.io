#!/usr/bin/env python3
"""
Feishu -> Hugo One-Click Importer for BlueArctic (蓝极)

Supports:
  1. Feishu exported .zip archive (Markdown + images)
  2. Extracted folder containing .md + images, or a single .md file
  3. Feishu document URL via `feishu2md` CLI (if installed)

Usage examples:
  python3 scripts/import_feishu.py ~/Downloads/article.zip \
    --wechat "https://mp.weixin.qq.com/s/xxxxx" \
    --tags "binder,BoltzGen"

  python3 scripts/import_feishu.py ~/Downloads/article_folder --section tutorial --lang zh
  python3 scripts/import_feishu.py ~/Downloads/article.zip --dry-run
  python3 scripts/import_feishu.py ~/Downloads/article.zip --commit
"""

from __future__ import annotations

import argparse
import datetime as dt
import os
import re
import shutil
import subprocess
import sys
import tempfile
import urllib.parse
import zipfile
from pathlib import Path

SITE_ROOT = Path(__file__).resolve().parent.parent

# Keyword -> canonical tag mapping (consistent with existing content/zh/literature/)
AUTO_TAG_RULES: list[tuple[str, str]] = [
    (r"\bproseek\b", "ProSeek"),
    (r"\brfdiffusion\b", "RFdiffusion"),
    (r"\balphafold\b|\baf3\b|\baf2\b", "AlphaFold"),
    (r"\bboltzgen\b", "BoltzGen"),
    (r"\bboltz\b", "Boltz"),
    (r"\bproteinmpnn\b|\bmpnn\b", "ProteinMPNN"),
    (r"\bbinder\b", "binder"),
    (r"\bnanobody\b|纳米抗体|\bvhh\b", "nanobody"),
    (r"\bpeptide\b|多肽|环肽|macrocycl", "peptide"),
    (r"\bvirtual screening\b|虚拟筛选", "virtual screening"),
    (r"\bdiffusion\b|扩散模型", "diffusion"),
    (r"\bflow matching\b|流匹配", "flow matching"),
    (r"\bsaprot\b|\besm\b|蛋白语言模型", "protein language model"),
    (r"\bscience\b", "Science"),
    (r"\bnature\b", "Nature"),
    (r"\bcell\b", "Cell"),
    (r"蛋白设计|\bprotein design\b", "protein design"),
]

SECTION_CATEGORY = {
    "literature": "文献解读",
    "tutorial": "AI4S教程",
    "whisper": "蓝极呢喃",
    "projects": "研究项目",
}


def yaml_escape(value: str) -> str:
    escaped = value.replace("\\", "\\\\").replace('"', '\\"')
    return f'"{escaped}"'


def sanitize_folder_name(name: str) -> str:
    cleaned = re.sub(r'[<>:"/\\|?*\n\r\t]+', " ", name).strip()
    cleaned = re.sub(r"\s+", " ", cleaned)
    return cleaned[:90].strip(" .") or f"post-{dt.date.today().isoformat()}"


def extract_title_and_strip_h1(md_text: str, fallback: str) -> tuple[str, str]:
    lines = md_text.splitlines()
    for idx, line in enumerate(lines):
        stripped = line.strip()
        if not stripped:
            continue
        m = re.match(r"^#\s+(.+?)\s*#*$", stripped)
        if m:
            title = m.group(1).strip()
            remaining = lines[:idx] + lines[idx + 1 :]
            return title, "\n".join(remaining).lstrip("\n")
        break
    return fallback, md_text


def strip_existing_frontmatter(md_text: str) -> str:
    if md_text.startswith("---\n"):
        end = md_text.find("\n---\n", 4)
        if end != -1:
            return md_text[end + 5 :].lstrip("\n")
    return md_text


def extract_summary(md_text: str, max_len: int = 150) -> str:
    for block in re.split(r"\n\s*\n", md_text):
        text = block.strip()
        if not text:
            continue
        if text.startswith(("#", "!", "<", "```", ">", "|", "---")):
            continue
        # Strip markdown links & formatting
        text = re.sub(r"!\[[^\]]*\]\([^)]*\)", "", text)
        text = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", text)
        text = re.sub(r"[*_`~]+", "", text)
        text = re.sub(r"\s+", " ", text).strip()
        if len(text) >= 20:
            return text[:max_len] + ("…" if len(text) > max_len else "")
    return ""


def detect_tags(title: str, body: str, extra_tags: list[str]) -> list[str]:
    corpus = f"{title}\n{body[:6000]}"
    found: list[str] = ["AI4S"]
    seen = {"ai4s"}

    for tag in extra_tags:
        t = tag.strip()
        if t and t.lower() not in seen:
            found.append(t)
            seen.add(t.lower())

    for pattern, tag in AUTO_TAG_RULES:
        if tag.lower() not in seen and re.search(pattern, corpus, flags=re.IGNORECASE):
            found.append(tag)
            seen.add(tag.lower())
    return found


def resolve_local_image(raw_path: str, md_dir: Path, search_root: Path) -> Path | None:
    if re.match(r"^(https?:|data:|mailto:|/)", raw_path, flags=re.IGNORECASE):
        return None
    clean_ref = raw_path.split("?", 1)[0].split("#", 1)[0].strip()
    decoded = urllib.parse.unquote(clean_ref)

    candidates = [
        md_dir / decoded,
        md_dir / clean_ref,
        search_root / decoded,
        search_root / Path(decoded).name,
    ]
    for cand in candidates:
        if cand.is_file():
            return cand

    # Fallback: search by filename inside search_root
    target_name = Path(decoded).name
    if target_name:
        for p in search_root.rglob(target_name):
            if p.is_file():
                return p
    return None


def rewrite_images(
    md_text: str,
    md_dir: Path,
    search_root: Path,
    dest_images_dir: Path,
    dry_run: bool,
) -> tuple[str, list[str]]:
    copied_rel_paths: list[str] = []
    src_to_rel: dict[Path, str] = {}
    counter = 0

    def handle_ref(raw_ref: str) -> str:
        nonlocal counter
        resolved = resolve_local_image(raw_ref, md_dir, search_root)
        if resolved is None:
            return raw_ref
        resolved = resolved.resolve()
        if resolved in src_to_rel:
            return src_to_rel[resolved]

        counter += 1
        ext = resolved.suffix.lower() or ".png"
        new_name = f"fig_{counter:02d}{ext}"
        rel_path = f"images/{new_name}"
        src_to_rel[resolved] = rel_path
        copied_rel_paths.append(rel_path)

        if not dry_run:
            dest_images_dir.mkdir(parents=True, exist_ok=True)
            shutil.copy2(resolved, dest_images_dir / new_name)
        return rel_path

    # Rewrite Markdown images: ![alt](path "optional title")
    md_img_re = re.compile(r'!\[([^\]]*)\]\(([^)\s]+)(\s+"[^"]*")?\)')

    def md_repl(m: re.Match[str]) -> str:
        alt, path, title_part = m.group(1), m.group(2), m.group(3) or ""
        new_path = handle_ref(path)
        return f"![{alt}]({new_path}{title_part})"

    updated = md_img_re.sub(md_repl, md_text)

    # Rewrite HTML <img src="...">
    html_img_re = re.compile(r'(<img\b[^>]*?\bsrc=["\'])([^"\']+)(["\'])', flags=re.IGNORECASE)

    def html_repl(m: re.Match[str]) -> str:
        return f"{m.group(1)}{handle_ref(m.group(2))}{m.group(3)}"

    updated = html_img_re.sub(html_repl, updated)
    return updated, copied_rel_paths


def locate_markdown_file(source: Path) -> Path:
    if source.is_file() and source.suffix.lower() == ".md":
        return source
    if source.is_dir():
        md_files = sorted(
            [p for p in source.rglob("*.md") if not p.name.startswith(".") and "__MACOSX" not in p.parts],
            key=lambda p: (len(p.parts), p.name),
        )
        if not md_files:
            raise FileNotFoundError(f"No .md file found in {source}")
        return md_files[0]
    raise FileNotFoundError(f"Unsupported input: {source}")


def fetch_via_feishu2md(url: str, tmp_dir: Path) -> Path:
    exe = shutil.which("feishu2md")
    if not exe:
        raise RuntimeError(
            "`feishu2md` CLI not found on PATH.\n"
            "Install it from https://github.com/Wsine/feishu2md (or export Markdown+images .zip from Feishu and pass the .zip path)."
        )
    subprocess.run([exe, "dl", url, "-o", str(tmp_dir)], check=True)
    return tmp_dir


def main() -> int:
    parser = argparse.ArgumentParser(
        description="One-click Feishu Markdown/ZIP -> BlueArctic Hugo page bundle importer"
    )
    parser.add_argument("source", nargs="?", help="Path to Feishu exported .zip, folder, or .md file")
    parser.add_argument("--url", help="Feishu doc URL (requires `feishu2md` installed)")
    parser.add_argument("--title", help="Override article title")
    parser.add_argument("--slug", help="Override target folder name")
    parser.add_argument("--date", default=dt.date.today().isoformat(), help="Publish date (YYYY-MM-DD)")
    parser.add_argument("--lang", default="zh", choices=["zh", "en"], help="Target language (default: zh)")
    parser.add_argument(
        "--section",
        default="literature",
        choices=["literature", "tutorial", "whisper", "projects"],
        help="Target Hugo section (default: literature)",
    )
    parser.add_argument("--tags", default="", help="Comma-separated extra tags, e.g. 'binder,BoltzGen'")
    parser.add_argument("--wechat", default="", help="WeChat Official Account URL (externalLink)")
    parser.add_argument("--draft", action="store_true", help="Mark as draft: true")
    parser.add_argument("--overwrite", action="store_true", help="Overwrite existing bundle if present")
    parser.add_argument("--dry-run", action="store_true", help="Preview actions without writing files")
    parser.add_argument("--commit", action="store_true", help="Automatically git add & commit the imported post")
    args = parser.parse_args()

    if not args.source and not args.url:
        parser.error("Provide either a local <source> (.zip / folder / .md) or --url <feishu_url>.")

    with tempfile.TemporaryDirectory(prefix="feishu_import_") as tmp_str:
        tmp_dir = Path(tmp_str)

        if args.url:
            search_root = fetch_via_feishu2md(args.url, tmp_dir)
        else:
            src_path = Path(args.source).expanduser().resolve()
            if not src_path.exists():
                print(f"[ERROR] Source not found: {src_path}", file=sys.stderr)
                return 1
            if src_path.is_file() and src_path.suffix.lower() == ".zip":
                with zipfile.ZipFile(src_path, "r") as zf:
                    zf.extractall(tmp_dir)
                search_root = tmp_dir
            elif src_path.is_file():
                search_root = src_path.parent
            else:
                search_root = src_path

        md_file = locate_markdown_file(src_path if (not args.url and src_path.is_file() and src_path.suffix.lower() == ".md") else search_root)
        raw_md = md_file.read_text(encoding="utf-8")
        raw_md = strip_existing_frontmatter(raw_md)

        fallback_title = md_file.stem if md_file.stem.lower() != "index" else md_file.parent.name
        detected_title, body_md = extract_title_and_strip_h1(raw_md, fallback_title)
        title = args.title.strip() if args.title else detected_title

        folder_name = sanitize_folder_name(args.slug or title)
        target_dir = SITE_ROOT / "content" / args.lang / args.section / folder_name
        dest_images_dir = target_dir / "images"

        if target_dir.exists() and not args.overwrite and not args.dry_run:
            print(f"[ERROR] Target already exists: {target_dir}\nUse --overwrite or --slug to override.", file=sys.stderr)
            return 1

        processed_md, images = rewrite_images(body_md, md_file.parent, search_root, dest_images_dir, args.dry_run)
        extra_tags = [t.strip() for t in args.tags.split(",") if t.strip()]
        tags = detect_tags(title, processed_md, extra_tags)
        summary = extract_summary(processed_md)
        category = SECTION_CATEGORY.get(args.section, "文献解读")

        fm_lines = [
            "---",
            f"title: {yaml_escape(title)}",
            f"date: {args.date}",
            f"draft: {'true' if args.draft else 'false'}",
            f"categories: [{yaml_escape(category)}]",
            "tags:",
            *[f"  - {yaml_escape(t)}" for t in tags],
        ]
        if summary:
            fm_lines.append(f"summary: {yaml_escape(summary)}")
            fm_lines.append(f"description: {yaml_escape(summary)}")
        if images:
            fm_lines.append(f"featured_image: {yaml_escape(images[0])}")
        if args.wechat:
            fm_lines.append(f"externalLink: {yaml_escape(args.wechat)}")
        fm_lines.append("---")

        final_content = "\n".join(fm_lines) + "\n\n" + processed_md.strip() + "\n"

        if args.dry_run:
            print("[DRY-RUN] Would create:", target_dir / "index.md")
            print("[DRY-RUN] Title:", title)
            print("[DRY-RUN] Tags:", ", ".join(tags))
            print(f"[DRY-RUN] Images copied: {len(images)}")
            return 0

        target_dir.mkdir(parents=True, exist_ok=True)
        index_md = target_dir / "index.md"
        index_md.write_text(final_content, encoding="utf-8")

        print(f"[OK] Imported to: {index_md}")
        print(f"     Title : {title}")
        print(f"     Tags  : {', '.join(tags)}")
        print(f"     Images: {len(images)} file(s) -> {dest_images_dir}")
        print()
        print("Next steps:")
        print(f"  1. Local preview : hugo server --source {SITE_ROOT}")
        print(f"  2. WeChat layout : Paste {index_md} into https://md.doocs.org/ -> Copy -> WeChat")
        print("  3. Publish live  : git push origin main")

        if args.commit:
            subprocess.run(["git", "-C", str(SITE_ROOT), "add", str(target_dir)], check=True)
            subprocess.run(
                ["git", "-C", str(SITE_ROOT), "commit", "-m", f"Add {args.section}: {title}"],
                check=True,
            )
            print("[OK] Committed to Git.")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
