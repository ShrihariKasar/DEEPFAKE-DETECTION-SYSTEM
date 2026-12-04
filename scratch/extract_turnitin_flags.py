# -*- coding: utf-8 -*-
"""
Extract all Turnitin-highlighted / flagged text from Stage_I_Report-1_Plagirism.pdf.
In Turnitin PDFs, matched phrases are either covered by colored LTRect/LTCurve highlights
or have non-black text/annotations. Let's detect them!
"""
from pdfminer.high_level import extract_pages
from pdfminer.layout import LTTextContainer, LTChar, LTRect, LTCurve, LTLine
import json

pdf_path = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\Stage_I_Report-1_Plagirism.pdf'

flagged_items = []

for p_idx, page in enumerate(extract_pages(pdf_path)):
    if p_idx < 10:
        continue  # skip Turnitin cover/overview pages (let's check where document starts)
    
    # Collect colored rectangles (Turnitin uses semi-transparent colored rects behind matched text)
    rects = []
    for el in page:
        if isinstance(el, (LTRect, LTCurve)):
            # Check if it has a non-white, non-black fill color
            color = getattr(el, 'non_stroking_color', None)
            if color and color != (1, 1, 1) and color != (0, 0, 0) and color != 1 and color != 0:
                if el.width > 5 and el.height > 4 and el.height < 40:
                    rects.append((el.bbox, color))
    
    if not rects:
        continue

    # Find text chars that overlap with any highlight rect
    page_flagged = []
    for el in page:
        if isinstance(el, LTTextContainer):
            for line in el:
                line_chars = []
                in_flag = False
                for ch in line:
                    if isinstance(ch, LTChar):
                        cx = (ch.x0 + ch.x1) / 2
                        cy = (ch.y0 + ch.y1) / 2
                        matched = False
                        for (rx0, ry0, rx1, ry1), col in rects:
                            if rx0 - 1 <= cx <= rx1 + 1 and ry0 - 1 <= cy <= ry1 + 1:
                                matched = True
                                break
                        if matched:
                            line_chars.append(ch.get_text())
                            in_flag = True
                        else:
                            if in_flag and ch.get_text() == ' ':
                                line_chars.append(' ')
                            elif line_chars:
                                txt = ''.join(line_chars).strip()
                                if len(txt) > 3:
                                    page_flagged.append(txt)
                                line_chars = []
                                in_flag = False
                if line_chars:
                    txt = ''.join(line_chars).strip()
                    if len(txt) > 3:
                        page_flagged.append(txt)
    
    if page_flagged:
        flagged_items.append({
            'page': p_idx + 1,
            'matches': page_flagged
        })

with open(r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\scratch\turnitin_flagged.json', 'w', encoding='utf-8') as f:
    json.dump(flagged_items, f, indent=2, ensure_ascii=False)

print(f"Found flagged text on {len(flagged_items)} pages.")
for item in flagged_items[:20]:
    print(f"Page {item['page']}: {item['matches']}")
