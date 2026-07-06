# Face-Touch Guard

A webcam app that speaks a voice reminder whenever your hand gets near your
face — to help break the face-touching habit.

Uses MediaPipe (face + hand detection) and pyttsx3 (offline voice). No model
training, no internet, no API key needed.

---

## Setup (one time)

Open a terminal in this folder and run:

**Windows**
```
py -3.11 -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

**Mac / Linux**
```
python3.11 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

> Why 3.11? MediaPipe installs most reliably on Python 3.9–3.11. If you only
> have 3.12+ and pip fails, install Python 3.11 first, then use the commands
> above. If your default `python` is already 3.9–3.11, you can skip the
> version number and just use `python -m venv venv`.

---

## Run it

```
python face_touch_guard.py
```

A webcam window opens. The box around your face is **green** normally and
turns **red** with a spoken warning when your hand enters the zone.
Press **q** to quit.

---

## Tuning (edit the top of face_touch_guard.py)

- `FACE_MARGIN` — how early it warns. `0.15` = default, `0.25` = catches your
  hand from farther away.
- `COOLDOWN` — seconds between voice reminders (default 4).
- The spoken sentence — change the text inside `alert("...")`.

---

## Troubleshooting

- **"Could not open the webcam"** — another app (Zoom, Teams, browser) is
  using the camera. Close it and retry. On a multi-camera setup, try
  `cv2.VideoCapture(1)` instead of `0`.
- **No sound** — check system volume; on Linux you may need `espeak`
  installed (`sudo apt install espeak`).
- **pip fails on mediapipe** — you're almost certainly on Python 3.12+.
  Use a 3.11 virtual environment (see Setup).
