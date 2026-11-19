import docx

doc = docx.Document(r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\R_Paper.docx')

print(f"Total Paragraphs: {len(doc.paragraphs)}")
with open(r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\r_paper_raw_dump.txt', 'w', encoding='utf-8') as f:
    f.write("=== PARAGRAPHS ===\n")
    for i, p in enumerate(doc.paragraphs):
        f.write(f"[P{i}|{p.style.name}] {p.text}\n")
    
    f.write(f"\n=== TABLES ({len(doc.tables)}) ===\n")
    for t_idx, table in enumerate(doc.tables):
        f.write(f"\n--- TABLE {t_idx} ({len(table.rows)} rows x {len(table.columns)} cols) ---\n")
        for r_idx, row in enumerate(table.rows):
            cells = [c.text.strip().replace('\n', ' ') for c in row.cells]
            f.write(f"R{r_idx}: {' | '.join(cells)}\n")

print("Dumped to r_paper_raw_dump.txt")

