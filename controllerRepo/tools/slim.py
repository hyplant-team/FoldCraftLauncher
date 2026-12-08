#!/usr/bin/env python3
"""把 FCL-Controllers 源仓库转换为瘦身快照（WebP + JSON minify）。

数据文件保持原有目录结构，只做格式转换：
- repo_json/<id>/**/*.png -> *.webp（q80，保留透明通道）
- icon.png 长边超过 512 时等比缩放
- 所有 JSON 紧凑化（Gson 解析不受影响）
"""

import argparse
import json
import shutil
from pathlib import Path

from PIL import Image, ImageFile

ImageFile.LOAD_TRUNCATED_IMAGES = True

MAX_ICON_SIDE = 512
WEBP_QUALITY = 80

ROOT_JSON = ("index.json", "category.json")


def minify_json(src: Path, dst: Path) -> None:
    data = json.loads(src.read_bytes())
    dst.write_bytes(json.dumps(data, ensure_ascii=False, separators=(",", ":")).encode("utf-8"))


def convert_image(src: Path, dst: Path) -> None:
    with Image.open(src) as im:
        has_alpha = im.mode in ("RGBA", "LA", "PA") or (
            im.mode == "P" and "transparency" in im.info
        )
        im = im.convert("RGBA" if has_alpha else "RGB")
        if src.name == "icon.png":
            width, height = im.size
            if max(width, height) > MAX_ICON_SIDE:
                scale = MAX_ICON_SIDE / max(width, height)
                im = im.resize(
                    (max(1, round(width * scale)), max(1, round(height * scale))),
                    Image.LANCZOS,
                )
        im.save(dst, "WEBP", quality=WEBP_QUALITY, method=6)


def convert_tree(src_root: Path, dst_root: Path) -> None:
    repo_src = src_root / "repo_json"
    if not repo_src.is_dir():
        raise SystemExit(f"源目录缺少 repo_json: {src_root}")

    for name in ROOT_JSON:
        src = src_root / name
        if src.is_file():
            minify_json(src, dst_root / name)

    for src in sorted(repo_src.rglob("*")):
        if not src.is_file():
            continue
        dst = dst_root / src.relative_to(src_root)
        dst.parent.mkdir(parents=True, exist_ok=True)

        if src.suffix == ".json":
            minify_json(src, dst)
        elif src.suffix == ".png":
            convert_image(src, dst.with_suffix(".webp"))
        elif src.suffix == ".webp":
            shutil.copy2(src, dst)
        else:
            shutil.copy2(src, dst)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--src", required=True, help="源仓库工作目录")
    parser.add_argument("--dst", required=True, help="输出目录")
    args = parser.parse_args()

    src_root = Path(args.src).resolve()
    dst_root = Path(args.dst).resolve()
    dst_root.mkdir(parents=True, exist_ok=True)

    for name in ROOT_JSON:
        (dst_root / name).unlink(missing_ok=True)
    if (dst_root / "repo_json").is_dir():
        shutil.rmtree(dst_root / "repo_json")

    convert_tree(src_root, dst_root)

    total = sum(p.stat().st_size for p in dst_root.rglob("*") if p.is_file())
    print(f"转换完成: {dst_root} ({total / 1024 / 1024:.2f} MiB)")


if __name__ == "__main__":
    main()
