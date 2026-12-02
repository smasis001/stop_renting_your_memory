"""Read-only, dependency-free Markdown graph extractor for the workshop viewer.

This is *not* Basic Memory's own index or graph: it visualizes the portable
Markdown source files. Basic Memory provides search and MCP access separately.
"""
from __future__ import annotations
import re
from pathlib import Path

LINK = re.compile(r"\[\[([^\]]+)\]\]")


def parse_note(path: Path, root: Path) -> dict:
    text = path.read_text(encoding="utf-8")
    metadata = {}
    if text.startswith("---\n"):
        ending = text.find("\n---\n", 4)
        if ending > 0:
            for line in text[4:ending].splitlines():
                if ":" in line:
                    key, value = line.split(":", 1)
                    metadata[key.strip().lower()] = value.strip().strip('"\'')
    heading = re.search(r"(?m)^#\s+(.+)$", text)
    relative = path.relative_to(root).as_posix()
    return {"id": relative, "title": heading.group(1).strip() if heading else path.stem.replace("-", " ").title(),
            "kind": metadata.get("type", path.parent.name if path.parent != root else "index"),
            "status": metadata.get("status", "active"), "updated": metadata.get("updated", ""),
            "source": metadata.get("source", ""), "text": text, "links": LINK.findall(text)}


def memory_graph(root: Path) -> dict:
    notes = [parse_note(p, root) for p in sorted(root.rglob("*.md")) if p.is_file()]
    by_path = {n["id"].lower(): n["id"] for n in notes}
    by_stem = {}
    for n in notes:
        by_stem.setdefault(Path(n["id"]).stem.lower(), []).append(n["id"])
    by_title = {}
    for n in notes:
        by_title.setdefault(n["title"].lower(), []).append(n["id"])
    edges = []
    unresolved = []
    for n in notes:
        for link in n["links"]:
            target = link.split("|", 1)[0].split("#", 1)[0].strip().removesuffix(".md")
            direct = target.lower() + ".md"
            matches = [by_path[direct]] if direct in by_path else by_stem.get(Path(target).name.lower(), [])
            if not matches:
                matches = by_title.get(target.lower(), [])
            if len(matches) == 1:
                edges.append({"source": n["id"], "target": matches[0]})
            else:
                unresolved.append({"source": n["id"], "link": link, "reason": "ambiguous" if matches else "missing"})
    return {"nodes": [{k: v for k, v in n.items() if k != "links"} for n in notes],
            "edges": edges, "unresolved": unresolved}
