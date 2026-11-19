# -*- coding: utf-8 -*-
"""
Generate a copy of the PowerPoint presentation for Group ID: A20
Title: AI-Based Deepfake Detection and Verification System
Department: Department of Computer Engineering
Guide: Ms. P. R. Dholi
Students:
- Siddhi Satish Dandgawal (16)
- Sakshi Gosavi (28)
- Priyanka Dargude (72)
- Eshvari Gaikwad (22)
"""

import pptx
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor

def update_presentation():
    input_path = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\Project Presentation.pptx'
    output_path = r'S:\GitHub_NEW\Projects\DEEPFAKE-DETECTION-By-Sakshi\DOcs\Project_Presentation_A20_Computer_Engg.pptx'

    prs = pptx.Presentation(input_path)
    
    # Slide 0: Title Slide
    s0 = prs.slides[0]
    for shape in s0.shapes:
        if shape.has_text_frame:
            for p in shape.text_frame.paragraphs:
                text = p.text
                if "Title of the Project" in text or "“Title of the Project”" in text:
                    p.text = "AI-Based Deepfake Detection and Verification System"
                    p.font.bold = True
                    p.font.size = Pt(28)
                elif "Name of your Guide" in text:
                    p.text = "Under the Guidance of: Ms. P. R. Dholi"
                    p.font.bold = True
                    p.font.size = Pt(14)
                elif "Name of Student 1" in text:
                    shape.text_frame.text = (
                        "Group ID-A20\n\n"
                        "Presented by:\n"
                        "Siddhi Satish Dandgawal (16)\n"
                        "Sakshi Gosavi (28)\n"
                        "Priyanka Dargude (72)\n"
                        "Eshvari Gaikwad (22)\n\n"
                        "Guide: Ms. P. R. Dholi\n\n"
                        "Department of Computer Engineering\n"
                        "Matoshri College of Engineering and Research Centre, Nashik"
                    )
                    break
                elif "Department of Artificial Intelligence" in text or "AI & DS" in text:
                    p.text = "Department of Computer Engineering\nMatoshri College of Engineering & Research Centre, Nashik"
                    p.font.bold = True

    # Update all subsequent slides footers/text from AI&DS to Computer Engineering
    for slide_idx, slide in enumerate(prs.slides):
        for shape in slide.shapes:
            if shape.has_text_frame:
                for p in shape.text_frame.paragraphs:
                    if "Department of AI&DS" in p.text:
                        p.text = p.text.replace("Department of AI&DS", "Department of Computer Engineering")
                    elif "AI & DS" in p.text:
                        p.text = p.text.replace("AI & DS", "Computer Engineering")
                    elif "AI&DS" in p.text:
                        p.text = p.text.replace("AI&DS", "Computer Engineering")

    prs.save(output_path)
    print(f"Successfully generated presentation copy at: {output_path}")

if __name__ == '__main__':
    update_presentation()

