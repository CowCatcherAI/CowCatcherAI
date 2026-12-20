# Linux, Docker and Jetson

Use this for a Linux PC, a NAS/server, or an NVIDIA Jetson Orin. The complete, always up-to-date guide is on the website:
<https://jacobsfarm.github.io/website/installation/download/docker/>

## Which route?

| Your computer | Route | Detection runs on |
| :-- | :-- | :-- |
| Ubuntu 22.04 / 24.04 desktop (amd64) | A — `.deb` package from the [releases page](https://github.com/ESchouten/ai-detector/releases) | CPU |
| Linux PC with NVIDIA GPU | B — Docker | NVIDIA GPU |
| NVIDIA Jetson Orin (JetPack 7.2) | C — Docker | Jetson GPU (TensorRT) |

## Route B / C in short

Needs the NVIDIA driver, Docker Engine and the NVIDIA Container Toolkit.

```bash
git clone https://github.com/ESchouten/ai-detector.git
cd ai-detector/example
sudo docker compose up -d
```

Open `http://localhost/` (or `http://<computer-IP>/`) and finish setup in the browser. Settings, models and recordings are stored in the `example` folder next to the Compose file.

| Task | Command |
| :-- | :-- |
| Update | `sudo docker compose pull && sudo docker compose up -d` |
| Stop | `sudo docker compose down` |
| Logs | `sudo docker compose logs -f` |
| Start at boot | `sudo systemctl enable --now docker` |

If Docker does not know the `nvidia` runtime: `sudo nvidia-ctk runtime configure --runtime=docker && sudo systemctl restart docker`.

> The old setup with `config.json` mounted into an `ai-detector` image and a separate `ai-detector-web` image is replaced by one image and one Compose file.
