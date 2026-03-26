from __future__ import annotations

from typing import Dict, List
from urllib.parse import quote_plus

import requests
from bs4 import BeautifulSoup

from src.utils.config import settings


HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
        "(KHTML, like Gecko) Chrome/122.0.0.0 Safari/537.36"
    )
}


def search_web(query: str, max_results: int | None = None) -> List[Dict[str, str]]:
    limit = max_results or settings.default_max_results
    url = f"https://html.duckduckgo.com/html/?q={quote_plus(query)}"

    try:
        response = requests.get(url, headers=HEADERS, timeout=settings.request_timeout)
        response.raise_for_status()
    except requests.RequestException:
        return fallback_results(query, limit)

    soup = BeautifulSoup(response.text, "html.parser")
    results: List[Dict[str, str]] = []

    for result in soup.select(".result"):
        title_el = result.select_one(".result__title")
        snippet_el = result.select_one(".result__snippet")
        link_el = result.select_one(".result__url") or result.select_one("a.result__a")

        title = title_el.get_text(" ", strip=True) if title_el else "Untitled"
        snippet = snippet_el.get_text(" ", strip=True) if snippet_el else ""
        url_text = link_el.get_text(" ", strip=True) if link_el else ""
        href = link_el.get("href", "") if link_el else ""
        final_url = href or url_text

        if title and final_url:
            results.append(
                {
                    "title": title,
                    "snippet": snippet,
                    "url": final_url,
                }
            )
        if len(results) >= limit:
            break

    return results if results else fallback_results(query, limit)


def fallback_results(query: str, max_results: int) -> List[Dict[str, str]]:
    generic = [
        {
            "title": f"Background result for: {query}",
            "snippet": "This is a fallback search result generated when live search is unavailable.",
            "url": "https://example.com/background",
        },
        {
            "title": f"Research overview for: {query}",
            "snippet": "This placeholder result can be replaced with a real search API in future iterations.",
            "url": "https://example.com/overview",
        },
    ]
    return generic[:max_results]
