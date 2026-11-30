"""Verify all registered CC BY paper figures across the textbook."""
from pathlib import Path
from urllib.parse import urlparse
import hashlib
import json
import re

ROOT = Path(__file__).resolve().parents[1]
ASSETS = ROOT / "docs/assets/images/papers"


def main():
    manifests = sorted(ASSETS.glob("*-sources.json"))
    assert manifests, "No paper figure manifests found"
    records = [
        record
        for manifest in manifests
        for record in json.loads(manifest.read_text(encoding="utf-8"))["figures"]
    ]
    required = (
        "file",
        "article_title",
        "authors",
        "year",
        "doi",
        "article_url",
        "figure",
        "source_url",
        "license",
        "license_url",
        "license_evidence_url",
        "sha256",
        "chapter",
        "modifications",
    )
    seen = set()
    for record in records:
        assert all(record.get(key) for key in required), f"Incomplete record: {record}"
        assert "NC" not in record["license"] and "ND" not in record["license"], (
            f"Non-open-CC-BY license in repo: {record['file']} ({record['license']})"
        )
        file = ASSETS / record["file"]
        assert file.resolve().parent == ASSETS.resolve(), f"Invalid asset path: {file}"
        assert file.name not in seen, f"Duplicate file in manifests: {file.name}"
        seen.add(file.name)
        assert file.is_file(), f"Missing image: {file}"
        assert hashlib.sha256(file.read_bytes()).hexdigest() == record["sha256"], f"Image changed: {file}"
        for field in ("article_url", "source_url", "license_url", "license_evidence_url"):
            assert urlparse(record[field]).scheme == "https", f"Invalid {field}: {record[field]}"
        chapter = ROOT / "docs" / record["chapter"]
        assert chapter.is_file(), f"Missing target chapter: {chapter}"
        source = chapter.read_text(encoding="utf-8")
        assert f"assets/images/papers/{file.name}" in source, f"Unused figure in {chapter.name}: {file.name}"
        assert record["doi"] in source, f"Missing article DOI ({record['doi']}) in {chapter.name}"

    disk_images = {
        p.name
        for p in ASSETS.iterdir()
        if p.is_file() and p.suffix.lower() in {".png", ".jpg", ".jpeg", ".webp", ".svg"}
    }
    assert seen == disk_images, f"Unregistered or missing disk images: {seen ^ disk_images}"

    used = set()
    pat = re.compile(
        r'(?:!\[[^\]]*\]\([^)]*assets/images/papers/([A-Za-z0-9._-]+)\)|<img[^>]+src=["\'][^"\']*assets/images/papers/([A-Za-z0-9._-]+)["\'])'
    )
    for chapter in (ROOT / "docs").rglob("*.md"):
        for m in pat.finditer(chapter.read_text(encoding="utf-8")):
            used.add(m.group(1) or m.group(2))
    assert seen == used, f"Manifest and chapter images differ: {seen ^ used}"
    print(f"Verified {len(records)} CC BY paper figures: complete provenance, unchanged bytes, chapter references.")


if __name__ == "__main__":
    main()
