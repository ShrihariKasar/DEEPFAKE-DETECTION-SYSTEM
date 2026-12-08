# -*- coding: utf-8 -*-
"""
WhatsApp-Robust Deepfake ResNet-18 Training Pipeline:
1. Sources 1,400+ Real (FFHQ) + 1,000 Fake (StyleGAN) from HuggingFace 140k-Real-and-Fake-Faces.
2. Sources 524 Real (LFW) + local real/WhatsApp/team photos (cropped via detect_face).
3. Sources ~998 Fake (FaceForensics++ cropped_images).
4. Applies WhatsApp-style JPEG compression (QF 45-85) + downscale/upscale augmentation
   to BOTH classes so the model does not confuse JPEG/mobile smoothing with deepfakes.
5. Fine-tunes ResNet-18 and saves best weights to model/best_resnet.pth.
"""

import os
import io
import sys
import glob
import time
import random
import shutil
import types

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(line_buffering=True)

import cv2
import numpy as np
import pandas as pd
import torch
from torch import nn, optim
from torch.utils.data import DataLoader, Dataset
from PIL import Image

try:
    from torchvision import models, transforms
except RuntimeError as e:
    if "torchvision::nms" in str(e) or "operator torchvision" in str(e):
        sys.modules['torchvision._meta_registrations'] = types.ModuleType('torchvision._meta_registrations')
        sys.modules['torchvision._autograd_registrations'] = types.ModuleType('torchvision._autograd_registrations')
        if 'torchvision' in sys.modules:
            del sys.modules['torchvision']
        from torchvision import models, transforms
    else:
        raise

random.seed(42)
np.random.seed(42)
torch.manual_seed(42)

device = "cuda" if torch.cuda.is_available() else "cpu"
print(f"[Train] Device: {device}")

DATA_DIR = "dataset_ready"
TRAIN_DIR = os.path.join(DATA_DIR, "train")
VAL_DIR = os.path.join(DATA_DIR, "val")

# Load OpenCV Haar cascades matching core/detector.py
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
face_alt_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_alt2.xml')


def crop_face_bgr(bgr, pad_ratio=0.35):
    if bgr is None:
        return None
    h, w = bgr.shape[:2]
    gray = cv2.cvtColor(bgr, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(45, 45))
    if len(faces) == 0:
        faces = face_alt_cascade.detectMultiScale(gray, scaleFactor=1.08, minNeighbors=4, minSize=(40, 40))
    if len(faces) > 0:
        x, y, fw, fh = max(faces, key=lambda b: b[2] * b[3])
        px, py = int(fw * pad_ratio), int(fh * pad_ratio)
        x1, y1 = max(0, x - px), max(0, y - py)
        x2, y2 = min(w, x + fw + px), min(h, y + fh + py)
        return bgr[y1:y2, x1:x2]
    return bgr


