"""Face-Touch Guard: warns you out loud when your hand gets close to your face.

For every webcam frame:
1. Find the face and draw a box around it, slightly larger than the face.
2. Find the hands and take the wrist and five fingertips.
3. If any of those points is inside the box, show and speak a warning.
"""

import time, threading, traceback
import cv2, mediapipe as mp, pyttsx3

_speaking = False


def _speak(msg):
    """Speak one message (runs in its own thread so the video does not freeze)."""
    global _speaking
    _speaking = True
    try:
        e = pyttsx3.init()
        e.setProperty("rate", 170)
        e.setProperty("volume", 1.0)
        e.say(msg)
        e.runAndWait()
    except Exception:
        traceback.print_exc()
    finally:
        _speaking = False


def alert(msg):
    """Speak a warning unless one is already being spoken."""
    if not _speaking:
        threading.Thread(target=_speak, args=(msg,), daemon=True).start()


mp_hands = mp.solutions.hands
mp_face = mp.solutions.face_detection
mp_draw = mp.solutions.drawing_utils
FACE_MARGIN, COOLDOWN = 0.15, 4.0
KEY_POINTS = [0, 4, 8, 12, 16, 20]


def in_box(px, py, b):
    """True if the point (px, py) is inside box b = (left, top, right, bottom)."""
    return b[0] <= px <= b[2] and b[1] <= py <= b[3]


def open_camera():
    """Open the webcam, trying the Windows driver first and then any other."""
    for backend in (cv2.CAP_DSHOW, cv2.CAP_ANY):
        cap = cv2.VideoCapture(0, backend)
        if cap.isOpened():
            ok, _ = cap.read()
            if ok:
                print("Camera opened OK.", flush=True)
                return cap
        cap.release()
    return None


def main():
    """Find the face and hands in each frame and warn when a hand is near the face."""
    print("Starting Face-Touch Guard...", flush=True)
    cap = open_camera()
    if cap is None:
        print("ERROR: no webcam opened.", flush=True)
        return
    hands = mp_hands.Hands(max_num_hands=2, min_detection_confidence=0.6, min_tracking_confidence=0.5)
    face = mp_face.FaceDetection(min_detection_confidence=0.6)
    last = 0.0
    print("Running. Press q in the window to quit.", flush=True)
    while True:
        ok, frame = cap.read()
        if not ok:
            continue
        frame = cv2.flip(frame, 1)
        h, w, _ = frame.shape
        rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
        fr = face.process(rgb)
        hr = hands.process(rgb)
        box = None
        if fr.detections:
            bb = fr.detections[0].location_data.relative_bounding_box
            mx, my = bb.width * FACE_MARGIN, bb.height * FACE_MARGIN
            box = (
                int((bb.xmin - mx) * w),
                int((bb.ymin - my) * h),
                int((bb.xmin + bb.width + mx) * w),
                int((bb.ymin + bb.height + my) * h),
            )
        near = False
        if hr.multi_hand_landmarks:
            for hl in hr.multi_hand_landmarks:
                mp_draw.draw_landmarks(frame, hl, mp_hands.HAND_CONNECTIONS)
                if box:
                    for i in KEY_POINTS:
                        lm = hl.landmark[i]
                        if in_box(int(lm.x * w), int(lm.y * h), box):
                            near = True
                            break
                if near:
                    break
        if box:
            cv2.rectangle(frame, box[:2], box[2:], (0, 0, 255) if near else (0, 200, 0), 2)
        if near:
            cv2.putText(frame, "HAND NEAR FACE!", (30, 50), cv2.FONT_HERSHEY_SIMPLEX, 1.1, (0, 0, 255), 3)
            if time.time() - last > COOLDOWN:
                alert("Take your hand away from your face!")
                last = time.time()
        cv2.imshow("Face-Touch Guard (press q to quit)", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break
    cap.release()
    cv2.destroyAllWindows()
    print("Stopped.", flush=True)


if __name__ == "__main__":
    try:
        main()
    except Exception:
        traceback.print_exc()
        input("Error above. Press Enter to close...")
