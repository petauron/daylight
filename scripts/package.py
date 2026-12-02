#!/usr/bin/env python3
"""Build immutable static Daylight archive; no third-party Python dependency."""
import gzip
import hashlib
import io
import json
from pathlib import Path
import re
import tarfile


def write_package(out: Path, name: str, payload: dict[str, bytes]) -> tuple[str, str]:
    manifest = {
        "files": [
            {"path": path, "sha256": hashlib.sha256(content).hexdigest(), "executable": False}
            for path, content in sorted(payload.items())
        ]
    }
    archive_path = out / name
    with archive_path.open("wb") as destination:
        with gzip.GzipFile(filename="", mode="wb", fileobj=destination, mtime=0) as compressed:
            with tarfile.open(fileobj=compressed, mode="w") as archive:
                content_files = {**payload, "manifest.json": json.dumps(manifest, separators=(",", ":")).encode()}
                for path, content in sorted(content_files.items()):
                    entry = tarfile.TarInfo(path)
                    entry.size = len(content)
                    entry.mode = 0o644
                    archive.addfile(entry, io.BytesIO(content))
    return name, hashlib.sha256(archive_path.read_bytes()).hexdigest()


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    version = (root / "version.txt").read_text().strip()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+(?:-alpha\.[0-9]+)?", version):
        raise SystemExit("invalid release version")
    out = root / "dist"
    out.mkdir(exist_ok=True)
    static_files = {
        "LICENSE": (root / "LICENSE").read_bytes(),
        "README.md": (root / "README.md").read_bytes(),
    }
    for file in sorted((root / "site").rglob("*")):
        if file.is_symlink():
            raise SystemExit("the website cannot contain symbolic links")
        if file.is_dir():
            continue
        name = file.relative_to(root).as_posix()
        if not file.is_file() or not re.fullmatch(
            r"site/(?:(?:en/)?[a-z0-9][a-z0-9-]*\.html|assets/[a-z0-9][a-z0-9-]*\.(?:css|js|jpg))",
            name,
        ):
            raise SystemExit("unexpected website member: " + name)
        static_files[name] = file.read_bytes()
    if not {"site/index.html", "site/en/index.html", "site/assets/club.css", "site/assets/club.js"} <= static_files.keys():
        raise SystemExit("required website assets are missing")

    archive_name, archive_sha = write_package(out, f"daylight-v{version}.tar.gz", static_files)
    archives = {archive_name: archive_sha}
    (out / "SHA256SUMS").write_text(f"{archive_sha}  {archive_name}\n")
    (out / "release.json").write_text(
        json.dumps({"version": version, "archives": archives}, indent=2) + "\n"
    )


if __name__ == "__main__":
    main()