def prepare_dataset():
    print("\n--- STEP 1: BUILDING MULTI-SOURCE WHATSAPP-ROBUST DATASET ---")
    if os.path.exists(DATA_DIR):
        shutil.rmtree(DATA_DIR)
    for split in ("train", "val"):
        for cls in ("real", "fake"):
            os.makedirs(os.path.join(DATA_DIR, split, cls), exist_ok=True)

    # 1. Load HuggingFace 140k-Real-and-Fake-Faces parquet
    pq_files = glob.glob(os.path.expanduser(r"~\.cache\huggingface\hub\datasets--TheKernel01--140k-Real-and-Fake-Faces\**\*.parquet"), recursive=True)
    if not pq_files:
        raise FileNotFoundError("Parquet file for 140k-Real-and-Fake-Faces not found in HF cache!")
    df = pd.read_parquet(pq_files[0])
    df_real = df[df['label'] == 0].sample(n=1400, random_state=42)
    df_fake = df[df['label'] == 1].sample(n=1000, random_state=42)

    real_imgs_pil = []
    for _, row in df_real.iterrows():
        im = Image.open(io.BytesIO(row['image']['bytes'])).convert('RGB')
        real_imgs_pil.append(im)

    fake_imgs_pil = []
    for _, row in df_fake.iterrows():
        im = Image.open(io.BytesIO(row['image']['bytes'])).convert('RGB')
        fake_imgs_pil.append(im)

    print(f"[HF 140k] Loaded {len(real_imgs_pil)} Real (FFHQ) + {len(fake_imgs_pil)} Fake (StyleGAN)")

    # 2. Add LFW real faces (cropped with detect_face logic)
    lfw_dir = os.path.expanduser(r"~\.cache\huggingface\hub\datasets--marcelohaps--lfw")
    lfw_files = []
    if os.path.exists(lfw_dir):
        for root, _, files in os.walk(lfw_dir):
            for f in files:
                if f.lower().endswith(('.jpg', '.png')) and not f.endswith('.incomplete'):
                    lfw_files.append(os.path.join(root, f))
    random.shuffle(lfw_files)
    lfw_added = 0
    for p in lfw_files[:524]:
        bgr = cv2.imread(p)
        crop = crop_face_bgr(bgr, pad_ratio=0.35)
        if crop is not None:
            rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
            real_imgs_pil.append(Image.fromarray(rgb))
            lfw_added += 1

    # 3. Add local real & WhatsApp/team photos
    local_real_paths = []
    for root, _, files in os.walk("dataset/real"):
        for f in files:
            if f.lower().endswith(('.jpg', '.jpeg', '.png')):
                local_real_paths.append(os.path.join(root, f))
    for f in os.listdir("uploads"):
        if any(tag in f for tag in ("team-", "team1", "team3", "_real.", "WhatsApp")):
            if not f.startswith(("face_", "heatmap_", "overlay_")):
                local_real_paths.append(os.path.join("uploads", f))

    local_added = 0
    for p in local_real_paths:
        bgr = cv2.imread(p)
        crop = crop_face_bgr(bgr, pad_ratio=0.35)
        if crop is not None:
            rgb = cv2.cvtColor(crop, cv2.COLOR_BGR2RGB)
            pil_im = Image.fromarray(rgb)
            # Oversample local/WhatsApp real photos slightly (3x) to anchor real mobile selfies
            for _ in range(3):
                real_imgs_pil.append(pil_im)
            local_added += 1

    print(f"[Local/LFW Real] Added {lfw_added} LFW + {local_added} local/WhatsApp real faces (x3 anchored)")

    # 4. Add FaceForensics++ cropped_images fakes
    fake_subdirs = [os.path.join('cropped_images', d) for d in os.listdir('cropped_images') if os.path.isdir(os.path.join('cropped_images', d))]
    random.shuffle(fake_subdirs)
    ff_added = 0
    for sdir in fake_subdirs:
        imgs = [os.path.join(sdir, f) for f in os.listdir(sdir) if f.lower().endswith(('.png', '.jpg', '.jpeg'))]
        if imgs:
            bgr = cv2.imread(random.choice(imgs))
            if bgr is not None:
                rgb = cv2.cvtColor(bgr, cv2.COLOR_BGR2RGB)
                fake_imgs_pil.append(Image.fromarray(rgb))
                ff_added += 1
        if ff_added >= 998:
            break

    print(f"[FF++ Fake] Added {ff_added} FaceForensics++ deepfakes")

    # Balance counts
    min_len = min(len(real_imgs_pil), len(fake_imgs_pil))
    random.shuffle(real_imgs_pil)
    random.shuffle(fake_imgs_pil)
    real_imgs_pil = real_imgs_pil[:min_len]
    fake_imgs_pil = fake_imgs_pil[:min_len]

    split_idx = int(min_len * 0.85)
    for idx, im in enumerate(real_imgs_pil):
        dest = os.path.join(TRAIN_DIR, "real") if idx < split_idx else os.path.join(VAL_DIR, "real")
        im.resize((256, 256), Image.BILINEAR).save(os.path.join(dest, f"real_{idx:05d}.jpg"), quality=92)

    for idx, im in enumerate(fake_imgs_pil):
        dest = os.path.join(TRAIN_DIR, "fake") if idx < split_idx else os.path.join(VAL_DIR, "fake")
        im.resize((256, 256), Image.BILINEAR).save(os.path.join(dest, f"fake_{idx:05d}.jpg"), quality=92)

    print(f"[Dataset Ready] Train: {split_idx*2} ({split_idx}/class) | Val: {(min_len-split_idx)*2} ({min_len-split_idx}/class)")


class WhatsAppCompressionTransform:
    """Simulates WhatsApp JPEG re-compression and mobile downscale/upscale."""
    def __init__(self, p=0.65):
        self.p = p

    def __call__(self, img):
        if random.random() > self.p:
            return img
        # Optional downscale/upscale (mobile/screenshot effect)
        if random.random() < 0.5:
            w, h = img.size
            scale = random.uniform(0.55, 0.9)
            nw, nh = max(64, int(w * scale)), max(64, int(h * scale))
            img = img.resize((nw, nh), Image.BILINEAR).resize((w, h), Image.BILINEAR)
        # JPEG compression QF 45-85
        buf = io.BytesIO()
        qf = random.randint(45, 85)
        img.save(buf, format='JPEG', quality=qf)
        buf.seek(0)
        return Image.open(buf).convert('RGB')


