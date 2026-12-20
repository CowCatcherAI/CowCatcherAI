# config.json — every option

This is the reference for [`config.json`](../config.json) (the "Advanced" page in AI Detector). Generated from the official schema of AI Detector and the website's [configuration reference](https://jacobsfarm.github.io/website/installation/configuration/).

- The file is one JSON object. Only `detectors` is required.
- Everything for one camera group sits in one object inside `detectors`: `detection`, `yolo`, `vlm`, `exporters`.
- `onnx` and `health` sit at the top level.
- JSON has no comments. Use a decimal **point** (`0.85`, not `0,85`). Remove every block you do not use (for example `webhook`) before you start.
- Restart (or save in the app) after a change. Changing detection settings makes a preset-based detector a "custom detector": it stops receiving newer models by itself.
- Recommended: leave this file alone and use the preset + app. Edit only for special cases.

Class names per model — use them as keys in `confidence` and `cooldown`:

| Preset | Classes |
| :-- | :-- |
| Cow Catcher | `mounting` |
| Calving Catcher (and Low Power) | `waterbag`, `legs`, `head`, `body`, `calf` |
| Calving Catcher Tailup | `tail_up` |
| General (yolo26m.pt) | the 80 COCO classes: `person`, `car`, `dog`, `cow`, `horse`, `sheep`, … |

A class not present in a `confidence` map is ignored.

## Top level

Location: `{ … }`

The file itself is one JSON object with at most these four keys. Only `detectors` is required.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `detectors` | array | — | yes | ≥ 1 | The list of detectors. Each detector is one object with `detection`, `yolo`, `vlm` and `exporters`. The order is the order in the app; the name of a detector is kept in `app.json`, not here. |
| `onnx` | object | — | no | — | Settings for the detection engine on Windows and Linux. See onnx. Normally left out. |
| `health` | object \| null | `null` | no | — | A heartbeat: an address the detector calls while it runs, so a service such as Healthchecks.io can warn you when it stops. See health. |
| `$schema` | string \| null | `null` | no | — | Optional link to the schema, so an editor such as VS Code can check the file and suggest keys while you type. Has no effect on detection. |

## detection — cameras and sampling

Location: `detectors[ ].detection`

Which cameras a detector watches and how often it looks. Required in every detector. The app fills in `source` when you tick cameras in the detector editor.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `source` | string \| string[] | — | yes | — | One camera or a list. An RTSP or HTTP stream (`rtsp://user:pass@192.168.1.20:554/…`), a local image or video file, an HTTP video, or a camera index as text such as `"0"`. Each source may appear only once per detector. Detectors that use exactly the same address share one camera connection. |
| `interval` | number (seconds) | `0` | no | ≥ 0 | Minimum time between two analysed pictures. `0` analyses as fast as the computer can. Calving Catcher uses `1`, its Low Power mode `5`. A higher value asks less of the computer but notices an event later. |
| `frame_retention` | integer | `15` | no | > 0 | How many pictures per camera are kept for each evaluation: the newest is analysed, the earlier ones give context and make the event video smooth. |
| `frames_width` | integer (pixels) | `1280` | no | ≥ 2 | Maximum width of the pictures. Larger pictures are scaled down with the same aspect ratio; smaller ones are never enlarged. Tail Up uses `2560` to see tails from further away. |
| `areas` | object | — | no | — | Watch only part of a picture. Per source (the same text as in `source`), a list of at least three corners `[x, y]`, as fractions from 0 to 1 of the width and height. A detection counts only when the middle of its box is inside. Easiest to draw in the detector editor under Whole picture. |

## yolo — the AI model and event rules

Location: `detectors[ ].yolo`

The vision model and when a series of detections becomes one event (a recording and an alert). These are the settings you change most often, for example for the calf or for fewer false alarms.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `model` | string | — | yes | — | The model: a web address (as in the presets), a local `.pt`, `.onnx` or `.engine` file, or a standard Ultralytics name such as `yolo26m.pt`. Downloaded once and then prepared for your hardware. |
| `confidence` | number \| { class: number } | `0` | no | 0 – 1 | How sure the AI must be. One number for every class, or a map per class such as `{"calf": 0.85, "legs": 0.65}`. A map also selects classes: classes that are not in it are ignored. Higher means fewer but surer alerts. Always use a decimal point: `0.85`, not `0,85`. |
| `frames_min` | integer | `3` | no | > 0 | How many matching pictures an event needs before it is recorded and alerted. They do not need to be in a row. Higher filters out short glitches; Calving Catcher uses `10`, Tail Up `24`. |
| `cooldown` | number \| { class: number } (seconds) | `0` | no | ≥ 0 | Quiet time per camera after an event, in seconds, for all classes or per class. During the cooldown that class gives no new alert. Calving Catcher uses `900` (15 minutes); `86400` is one day. Rejected and failed events do not start a cooldown. |
| `timeout` | number (seconds) | `5` | no | ≥ 0 | An event ends when nothing matching has been seen for this long. `0` switches this off. |
| `time_max` | number (seconds) | `60` | no | > 0 | Maximum length of one event, counted from the first matching picture. Also limits the length of the recorded video. |
| `include_trailing_time` | number (seconds) | `1` | no | ≥ 0 | How much video after the last match is added to the recording. |
| `imgsz` | integer (pixels) | `640` | no | > 0 | The size the picture is scaled to for the model. Leave it at `640` unless a preset says otherwise: the models are trained at this size. |
| `task` | "detect" \| "segment" | `"detect"` | no | — | Must match the model. All CowCatcher AI models are `detect` models. |
| `tracking` | boolean | `false` | no | — | Follows the same object from picture to picture (Ultralytics tracking). Not needed for the presets. |

