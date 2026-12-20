"""Train a CowCatcher / CalvingCatcher model (Ultralytics YOLO).

Usage:
    pip install ultralytics
    python train.py                      # uses dataset.yaml next to this script
    python train.py --data my.yaml       # another dataset
    python train.py --device cpu         # no GPU
    python train.py --fraction 0.05      # quick test on 5% of the data

See training/README.md for the dataset layout and what the settings mean.
"""
import argparse
import os

os.environ["KMP_DUPLICATE_LIB_OK"] = "TRUE"  # avoids a duplicate-OpenMP crash on Windows

from ultralytics import YOLO

parser = argparse.ArgumentParser(description="Train a CowCatcher AI model")
parser.add_argument("--base-model", default="yolo26m.pt", help="starting weights (default: yolo26m.pt)")
parser.add_argument("--data", default="dataset.yaml", help="dataset YAML (default: dataset.yaml)")
parser.add_argument("--epochs", type=int, default=400)
parser.add_argument("--patience", type=int, default=10, help="stop after N epochs without improvement")
parser.add_argument("--batch", type=int, default=16)
parser.add_argument("--imgsz", type=int, default=640, help="keep 640: AI Detector expects this")
parser.add_argument("--device", default="0", help="GPU index (0) or 'cpu'")
parser.add_argument("--fraction", type=float, default=1.0, help="share of the dataset to use (1.0 = all)")
args = parser.parse_args()

model = YOLO(args.base_model)

model.train(
    data=args.data,
    imgsz=args.imgsz,
    batch=args.batch,
    epochs=args.epochs,
    patience=args.patience,
    fraction=args.fraction,
    save_period=5,      # save a checkpoint every 5 epochs
    workers=0,          # 0 = no extra loader processes (most stable on Windows)
    device=int(args.device) if args.device.isdigit() else args.device,

    # Augmentation
    augment=True,       # general augmentation on/off
    degrees=10,         # rotation up to 10 degrees
    translate=0.1,      # shift up to 10%
    scale=0.5,          # scale between 0.5x and 1.5x
    fliplr=0.5,         # 50% chance of a horizontal flip
    hsv_h=0.015,        # small hue variations
    hsv_s=0.7,          # saturation variations
    hsv_v=0.4,          # brightness variations
    mosaic=1.0,         # mosaic: combine 4 images into one
)