class FaceDataset(Dataset):
    def __init__(self, folder, transform=None):
        self.samples = []
        self.transform = transform
        for f in os.listdir(os.path.join(folder, "real")):
            if f.endswith(('.jpg', '.png')):
                self.samples.append((os.path.join(folder, "real", f), 0))
        for f in os.listdir(os.path.join(folder, "fake")):
            if f.endswith(('.jpg', '.png')):
                self.samples.append((os.path.join(folder, "fake", f), 1))
        random.shuffle(self.samples)

    def __len__(self):
        return len(self.samples)

    def __getitem__(self, idx):
        path, label = self.samples[idx]
        img = Image.open(path).convert('RGB')
        if self.transform:
            img = self.transform(img)
        return img, label


def train_model():
    print("\n--- STEP 2: TRAINING WHATSAPP-ROBUST RESNET-18 ---")
    transform_train = transforms.Compose([
        WhatsAppCompressionTransform(p=0.65),
        transforms.RandomResizedCrop(224, scale=(0.82, 1.0)),
        transforms.RandomHorizontalFlip(p=0.5),
        transforms.RandomRotation(8),
        transforms.ColorJitter(brightness=0.15, contrast=0.15, saturation=0.1),
        transforms.ToTensor(),
        transforms.Normalize([0.5, 0.5, 0.5], [0.5, 0.5, 0.5])
    ])

    transform_val = transforms.Compose([
        transforms.Resize((224, 224)),
        transforms.ToTensor(),
        transforms.Normalize([0.5, 0.5, 0.5], [0.5, 0.5, 0.5])
    ])

    train_data = FaceDataset(TRAIN_DIR, transform=transform_train)
    val_data = FaceDataset(VAL_DIR, transform=transform_val)

    train_loader = DataLoader(train_data, batch_size=64, shuffle=True, num_workers=0)
    val_loader = DataLoader(val_data, batch_size=64, shuffle=False, num_workers=0)

    model = models.resnet18(weights=models.ResNet18_Weights.IMAGENET1K_V1)
    # Unfreeze layer3, layer4, and fc (last 32 parameters)
    for param in list(model.parameters())[:-32]:
        param.requires_grad = False
    model.fc = nn.Linear(model.fc.in_features, 2)
    model = model.to(device)

    EPOCHS = 5
    criterion = nn.CrossEntropyLoss(label_smoothing=0.05)
    optimizer = optim.AdamW(filter(lambda p: p.requires_grad, model.parameters()), lr=1.5e-4, weight_decay=1e-4)
    scheduler = optim.lr_scheduler.CosineAnnealingLR(optimizer, T_max=EPOCHS)

    best_val_acc = 0.0
    os.makedirs("model", exist_ok=True)
    best_path = os.path.join("model", "best_resnet.pth")

    for epoch in range(1, EPOCHS + 1):
        t0 = time.time()
        model.train()
        tr_loss, tr_correct, tr_total = 0.0, 0, 0
        for imgs, labels in train_loader:
            imgs, labels = imgs.to(device), labels.to(device)
            optimizer.zero_grad()
            out = model(imgs)
            loss = criterion(out, labels)
            loss.backward()
            optimizer.step()

            tr_loss += loss.item() * imgs.size(0)
            tr_correct += (out.argmax(dim=1) == labels).sum().item()
            tr_total += labels.size(0)

        scheduler.step()

        model.eval()
        val_correct, val_total = 0, 0
        with torch.no_grad():
            for imgs, labels in val_loader:
                imgs, labels = imgs.to(device), labels.to(device)
                out = model(imgs)
                val_correct += (out.argmax(dim=1) == labels).sum().item()
                val_total += labels.size(0)

        tr_acc = 100.0 * tr_correct / tr_total
        val_acc = 100.0 * val_correct / val_total
        dt = time.time() - t0
        print(f"Epoch {epoch}/{EPOCHS} ({dt:.1f}s) | Train Loss: {tr_loss/tr_total:.4f} | Train Acc: {tr_acc:.2f}% | Val Acc: {val_acc:.2f}%")

        if val_acc >= best_val_acc:
            best_val_acc = val_acc
            torch.save(model.state_dict(), best_path)
            print(f"  -> Saved new best model ({best_val_acc:.2f}%) to {best_path}")

    print(f"\n[Done] Best Validation Accuracy: {best_val_acc:.2f}%")


if __name__ == "__main__":
    prepare_dataset()
    train_model()
