from __future__ import annotations
from collections import deque
import json
from pathlib import Path
import typer
from rich import print
from .config import MAX_PAGES
from .crawler import fetch_page
from .orchestrator import rank_links

app = typer.Typer()

@app.command()
def crawl(
    seed: str,
    goal: str = typer.Option("Map the site"),
    max: int = typer.Option(None),
    out: Path | None = typer.Option(None),
):
    limit = max or MAX_PAGES
    queue: deque[str] = deque([seed])
    visited: set[str] = set()
    pages: list[dict] = []
    while queue and len(visited) < limit:
        url = queue.popleft()
        if url in visited:
            continue
        visited.add(url)
        print(f"[cyan]Crawl[/cyan] {url}")
        try:
            text, links = fetch_page(url)
        except Exception as e:
            print(f"[red]fail[/red] {url}: {e}")
            continue
        pages.append({"url": url, "text": text[:2000], "links_found": len(links)})
        ranked = rank_links(goal, [l for l in links if l not in visited], text)
        for link in ranked:
            if link not in visited:
                queue.append(link)
    result = {"goal": goal, "pages": pages}
    payload = json.dumps(result, indent=2)
    if out:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(payload)
        print(f"[green]Wrote[/green] {out}")
    else:
        print(payload)

if __name__ == "__main__":
    app()
