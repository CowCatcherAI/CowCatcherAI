# 🐄 CowCatcher AI
### Automatic heat and calving detection for dairy farms — free, open source, runs on your own computer

<p align="left">
  <a href="https://jacobsfarm.github.io/website/"><img src="https://img.shields.io/badge/Website-cowcatcherai.com-blue?logo=googlechrome&logoColor=white" alt="Website"></a>
  <a href="https://huggingface.co/spaces/CowcatcherAI/CowCatcherAI"><img src="https://img.shields.io/badge/🤗%20Hugging%20Face-Try%20it-yellow" alt="Hugging Face"></a>
  <a href="https://t.me/+SphG4deaWVNkYTQ8"><img src="https://img.shields.io/badge/Telegram-Join%20Chat-2CA5E0?logo=telegram&logoColor=white" alt="Telegram"></a>
  <a href="https://github.com/ESchouten/ai-detector"><img src="https://img.shields.io/badge/GitHub-AI--Detector-181717?logo=github&logoColor=white" alt="AI Detector"></a>
</p>

CowCatcher AI watches your barn cameras 24/7 and sends a photo and video to your phone the moment a cow **mounts** another cow (the main sign of heat). **CalvingCatcher** does the same for **calving** (water bag, legs, head, calf). All video is processed on your own computer; nothing goes to the cloud.

