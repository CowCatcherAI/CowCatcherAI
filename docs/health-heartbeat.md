# Heartbeat (get warned when the computer stops)

If the power fails, the PC crashes or the internet is gone, AI Detector cannot send anything itself. A **heartbeat** solves this: the detector calls an address every minute while it runs, and a service such as [Healthchecks.io](https://healthchecks.io) or Uptime Kuma warns you (for example via Telegram) when the calls stop.

Add this block at the **top level** of `config.json` (next to `detectors`):

```json
"health": {
  "url": "https://hc-ping.com/<your-id>",
  "method": "GET",
  "interval": 60
}
```

- `interval` is in seconds. Match it to the period you set in Healthchecks.io.
- Optional: `timeout` (default 5 s), `headers`, `body`.
- In the app you can also set this under **Settings → Advanced**.

Tutorial: <https://jacobsfarm.github.io/website/tutorials/> (heartbeat with Healthchecks.io).
