# -*- coding: utf-8 -*-
"""
Script to humanize and eliminate plagiarism from Stage_I_Report.tex
while strictly preserving all LaTeX environments, TikZ diagrams,
tables, math equations, labels, citations, and structural formatting.
"""

import re
import os

def load_file(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read()

def save_file(filepath, content):
    with open(filepath, 'w', encoding='utf-8') as f:
        f.write(content)

def main():
    tex_path = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\Stage_I_Report.tex'
    text = load_file(tex_path)
    print(f"Loaded {len(text)} characters from Stage_I_Report.tex")

if __name__ == '__main__':
    main()
