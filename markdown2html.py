#!/usr/bin/python3
"""
markdown2html.py - Convert a Markdown file to HTML

Usage:
    ./markdown2html.py README.md README.html
"""

import sys
import os

if len(sys.argv) < 3:
    sys.stderr.write("Usage: ./markdown2html.py README.md README.html\n")
    sys.exit(1)

input_file = sys.argv[1]
output_file = sys.argv[2]

if not os.path.isfile(input_file):
    sys.stderr.write(f"Missing {input_file}\n")
    sys.exit(1)

sys.exit(0)
