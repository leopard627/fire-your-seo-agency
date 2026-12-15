#!/usr/bin/env python3
"""Check task-specific facts, links and control names in UTF-8 HTML on stdin.

This is a static check. It never runs scripts, follows links or submits forms.
"""

from __future__ import annotations

import argparse
import re
import sys
from dataclasses import dataclass, field
from html.parser import HTMLParser
from urllib.parse import unquote, urlsplit

VOID = set("area base br col embed hr img input link meta param source track wbr".split())
SKIP = {"script", "style", "template", "noscript", "title"}
BLOCK = set("address article aside br dd div dl dt footer form h1 h2 h3 h4 h5 h6 header hr "
            "li main nav ol p pre section table td th tr ul".split())
HIDDEN_STYLE = re.compile(r"(?:^|;)\s*(?:display\s*:\s*none|visibility\s*:\s*hidden)\b", re.I)


def normalize(text: str) -> str:
    return " ".join(text.split())


@dataclass(eq=False)
class Element:
    tag: str
    attrs: dict
    parts: list = field(default_factory=list)
    wrapping_label: Element | None = None

    def text(self) -> str:
        return normalize("".join(self.parts))


class Page(HTMLParser):
    """Collect source text and common HTML naming patterns, including forward references."""

    def __init__(self):
        super().__init__()
        self.body = Element("body", {})
        self.stack = []
        self.hidden = None
        self.ids = {}
        self.labels = {}
        self.controls = []
        self.links = []

    def handle_starttag(self, tag, attrs):
        a = {key: value or "" for key, value in attrs}
        node = Element(tag, a)
        if tag not in VOID:
            self.stack.append(node)
        if self.hidden is not None:
            return
        if (tag in SKIP or "hidden" in a or "inert" in a or a.get("aria-hidden", "").lower() == "true"
                or HIDDEN_STYLE.search(a.get("style", ""))):
            if tag not in VOID:
                self.hidden = node
            return
        if tag in BLOCK:
            self.handle_data(" ")
        if a.get("id"):
            self.ids[a["id"]] = node
        if tag == "label" and a.get("for"):
            self.labels[a["for"]] = node
        if tag == "img" and a.get("alt"):
            # An image can name a link or button, but alt text alone isn't a visible fact.
            for parent in self.stack:
                parent.parts.append(a["alt"])
        if tag == "a" and a.get("href", "").strip():
            self.links.append(node)
        if tag in {"input", "textarea", "select", "button"}:
            if tag == "input" and a.get("type", "").lower() == "hidden":
                return
            node.wrapping_label = next((p for p in reversed(self.stack)
                                        if p.tag == "label" and "for" not in p.attrs), None)
            self.controls.append(node)

    def handle_endtag(self, tag):
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i].tag == tag:
                if self.hidden in self.stack[i:]:
                    self.hidden = None
                del self.stack[i:]
                if tag in BLOCK:
                    self.handle_data(" ")
                return

    def handle_data(self, data):
        if self.hidden is not None:
            return
        self.body.parts.append(data)
        # Option text and textarea defaults aren't part of a wrapping field label.
        for node in reversed(self.stack):
            if node.tag in {"select", "textarea"}:
                break
            if node.tag in {"a", "label", "button"} or "id" in node.attrs:
                node.parts.append(data)

    def name(self, node: Element) -> str:
        a = node.attrs
        refs = a.get("aria-labelledby", "").split()
        name = normalize(" ".join(self.ids[r].text() for r in refs if r in self.ids))
        name = name or normalize(a.get("aria-label", ""))
        if name:
            return name
        if node.tag in {"a", "button"}:
            return node.text()
        label = self.labels.get(a.get("id")) or node.wrapping_label
        if label:
            return label.text()
        if is_button(node):
            return normalize(a.get("alt" if a["type"].lower() == "image" else "value", ""))
        return ""


def is_button(node: Element) -> bool:
    return node.tag == "button" or (
        node.tag == "input" and node.attrs.get("type", "").lower() in {"button", "submit", "reset", "image"}
    )


def usable_href(href: str, ids: dict) -> bool:
    try:
        url = urlsplit(href)
    except ValueError:
        return False
    if url.scheme in {"tel", "mailto"}:
        return bool(url.path)
    if url.scheme or href.startswith("//"):
        return url.scheme in {"", "http", "https"} and bool(url.netloc)
    return bool(url.path or url.query or unquote(url.fragment) in ids)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--text", action="append", default=[], help="body substring, whitespace normalized")
    parser.add_argument("--link", action="append", default=[], help="exact href of a named link")
    parser.add_argument("--field", action="append", default=[], help="exact field label")
    parser.add_argument("--button", action="append", default=[], help="exact button name")
    args = parser.parse_args(argv)
    page = Page()
    try:
        page.feed(sys.stdin.buffer.read().decode("utf-8-sig"))
        page.close()
    except UnicodeDecodeError:
        parser.error("expected UTF-8 HTML on stdin")
    body = page.body.text()
    hrefs = (a.attrs["href"].strip() for a in page.links if page.name(a))
    links = {href for href in hrefs if usable_href(href, page.ids)}
    fields = [page.name(c) for c in page.controls if not is_button(c)]
    buttons = [page.name(c) for c in page.controls if is_button(c)]
    print(f"HTML: {len(body)} text chars, {len(links)} distinct named links, "
          f"{sum(map(bool, fields))}/{len(fields)} named fields, "
          f"{sum(map(bool, buttons))}/{len(buttons)} named buttons")
    passed = bool(body)
    if not body:
        print("FAIL empty body text")
    for kind, values in (("text", body), ("link", links), ("field", fields), ("button", buttons)):
        for expected in getattr(args, kind):
            needle = expected.strip() if kind == "link" else normalize(expected)
            found = bool(needle) and needle in values
            print("ok  " if found else "FAIL", kind, repr(needle))
            passed &= found
    return 0 if passed else 1


if __name__ == "__main__":
    sys.exit(main())
