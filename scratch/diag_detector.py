import os
import glob
from core.detector import DeepfakeDetector

det = DeepfakeDetector()

for cls in ['real', 'fake']:
    folder = os.path.join('dataset_ready', 'val', cls)
    if os.path.exists(folder):
        files = sorted(glob.glob(os.path.join(folder, '*')))[:8]
        print(f'=== {cls.upper()} val samples ===')
        for f in files:
            res = det.analyze_image(f, output_dir='scratch')
            print(f'  {os.path.basename(f)}: {res["verdict"]} | fake={res["fake_prob"]}% real={res["real_prob"]}%')

# Also check dataset/ if exists
if os.path.exists('dataset'):
    for cls in os.listdir('dataset'):
        p = os.path.join('dataset', cls)
        if os.path.isdir(p):
            files = sorted(glob.glob(os.path.join(p, '*')))[:5]
            print(f'=== dataset/{cls} ===')
            for f in files:
                if os.path.isfile(f):
                    res = det.analyze_image(f, output_dir='scratch')
                    print(f'  {os.path.basename(f)}: {res["verdict"]} | fake={res["fake_prob"]}% real={res["real_prob"]}%')
