"""Preview or create a minimal Python research project. Standard library only."""
import argparse
import keyword
from pathlib import Path
import re

ASSETS = Path(__file__).resolve().parents[1] / "assets"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("target", type=Path)
    parser.add_argument("--goal", required=True, help="Short, shareable description")
    parser.add_argument("--package", help="Python package name, e.g. image_seg")
    parser.add_argument("--apply", action="store_true", help="Create files after checking target")
    args = parser.parse_args()
    root = args.target.expanduser()
    if root.is_symlink() or (root.exists() and (not root.is_dir() or any(root.iterdir()))):
        parser.error("目标必须是空目录或新路径，禁止覆盖现有文件或写入软链接目录。")
    root = root.resolve()
    if not root.name or not args.goal.strip():
        parser.error("请提供项目名称和研究目标。")
    name = args.package or re.sub(r"[^a-z0-9_]+", "_", root.name.lower()).strip("_")
    if not name.isidentifier() or keyword.iskeyword(name):
        parser.error("请用 --package 指定有效的 Python 包名。")
    files = {
        "AGENTS.md": "AGENTS.md",
        "README.md": "README.md",
        "docs/experiments.md": "experiments.md",
        ".gitignore": "gitignore.template",
    }
    content = {p: (ASSETS / src).read_text(encoding="utf-8") for p, src in files.items()}
    content["README.md"] = content["README.md"].format(
        name=root.name, goal=args.goal.strip(), package=name
    )
    content[f"src/{name}/__init__.py"] = ""
    dirs = ["configs", "scripts", "tests", "data", "outputs", "scratch"]
    print("创建" if args.apply else "预览（未写入）", root)
    for path in [*dirs, *content]:
        print(" ", path)
    if not args.apply:
        return
    if not root.exists():
        root.mkdir(parents=True, mode=0o700)
    for folder in dirs:
        (root / folder).mkdir(mode=0o700)
    for path, value in content.items():
        dest = root / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        with dest.open("x", encoding="utf-8") as f:
            f.write(value)


if __name__ == "__main__":
    main()
