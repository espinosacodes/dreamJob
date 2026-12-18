"""Turn an agent results file into dashboard docs and applications.md rows.

Usage:
    python3 build_app_docs.py <results.jsonl> <assets.json> <out_dir>

assets.json maps each applied slug to [screenshot_url, logo_url, next_step], using the /_blob/ URLs
returned when the screenshot and favicon were uploaded to the dashboard Artifact.

Writes one <slug>.json per applied line, writes.json (a ready ArtifactData batch) and rows.md
(lines to append to applications.md). Spaced hyphens are rewritten as commas so no text reads like a dash.
"""
import json
import sys
from pathlib import Path


def clean(text):
    return str(text or "").replace(" - ", ", ").replace(chr(0x2014), ", ").replace(chr(0x2013), ", ")


def main():
    if len(sys.argv) != 4:
        sys.exit(__doc__)
    results_path, assets_path, out_dir = sys.argv[1], sys.argv[2], Path(sys.argv[3])
    out_dir.mkdir(parents=True, exist_ok=True)
    assets = json.loads(Path(assets_path).read_text())
    writes, rows = [], []
    for line in Path(results_path).read_text().splitlines():
        if not line.strip():
            continue
        result = json.loads(line)
        if result.get("status") != "applied":
            continue
        screenshot, logo, next_step = assets[result["slug"]]
        asked = result.get("asked") or ""
        doc = {
            "date": result["date"],
            "company": clean(result["company"]),
            "role": clean(result["role"]),
            "area": result.get("area", ""),
            "source": clean(result["source"]),
            "pay": clean(result.get("pay")),
            "asked": asked if asked and asked.lower() != "not asked" else "Not asked",
            "status": "Applied",
            "next": clean(next_step),
            "location": clean(result.get("location")),
            "resume": "Master resume",
            "link": result["url"],
            "summary": clean(result.get("summary") or result.get("summary_es")),
            "answers": clean("; ".join(f"{k}: {v}" for k, v in (result.get("answers") or {}).items())),
            "screenshot": screenshot,
            "logo": logo,
        }
        doc_path = out_dir / f"{result['slug']}.json"
        doc_path.write_text(json.dumps(doc, ensure_ascii=False))
        writes.append({"op": "set", "collection": "apps", "doc_id": result["slug"], "file_path": str(doc_path.resolve())})
        rows.append(f"| {doc['date']} | {doc['company']} | {doc['role']} | {doc['source']} | {doc['pay']} | Applied | {doc['link']} |")
    (out_dir / "writes.json").write_text(json.dumps(writes))
    (out_dir / "rows.md").write_text("\n".join(rows) + ("\n" if rows else ""))
    print(f"{len(rows)} applied docs written to {out_dir}")


if __name__ == "__main__":
    main()
