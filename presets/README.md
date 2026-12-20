# Example configs

Ready-made `config.json` examples for the Advanced users of AI Detector. Most people do **not** need these: pick a preset (Cow Catcher / Calving Catcher) in the app and everything is set for you.

To use one: copy it, rename it to `config.json`, fill in the `<placeholders>` (camera address, Telegram token and chat ID), and put it in the AI Detector data folder (see the main [README](../README.md#where-are-my-settings)). Every option is explained in [docs/config-reference.md](../docs/config-reference.md).

| File | Detects | Alerts to | Notes |
| :-- | :-- | :-- | :-- |
| [heat-basic.json](heat-basic.json) | Heat (mounting) | Telegram | Simplest starting point |
| [heat-two-telegram.json](heat-two-telegram.json) | Heat | Two Telegram chats | Newer model V17, stricter confidence 0.89 |
| [heat-ai-check.json](heat-ai-check.json) | Heat | Telegram | Extra false-alarm filter with a vision language model (Gemini) |
| [heat-home-assistant.json](heat-home-assistant.json) | Heat | Home Assistant webhook | Several cameras, lower confidence 0.7 + webhook at 0.9 |
| [calving.json](calving.json) | Calving | Telegram | Waterbag, legs, head, body, calf; 15 min cooldown |
| [calving-two-telegram.json](calving-two-telegram.json) | Calving | Two Telegram chats | Saves every frame to disk |
| [heat-and-calving.json](heat-and-calving.json) | Heat **and** calving | Telegram | Two detectors in one file |
| [security-person-car.json](security-person-car.json) | Persons and cars (general model) | Two Telegram chats | Not for cows: shows the general model |

Camera passwords and tokens in these files are placeholders. Never publish your own filled-in file.
