#!/usr/bin/env python3
"""Count unique domains in a URL file. Usage: python3 count_domains.py urls.txt (Python 3.9+)"""
import sys
from collections import Counter
from urllib.parse import urlsplit

PREFIXES = ("www.", "m.")
FORBIDDEN = frozenset(" !\"$%&'()*+,;<=>\\^`{|}~")


def extract_domain(url: str) -> str:
    """Return the normalized domain, or raise ValueError for a malformed URL."""
    if url[:7].lower() == "mailto:":
        raise ValueError("not a web URL")

    # "://" inside a path or query does not mean the URL starts with a scheme
    scheme, separator, _ = url.partition("://")
    has_scheme = bool(separator) and not any(c in scheme for c in "/?#")
    if not has_scheme and not url.startswith("//"):
        url = "//" + url

    parts = urlsplit(url)
    parts.port  # raises ValueError for an invalid port
    host = (parts.hostname or "").lower().removesuffix(".")

    if (
        "." not in host
        or not all(host.split("."))
        or not host.isprintable()
        or not FORBIDDEN.isdisjoint(host)
    ):
        raise ValueError("invalid hostname")

    # strip repeated www./m. without turning m.com into com
    while host.startswith(PREFIXES):
        rest = host.partition(".")[2]
        if "." not in rest:
            break
        host = rest

    return host


def count_domains(path: str) -> tuple[Counter, int]:
    """Single pass, line by line."""
    counts = Counter()
    malformed = 0
    with open(path, encoding="utf-8-sig", errors="replace") as file:
        for line in file:
            url = line.strip()
            if not url or url.startswith("#"):
                continue
            try:
                domain = extract_domain(url)
                if "�" in domain:
                    raise ValueError("invalid encoding")
            except ValueError:
                malformed += 1
            else:
                counts[domain] += 1
    return counts, malformed


def main() -> int:
    if len(sys.argv) != 2:
        print(f"usage: {sys.argv[0]} <urls_file>", file=sys.stderr)
        return 2
    try:
        counts, malformed = count_domains(sys.argv[1])
    except OSError as error:
        print(f"error: {error}", file=sys.stderr)
        return 1
    # O(N) reading, then O(U log U) sorting of the U unique domains only
    for domain, count in sorted(counts.items(), key=lambda item: (-item[1], item[0])):
        print(f"{domain}\t{count}")
    print(f"malformed: {malformed}", file=sys.stderr)
    return 0


if __name__ == "__main__":
    sys.exit(main())
