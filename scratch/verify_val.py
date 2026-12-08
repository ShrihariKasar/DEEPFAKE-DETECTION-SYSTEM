import os
import glob
from core.detector import DeepfakeDetector

det = DeepfakeDetector()

for cls in ['real', 'fake']:
    files = sorted(glob.glob(f'dataset_ready/val/{cls}/*'))[:10]
    correct = 0
    print(f'=== VAL {cls.upper()} ===')
    for f in files:
        res = det.analyze_image(f, output_dir='scratch')
        pred = 'fake' if res['is_fake'] else 'real'
        if pred == cls:
            correct += 1
        print(f"  {os.path.basename(f)}: {res['verdict']} (fake={res['fake_prob']}%, real={res['real_prob']}%)")
    print(f"{cls.upper()} Acc: {correct}/{len(files)}")
