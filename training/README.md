# Training your own model

Optional. You only need this to improve or adapt the vision model. Running CowCatcher does **not** need it.

> 🤗 **All information about the models** (weights, benchmarks, train script) is on Hugging Face: **<https://huggingface.co/CowcatcherAI>**

## Steps

1. Collect images (the **Export** button on AI Detector's Recordings page downloads your detections as a ZIP).
2. Label them in YOLO format (class + box per `.txt` file) with any annotation tool.
3. Copy `dataset.example.yaml` to `dataset.yaml` and set `path`.
4. Install and train:

```powershell
pip install ultralytics
python train.py
```

The best weights end up in `runs/detect/train*/weights/best.pt`. Put that file (or its URL) in the `yolo.model` field of your [config.json](../config.json).

## What `train.py` sets

| Setting | Value | Meaning |
| :-- | :-- | :-- |
| base model | `yolo26m.pt` | Medium-sized Ultralytics YOLO: good balance of speed and accuracy |
| `imgsz` | 640 | Models are trained at 640; AI Detector also expects 640 |
| `epochs` / `patience` | 400 / 10 | Training stops early after 10 epochs without improvement |
| `batch` | 16 | Lower it if you run out of GPU memory |
| `fraction` | 1.0 | Use less (e.g. `0.05`) for a quick test run |
| `workers` | 0 | Most stable on Windows |
| augmentation | rotate 10°, shift 10%, scale ±50%, flip 50%, HSV, mosaic | Makes the model robust to camera angle and light |

## Notes

- Datasets from farms are **private** and not published. Only models, scripts and annotation rules are open.
- Models are AGPL-3.0 (inherited from Ultralytics).
- Published models, benchmarks and the official train script: see the [Research page](https://jacobsfarm.github.io/website/research/) and [Hugging Face](https://huggingface.co/CowcatcherAI).