![CowCatcher Overview](https://github.com/user-attachments/assets/cee1e5f5-f9ae-4241-b8ad-8a9313b4a70c)

> **Latest model:** `cowcatcherV17.2` · **Software:** [AI Detector](https://github.com/ESchouten/ai-detector) (this repository holds the models' configs, scripts and docs)

---

## 🧭 What is this, and what software do I use?

CowCatcher AI is made of two parts that work together:

| Part | What it is | Where you get it |
| :-- | :-- | :-- |
| **The AI models** (CowCatcher, CalvingCatcher) | The trained "brain" that recognises mounting (heat) or calving | Built into the app and kept up to date automatically; developed in this project |
| **The software: AI Detector** | The program you install on your own computer. It connects to your cameras, runs the models, saves the detections and alerts your phone | **[Download it under Releases](https://github.com/ESchouten/ai-detector/releases)** |

**You only have to install one program: AI Detector.** This is how it works:

1. 📥 **Download** AI Detector from the [Releases page](https://github.com/ESchouten/ai-detector/releases) (Windows, macOS or Linux/Docker) and install it.
2. 📷 **Cameras connect automatically.** Setup opens in your browser and finds the IP cameras on your network by itself. You only check the pictures and name each camera.
3. 🎯 **Choose what to detect.** Pick the preset **Cow Catcher** for **heat** (mounting) or **Calving Catcher** for **calving**. You can use both on the same camera.
4. 📱 **Get alerts.** Detections arrive on your phone through Telegram with a photo and video. You decide what to do.

Everything runs locally on your own computer. No cloud, no subscription.

---

## 👉 Where do I start?

**All the information is on the website: [jacobsfarm.github.io/website](https://jacobsfarm.github.io/website/).** It is available in 10 languages. Follow the steps in order:

| # | I want to… | Go to |
| :-: | :-- | :-- |
| 0 | Try it first, without installing | [Hugging Face demo](https://huggingface.co/spaces/CowcatcherAI/CowCatcherAI) |
| 1 | Choose a computer and cameras | [Hardware guide](https://jacobsfarm.github.io/website/installation/hardware/) |
| 2 | Download and install the app | [Windows](https://jacobsfarm.github.io/website/installation/download/Windows/) · [macOS](https://jacobsfarm.github.io/website/installation/download/macOS/) · [Linux / Docker / Jetson](https://jacobsfarm.github.io/website/installation/download/docker/) |
| 2b | Find my camera's RTSP address | [Camera RTSP reference](#-camera-rtsp-url-reference) |
| 3 | Learn the app (recordings, cameras, alerts) | [Using the app](https://jacobsfarm.github.io/website/installation/options/) |
| 4 | Watch a video guide | [Tutorials](https://jacobsfarm.github.io/website/tutorials/) |
| 5 | Fine-tune settings (advanced) | [Configuration reference](https://jacobsfarm.github.io/website/installation/configuration/) |
| 6 | Get help or share ideas | [Ask an AI first](#-ask-an-ai-first--it-solves-almost-everything) · [Telegram](https://t.me/+SphG4deaWVNkYTQ8) · [Facebook](https://www.facebook.com/groups/1765616710830233) · [cowcatcherai@gmail.com](mailto:cowcatcherai@gmail.com) |

**More about the project:** [CowCatcher (heat)](https://jacobsfarm.github.io/website/projects/cowcatcher/) · [CalvingCatcher (calving)](https://jacobsfarm.github.io/website/projects/calvingcatcher/) · [AI Detector app](https://jacobsfarm.github.io/website/projects/ai-detector/) · [About us](https://jacobsfarm.github.io/website/about-us/) · [Research](https://jacobsfarm.github.io/website/research/) · [Collaborate / become a dealer](https://jacobsfarm.github.io/website/collaborate/)

---

## ⚡ The short version

1. **Cameras:** any IP camera with **RTSP**, mounted 4–5 m high, angled ~45° down, with light or IR at night, wired (not Wi-Fi). Enable RTSP in the camera app (Reolink: *Network → Advanced → Server Settings*).
2. **Computer:** Mac mini (Apple Silicon, recommended), a PC with an NVIDIA GPU, or any Windows 10/11 PC (a refurbished office PC is enough for 1–2 cameras).
3. **Install [AI Detector](https://github.com/ESchouten/ai-detector/releases)** and open it. Setup continues in your browser in three steps: **cameras → detection → start**.
4. **Pick a preset:** *Cow Catcher* (heat) or *Calving Catcher* (calving). The model downloads itself (about 2 GB, first start only) and stays up to date.
5. **Connect Telegram** (Settings → Alerts): create a bot with @BotFather, paste the token, scan the QR code. Optionally add a phone alarm (ntfy) and an AI check (Gemini) against false alarms.

Done — alerts arrive on your phone with photo and video. Confirm or reject each one with 👍 / 👎.

---

## 🗂️ What is in this repository

```
CowCatcherAI/
├── README.md              ← you are here
├── AGENTS.md              ← briefing for AI assistants / chatbots (also useful as a project summary)
├── config.json            ← complete template with EVERY option of the detector
├── presets/               ← ready-made example configs (heat, calving, Home Assistant, …)
│   └── README.md          ← what each example does
├── docs/
│   ├── config-reference.md   ← every config.json option explained
│   ├── docker.md             ← Linux, Docker and Jetson install
│   ├── health-heartbeat.md   ← get warned when the computer stops
│   └── mac-mini-24-7.md      ← keep a Mac mini awake and auto-restarting
├── training/              ← train your own model (optional)
│   ├── train.py
│   ├── dataset.example.yaml
│   └── README.md
└── LICENSE
```

| I need… | File |
| :-- | :-- |
| A config with every possible setting | [config.json](config.json) → explained in [docs/config-reference.md](docs/config-reference.md) |
| An example for my situation | [presets/](presets/README.md) |
| Docker / Linux / Jetson | [docs/docker.md](docs/docker.md) |
| To be warned when the system goes down | [docs/health-heartbeat.md](docs/health-heartbeat.md) |
| To train or improve a model | [training/](training/README.md) |

---

## 📷 Camera RTSP URL reference

Replace `[IP]` with your camera's IP address and `[PASS]` with its password. Default username is `admin`, port `554`. Prefer the **Sub** stream where available: sharp enough for the AI and far less load on the computer. AI Detector finds most cameras by itself; use these addresses only when you must enter a stream URL (*Enter a stream URL instead*).

| Brand | Stream | RTSP URL |
| :---- | :----- | :------- |
| **Reolink** | Main | `rtsp://admin:[PASS]@[IP]:554/h264Preview_01_main` |
|  | Sub | `rtsp://admin:[PASS]@[IP]:554/h264Preview_01_sub` |
| **Dahua / Amcrest** | Main | `rtsp://admin:[PASS]@[IP]:554/cam/realmonitor?channel=1&subtype=0` |
|  | Sub | `rtsp://admin:[PASS]@[IP]:554/cam/realmonitor?channel=1&subtype=1` |
| **Hikvision / Annke** | Main | `rtsp://admin:[PASS]@[IP]:554/Streaming/Channels/1` |
|  | Sub | `rtsp://admin:[PASS]@[IP]:554/Streaming/Channels/101` |
| **Axis** | H.264 | `rtsp://admin:[PASS]@[IP]:554/axis-media/media.amp?videocodec=h264` |
| **TP-Link Tapo** | Main | `rtsp://admin:[PASS]@[IP]:554/stream1` |
|  | Sub | `rtsp://admin:[PASS]@[IP]:554/stream2` |
| **Foscam** | Main | `rtsp://admin:[PASS]@[IP]:554/videoMain` |
|  | Sub | `rtsp://admin:[PASS]@[IP]:554/videoSub` |
| **Uniview** | Main | `rtsp://admin:[PASS]@[IP]:554/unicast/c1/s0/live` |
|  | Sub | `rtsp://admin:[PASS]@[IP]:554/unicast/c1/s2/live` |
| **D-Link** | Main | `rtsp://admin:[PASS]@[IP]:554/live1.sdp` |
| **Wyze** | Main | `rtsp://admin:[PASS]@[IP]:554/live` |
| **Ctronic** | Main | `rtsp://admin:[PASS]@[IP]:554/11` |
| **Ubiquiti UniFi** | Main | `rtsps://[IP]:[RTSPS_PORT]/[RTSP_ALIAS]?enableSrtp` |

> **Not listed?** Search "[your camera brand] RTSP URL", or test your stream in **VLC** → *Media → Open Network Stream*.
> **NVR users:** IP and password are usually the same for all cameras; only the path changes (e.g. `h264Preview_01_main`, `h264Preview_02_main`).

---

## ⚙️ Settings

Most people never edit a file: use **Settings** in the app. Presets set everything and keep the model up to date.

For special cases use **Settings → Advanced** (this is your `config.json`) or edit the file directly.

### Where are my settings?

| System | Data folder (contains `config.json`, models, recordings) |
| :-- | :-- |
| macOS | `~/Library/Application Support/AI Detector` |
| Linux | `~/.local/share/ai-detector` |
| Docker | the `example` folder next to the Compose file |
| Windows | see [Windows guide](https://jacobsfarm.github.io/website/installation/download/Windows/) / Settings → Advanced in the app |

Make a backup first with **Settings → Back up** (it contains camera passwords and tokens: keep it safe).

### Most used options

| Option (in `yolo`) | Effect |
| :-- | :-- |
| `confidence` | Sensitivity. ~`0.86` more alerts (more false ones), `0.87` balanced, `0.88+` fewer false alerts but may miss a quick mount |
| `frames_min` | Frames that must match before an alert. Higher = fewer false alarms |
| `cooldown` | Quiet time per class after an alert (seconds). Calving uses 900 |
| `timeout` / `time_max` | When an event ends / maximum event length |

More: [docs/config-reference.md](docs/config-reference.md).

---

## 🤖 Ask an AI first — it solves almost everything

Chatting with an AI assistant (Claude, ChatGPT, Gemini, …) gets you very far: in almost all cases the solution to your problem is found this way, in your own language, at any hour.

1. Open your AI chat.
2. Give it this repository: paste the link <https://github.com/CowCatcherAI/CowCatcherAI> or upload [AGENTS.md](AGENTS.md). That file tells the AI what CowCatcher AI is and how to help you.
3. Describe your problem or question (what you see, which computer and camera, any error message). Never paste passwords, bot tokens or API keys.

Still no answer? **Send us an email** — this is our second line of help:

- 📧 **[cowcatcherai@gmail.com](mailto:cowcatcherai@gmail.com)** — describe your problem, your computer and camera, and attach the diagnostics file (Settings → Logs → Download diagnostics).

You can also ask fellow farmers in the community:

- 📱 [Telegram: CowCatcher AI Chat](https://t.me/+SphG4deaWVNkYTQ8)
- 💬 [Facebook: CowCatcher AI Group](https://www.facebook.com/groups/1765616710830233)

---

## ❓ Troubleshooting

| Problem | Try this |
| :-- | :-- |
| Setup does not open | Go to `http://localhost/` (on another device: `http://aidetector.local/`) |
| Camera not found | Same network? RTSP enabled? Test the address in VLC (*Media → Open Network Stream*), then use *Enter a stream URL instead* |
| No Telegram message | Check bot token and chat ID, and press **Start** in the bot chat. Use *Send test alert* in Settings → Alerts |
| Many false alarms | Raise `confidence` / `frames_min`, use the AI check (Gemini), or draw an area (`areas`) to ignore feed alleys |
| App closes at once (own `config.json`) | JSON syntax error: missing `"` or `,`, or a decimal comma instead of a point |
| Computer stops at night | Use a cable, disable sleep (see [Mac guide](docs/mac-mini-24-7.md)), add a [heartbeat](docs/health-heartbeat.md) |

Still stuck? **Settings → Logs → Download diagnostics**, check it for camera addresses, and email it to [cowcatcherai@gmail.com](mailto:cowcatcherai@gmail.com) (or ask in the [Telegram group](https://t.me/+SphG4deaWVNkYTQ8)).

---

## 🤝 Community

Help improve the model by sharing your detections: go to **Recordings** in AI Detector, use **Export** to download the detections as a ZIP (choose *Only the original photos* for a small file) and send it to us via [Telegram](https://t.me/+SphG4deaWVNkYTQ8) or by email to [cowcatcherai@gmail.com](mailto:cowcatcherai@gmail.com). Developers, researchers and installers (dealers) are welcome too: see [Collaborate](https://jacobsfarm.github.io/website/collaborate/).

## 📄 License and disclaimer

Models: **AGPL-3.0** (built on [Ultralytics YOLO](https://github.com/ultralytics/ultralytics)). Please link back to this repository. Not for commercial use or redistribution without permission; installing for other farmers and charging for *service* (not software) is allowed, see the dealer rules on the website.

This software is provided "as is". It is an assistive tool — **not a substitute for veterinary advice or checking the animal yourself**. The authors accept no liability for missed detections, false alarms or decisions based on this software.