## vlm — the AI check

Location: `detectors[ ].vlm`

An optional second opinion: a vision language model (such as Google Gemini) watches the clip and answers a yes/no question before you are alerted. One object or a list; entries are tried in order. Only entries with a `key` that is not `null` run.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `prompt` | string | — | yes | — | The question, for example “Is one cow mounting another cow in this video?”. Write what to look for and what to ignore. The model answers only `{"detected": true}` or `false`. |
| `key` | string \| null | `null` | no | — | The API key of the provider. `null` switches this check off and keeps the question. `""` (empty) is for a local service without a key, such as Ollama. |
| `model` | string \| string[] | — | no | — | Required as soon as there is a key. A LiteLLM model name such as `gemini/gemini-3.8-flash`, or a list that is tried in order when a model fails. |
| `strategy` | "VIDEO" \| "IMAGE" | `"VIDEO"` | no | — | `VIDEO` sends the event clip, `IMAGE` only the best cropped picture (cheaper and faster, less context). |
| `url` | string \| null | `null` | no | — | Address of the provider, for a self-hosted or non-standard service (for example `http://localhost:11434` for Ollama). |
| `headers` | { name: value } | — | no | — | Extra HTTP headers for the provider. |
| `crop_padding` | number | `0.1` | no | ≥ 0 | Extra margin around the detection when a picture is cropped (0.1 = 10 %). |
| `timeout` | number (seconds) | `30` | no | > 0 | How long to wait for an answer. |
| `attempts` | integer | `3` | no | > 0 | Attempts per model when a provider is temporarily unavailable. |

## exporters.disk — recordings on your computer

Location: `detectors[ ].exporters.disk`

Where and how events are saved. Recordings appear under `detections/&lt;category&gt;/&lt;approved\|rejected\|unvalidated&gt;/&lt;time&gt;/` in the data folder, with `best.jpg`, `clean.jpg`, `video.mp4` and `metadata.json`. One object, a list, or `null` for no recordings.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `directory` | string \| null | `null` | no | — | The category: one folder name, such as `mounts`, `calvings` or `dry cows`. No slashes or colons. Without it, the best class is used. The app shows it as the category chip in Recordings. |
| `strategy` | "BEST" \| "ALL" | `"BEST"` | no | — | `BEST` saves the best picture and the clip; `ALL` also writes every picture of the event (uses much more disk space). |
| `export_rejected` | boolean | `true` | no | — | Also keep events the AI check rejected (in `rejected/`), so you can review them. |
| `confidence` | number \| { class: number } \| null | `null` | no | 0 – 1 | An extra threshold for this destination only, for example to save only the surest events. |
| `crop_padding` | number | `0.1` | no | ≥ 0 | Margin around the cropped picture. |

## exporters.telegram — alerts on your phone

Location: `detectors[ ].exporters.telegram`

One object per recipient, or a list for several chats. Easiest through Connect Telegram in the app, which fills in `token` and `chat` for you. Alerts carry 👍 and 👎 buttons. Photos are limited to 10 MB and videos to 12 MB.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `token` | string | — | yes | — | The bot token from BotFather, such as `123456789:AA…`. Keep it private. |
| `chat` | string | — | yes | — | The chat ID of the person, group or channel, as text. Group and channel IDs start with `-100`. |
| `quiet` | { start, end } \| null | `null` | no | — | Quiet hours, such as `{"start": "22:00", "end": "06:00"}` in the computer’s local time (24-hour, may pass midnight). Alerts in that period arrive without sound — they still arrive. |
| `alert_every` | integer | `1` | no | > 0 | Play the sound on every Nth alert only. `3` = every alert arrives, every third one with sound. |
| `include_video` | boolean | `true` | no | — | Send the short clip of the event. |
| `include_plot` | boolean | `false` | no | — | Send the full picture with the detection box drawn on it. The calving presets switch this on and the video off. |
| `include_crop` | boolean | `false` | no | — | Send a close-up of the detection, with its box. |
| `include_image` | boolean | `false` | no | — | Send the full picture without drawings. |
| `video_width` | integer \| null | `1280` | no | ≥ 2 | Width of the video that is sent. Smaller is faster on a weak mobile connection. |
| `video_crf` | integer | `28` | no | 0 – 51 | Video quality: lower is sharper and larger. `28` is a good balance. |
| `timeout` | number (seconds) | `30` | no | > 0 | How long sending may take. |
| `export_rejected` | boolean | `false` | no | — | Also alert about events the AI check rejected. |
| `confidence` | number \| { class: number } \| null | `null` | no | 0 – 1 | A higher threshold for this recipient only: everything is recorded, but this chat is alerted only above this value. |
| `crop_padding` | number | `0.1` | no | ≥ 0 | Margin around the close-up. |

