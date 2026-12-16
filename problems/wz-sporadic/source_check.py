"""Optional input check against Bober, arXiv:0709.1977, Table 2, pp. 19–22."""
import hashlib
import json
from pathlib import Path
import re
import sys

from pypdf import PdfReader

from cases import data

if len(sys.argv) != 2:
    raise SystemExit("usage: python3 source_check.py bober.pdf")
pdf = Path(sys.argv[1])
print("source SHA-256", hashlib.sha256(pdf.read_bytes()).hexdigest())
reader = PdfReader(pdf)
rows = []
pattern = re.compile(
    r"(?m)^\s*(\d+)\s+(\[[\d,]+\])[^\n]*\n\s*(\[[\d,]+\])"
)
for page_number in range(19, 23):
    content = reader.pages[page_number - 1].extract_text(extraction_mode="layout")
    for line, a, b in pattern.findall(content):
        if int(line) != len(rows) + 1:
            raise ValueError(f"Unexpected row number {line} on page {page_number}")
        rows.append([json.loads(a), json.loads(b)])
if len(rows) != 52 or rows != data:
    raise ValueError("Check extraction layout, PDF edition or input transcription")
print("All 104 tuples match the source in order")
