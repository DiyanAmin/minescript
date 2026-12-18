import os

os.environ["USERPROFILE"] = r"C:\Users\Admin"
os.environ["MPLCONFIGDIR"] = r"C:\Users\Admin\.matplotlib"
os.environ["TF_CPP_MIN_LOG_LEVEL"] = "3"

import cv2
import mediapipe as mp
import m
import time

from pathlib import Path

#REPLACE WITH YOUR FILE LOCATION. (download: https://huggingface.co/litert-community/MediaPipe-HandLandmarker-Full/resolve/main/hand_landmarker.task)
MODEL_PATH = Path(
    r"C:\Users\Admin\.lunarclient\profiles\26.1.2\hand_landmarker.task"
)

BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
RunningMode = mp.tasks.vision.RunningMode

# Hand skeleton connections
CONNECTIONS = [
    (0, 1), (1, 2), (2, 3), (3, 4),
    (0, 5), (5, 6), (6, 7), (7, 8),
    (5, 9), (9, 10), (10, 11), (11, 12),
    (9, 13), (13, 14), (14, 15), (15, 16),
    (13, 17), (17, 18), (18, 19), (19, 20),
    (0, 17)
]

def hand_control(gesture):
    if gesture == "Open":
        m.player_press_sneak(False)
        m.player_press_forward(True)

    elif gesture == "Partial":
        m.player_press_forward(False)
        m.player_press_sneak(True)

    else:
        m.player_press_forward(False)
        m.player_press_sneak(False)

def detect_gesture(landmarks):
    tip_ids = [4, 8, 12, 16, 20]
    pip_ids = [2, 6, 10, 14, 18]

    extended = 0

    if abs(
        landmarks[tip_ids[0]].x -
        landmarks[pip_ids[0]].x
    ) > 0.04:
        extended += 1

    for i in range(1, 5):
        if landmarks[tip_ids[i]].y < landmarks[pip_ids[i]].y:
            extended += 1

    if extended >= 4:
        return "Open"

    elif extended <= 1:
        return "Closed Fist"

    return "Partial"


def draw_hand(frame, landmarks, label):
    h, w, _ = frame.shape

    points = []

    for lm in landmarks:
        x = int(lm.x * w)
        y = int(lm.y * h)

        points.append((x, y))

    # Draw skeleton
    for start, end in CONNECTIONS:
        cv2.line(
            frame,
            points[start],
            points[end],
            (255, 255, 255),
            2
        )

    # Draw joints
    for point in points:
        cv2.circle(frame, point, 4, (0, 255, 0), -1)

    # Draw fingertip labels
    for tip_id in [4, 8, 12, 16, 20]:
        x, y = points[tip_id]

        cv2.circle(
            frame,
            (x, y),
            10,
            (255, 0, 255),
            -1
        )

        cv2.putText(
            frame,
            str(tip_id),
            (x - 5, y - 15),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.5,
            (255, 255, 0),
            2
        )

    wrist_x, wrist_y = points[0]

    cv2.putText(
        frame,
        f"{label} Hand",
        (wrist_x - 40, wrist_y + 30),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.7,
        (0, 255, 0),
        2
    )

if not MODEL_PATH.is_file():
    print(f"Missing model: {MODEL_PATH}")
    exit(666)

options = HandLandmarkerOptions(
    base_options=BaseOptions(
        model_asset_path=str(MODEL_PATH)
    ),
    running_mode=RunningMode.VIDEO,
    num_hands=2,
    min_hand_detection_confidence=0.7,
    min_hand_presence_confidence=0.7,
    min_tracking_confidence=0.7
)

previous_gesture = None

cap = cv2.VideoCapture(0)
print("Camera opened:", cap.isOpened())

if not cap.isOpened():
    print("Error: Could not access webcam.")
    exit(666)

print("MineOS Gesture Detector ONLINE")
print("Press Q to quit.")

start_time = time.monotonic()

try:
    with HandLandmarker.create_from_options(options) as hands:

        while True:
            success, frame = cap.read()

            if not success:
                break

            frame = cv2.flip(frame, 1)

            frame_rgb = cv2.cvtColor(
                frame,
                cv2.COLOR_BGR2RGB
            )

            image = mp.Image(
                image_format=mp.ImageFormat.SRGB,
                data=frame_rgb
            )

            timestamp_ms = int(
                (time.monotonic() - start_time) * 1000
            )

            results = hands.detect_for_video(
                image,
                timestamp_ms
            )

            gesture = "No hand detected"

            if results.hand_landmarks:

                for idx, landmarks in enumerate(
                    results.hand_landmarks
                ):
                    label = "Unknown"

                    if idx < len(results.handedness):
                        label = results.handedness[idx][0].category_name

                    gesture = detect_gesture(landmarks)

                    draw_hand(
                        frame,
                        landmarks,
                        label
                    )

            if gesture == "Closed Fist":
                status_color = (0, 0, 255)

            elif gesture == "Open":
                status_color = (0, 255, 0)

            elif gesture == "Partial":
                status_color = (0, 165, 255)

            else:
                status_color = (255, 0, 0)

            if gesture != previous_gesture:
                hand_control(gesture)
                previous_gesture = gesture

            cv2.putText(
                frame,
                f"Gesture: {gesture}",
                (10, 30),
                cv2.FONT_HERSHEY_SIMPLEX,
                1,
                status_color,
                2
            )

            cv2.imshow(
                "MineOS Gesture Detector",
                frame
            )

            if cv2.waitKey(1) & 0xFF == ord("q"):
                break

finally:
    cap.release()
    cv2.destroyAllWindows()