import os
from core.detector import DeepfakeDetector

det = DeepfakeDetector()

tests = [
    ('WhatsApp Real', r'uploads\40389449-5f9e-48fc-998b-2f0f1cd81413_WhatsApp Image 2026-02-21 at 7.13.48 PM.jpeg'),
    ('Team Real', r'uploads\85534b117435_team-sakshi.jpeg'),
    ('Leonardo AI Card', r'C:\Users\shree\.gemini\antigravity\brain\53f8906d-74ae-4a3e-b23f-fe8d1115e844\.user_uploaded\media_1796716228303_c4282bff.jpg'),
]

for label, p in tests:
    if os.path.exists(p):
        res = det.analyze_image(p, output_dir='scratch')
        print(f"{label:22s}: {res['verdict']:18s} | Conf: {res['confidence']}% | Fake: {res['fake_prob']}% | Real: {res['real_prob']}%")
