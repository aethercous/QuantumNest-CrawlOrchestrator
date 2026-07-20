from __future__ import annotations
from urllib.parse import urljoin, urlparse
import httpx
from bs4 import BeautifulSoup

def same_host(a: str, b: str) -> bool:
    return urlparse(a).netloc == urlparse(b).netloc

def fetch_page(url: str) -> tuple[str, list[str]]:
    with httpx.Client(follow_redirects=True, timeout=30.0, headers={"User-Agent": "QuantumNest-CrawlOrchestrator/1.0"}) as c:
        r = c.get(url)
        r.raise_for_status()
        html = r.text
    soup = BeautifulSoup(html, "lxml")
    for t in soup(["script", "style"]):
        t.decompose()
    text = " ".join(soup.get_text(" ", strip=True).split())[:5000]
    links = []
    for a in soup.find_all("a", href=True):
        href = urljoin(url, a["href"])
        if href.startswith("http") and same_host(url, href):
            links.append(href.split("#")[0])
    return text, list(dict.fromkeys(links))