## exporters.webhook — send events to other software

Location: `detectors[ ].exporters.webhook`

Calls a web address for every event, for example Home Assistant, Node-RED, a farm management system or a siren with a web switch (such as a Shelly). One object or a list. The data always includes `confidence`, `timestamp`, `duration` and `validated`.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `url` | string | — | yes | — | The address to call. |
| `method` | "GET" \| "POST" \| "PUT" \| "PATCH" \| "DELETE" \| "HEAD" | `"POST"` | no | — | The HTTP method. A simple switch often only needs `GET`. |
| `data_type` | "binary" \| "base64" \| "none" \| "file" | `"binary"` | no | — | `binary`: form fields with files. `base64`: JSON with the files encoded. `none`: no content. `file`: the first chosen picture or video as the whole body. |
| `headers` | { name: value } \| null | `null` | no | — | Extra HTTP headers. |
| `token` | string \| null | `null` | no | — | Sent as the `Authorization` header, for example `Bearer abc123` for Home Assistant. |
| `body` | string \| null | `null` | no | — | Your own content instead of the generated content. |
| `data_max` | integer (bytes) \| null | `null` | no | > 0 | Maximum size per attachment. |
| `include_crop` | boolean | `true` | no | — | Attach the close-up with its box. |
| `include_plot` | boolean | `false` | no | — | Attach the full picture with the box. |
| `include_image` | boolean | `false` | no | — | Attach the full picture without drawings. |
| `include_video` | boolean | `false` | no | — | Attach the clip. |
| `video_width · video_crf` | integer | `1280 · 28` | no | — | Size and quality of an attached video, as for Telegram. |
| `timeout` | number (seconds) | `30` | no | > 0 | How long the call may take. |
| `export_rejected · confidence · crop_padding` | — | `false · null · 0.1` | no | — | As for Telegram. |

## onnx — detection engine (top level)

Location: `onnx`

Next to `detectors`, not inside a detector. Only for special cases: the app picks the fastest engine by itself.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `provider` | string \| null | `null` | no | — | Ask for a specific installed ONNX Runtime provider, for example `"WebGpuExecutionProvider"` on Windows ML. |
| `winml` | boolean | `true` | no | — | Use the Windows ML providers in the Windows ML build. |
| `opset` | integer | `20` | no | > 0 | ONNX version used when a model is converted. |

## health — heartbeat (top level)

Location: `health`

Next to `detectors`. The detector calls this address while it runs; when the calls stop, a service such as Healthchecks.io or Uptime Kuma warns you. Also set on the monitoring status page under Heartbeat. A failed call is only a warning in the log.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `url` | string | — | yes | — | The ping address, such as `https://hc-ping.com/…`. |
| `interval` | number (seconds) | `60` | no | > 0 | Time between two calls. Match it to the period in Healthchecks.io. |
| `method` | "GET" \| "POST" \| … | `"GET"` | no | — | The HTTP method. |
| `timeout` | number (seconds) | `5` | no | > 0 | How long one call may take. |
| `headers · body` | object · string | `null` | no | — | Optional headers and content of the call. |

## AI connections (second document under Advanced)

Location: `Advanced → AI connections`

Under Settings → Advanced you can switch from Detection (the config.json above) to AI connections: a list of saved providers that detectors can use for the AI check. Stored in `app.json`. A connection that is in use cannot be removed.

| Key | Type | Default | Required | Limits | What it does |
| :-- | :-- | :-- | :-- | :-- | :-- |
| `label` | string | — | yes | — | A unique name, such as `Gemini`. |
| `model` | string \| string[] | — | yes | — | LiteLLM model name or an ordered list. |
| `key` | string \| null | — | no | — | The API key. |
| `url` | string \| null | — | no | — | Provider address, http(s) only. |
| `headers` | { name: value } | — | no | — | Extra request headers. |
