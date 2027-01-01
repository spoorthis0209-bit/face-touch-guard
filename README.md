# Face-Touch Guard

A webcam app that says "Take your hand away from your face!" whenever your hand gets close to your face. It helps break the habit of touching your face.

Everything runs on your computer. No video is saved or uploaded.

## How it works

```mermaid
flowchart LR
 A[Webcam frame] --> B[Find the face, draw a box]
 A --> C[Find the hands, take wrist and fingertips]
 B --> D{Is a hand point inside the box?}
 C --> D
 D -->|No| E[Green box]
 D -->|Yes| F[Red box and spoken warning]
```

It uses Google's ready-made MediaPipe models to find faces and hands, so there is no training step. My code connects them: the safety zone around the face, the check for hand points inside it, and a voice warning that does not freeze the video.

## Run it

You need a webcam and Python 3.9 to 3.12.

```bash
git clone https://github.com/spoorthis0209-bit/face-touch-guard.git
cd face-touch-guard
python3 -m venv venv
source venv/bin/activate        # Windows: venv\Scripts\activate
pip install -r requirements.txt
python face_touch_guard.py
```

Move your hand towards your face to see the box turn red. Press **q** to quit.

## Read the code

All of it is in `face_touch_guard.py`. Start with `main()`, which handles one frame at a time.

Two settings near the top change the behaviour:

- `FACE_MARGIN`: size of the zone around the face. Use `0.25` to be warned earlier.
- `COOLDOWN`: seconds between spoken warnings.

## If something goes wrong

- **No webcam opened:** close Zoom, Teams or any other app using the camera. On a Mac, allow camera access for your terminal.
- **No sound:** check the volume. On Linux, run `sudo apt install espeak`.
- **MediaPipe does not install:** check that you are using Python 3.9 to 3.12.

**Author:** Spoorthi Srinivas Murthy
