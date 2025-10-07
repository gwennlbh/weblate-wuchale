#!/usr/bin/env python3

import sys
import re
from re import Pattern, IGNORECASE
from pathlib import Path
from subprocess import run 

filepath = Path(sys.argv[1])

print(f"Sorting headers in {filepath}...")

is_header = lambda line: re.match(r'^"[\w-]+: .*\\n"\s*$', line)
to_header_pattern = lambda key: re.compile(rf'^"{key}: .*\\n"\s*$', IGNORECASE)

WUCHALE_HEADERS: list[Pattern] = [
    to_header_pattern(header)
    for header in [
        "Project-Id-Version",
        "Report-Msgid-Bugs-To",
        "POT-Creation-Date",
        "PO-Revision-Date",
        "Last-Translator",
        "Language",
        "Language-Team",
        "Content-Type",
        "Content-Transfer-Encoding",
        "Plural-Forms",
        "MIME-Version",
    ]
]

print("Wuchale headers (in order):")
print(*[f"{i+1:>2}. {h.pattern}" for i, h in enumerate(WUCHALE_HEADERS)], sep="\n")

original_contents = filepath.read_text(encoding="utf8")

lines = list(original_contents.splitlines())

# Put lines before first header aside
before_headers_index = lines.index(next(filter(is_header, lines)))

pre_header_lines = lines[:before_headers_index]
lines = lines[before_headers_index:]

print("")
print(f"We have {len(pre_header_lines)} lines before any header:")
print(*pre_header_lines, sep="\n")


def order_line(line):
    for i, pattern in enumerate(WUCHALE_HEADERS):
        if pattern.match(line):
            return before_headers_index + i

    return before_headers_index + len(WUCHALE_HEADERS)


# Sort headers by index of header in WUCHALE_HEADERS.
# Non-header lines stay where they are since .sort() is stable
lines.sort(key=order_line)

lines = pre_header_lines + lines

final_newline = "\n" if original_contents.endswith("\n") else ""

filepath.write_text("\n".join(lines) + final_newline , encoding="utf8")
