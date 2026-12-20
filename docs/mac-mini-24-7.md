# Mac mini as a 24/7 server

Run these once in Terminal so the Mac comes back after a power cut and never sleeps.

**Restart automatically after a power failure**

```bash
sudo pmset -a autorestart 1
pmset -g | grep autorestart      # should show: autorestart 1
```

**Never sleep**

```bash
sudo pmset -a sleep 0 displaysleep 0 disksleep 0
pmset -g | grep -E "sleep|disablesleep"      # should show 0 for sleep, displaysleep, disksleep
```

Also in AI Detector's menu-bar menu: switch on **Open at login**. While monitoring is on, the app keeps the Mac awake by itself. Use a network cable, not Wi-Fi.

Full macOS guide: <https://jacobsfarm.github.io/website/installation/download/macOS/>
