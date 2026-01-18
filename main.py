import pyautogui
import math
import cv2
import numpy as np
import time
import mediapipe as mp

# -------------------- MEDIAPIPE SETUP --------------------
mp_pose = mp.solutions.pose
mp_drawing = mp.solutions.drawing_utils
PoseLandmark = mp_pose.PoseLandmark

# -------------------- POSE DETECTION --------------------
def detectPose(image, pose, blankImage=False):

    output_image = image.copy()

    if blankImage:
        output_image = np.zeros_like(image)

    imageRGB = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    results = pose.process(imageRGB)

    height, width, _ = image.shape
    landmarks = []

    if results.pose_landmarks:
        mp_drawing.draw_landmarks(
            output_image,
            results.pose_landmarks,
            mp_pose.POSE_CONNECTIONS
        )

        for lm in results.pose_landmarks.landmark:
            landmarks.append((
                int(lm.x * width),
                int(lm.y * height),
                lm.z * width
            ))

    return output_image, landmarks, results

# -------------------- ANGLE UTILITY --------------------
def calculateAngle(lm1, lm2, lm3):
    x1, y1, _ = lm1
    x2, y2, _ = lm2
    x3, y3, _ = lm3

    angle = math.degrees(
        math.atan2(y3 - y2, x3 - x2) -
        math.atan2(y1 - y2, x1 - x2)
    )

    if angle < 0:
        angle += 360

    return angle

# -------------------- HAND JOIN CHECK --------------------
def checkHandsJoined(img, results, draw=False):
    if not results.pose_landmarks:
        return img, "Hands Not Joined"

    h, w, _ = img.shape
    out = img.copy()

    lw = results.pose_landmarks.landmark[PoseLandmark.LEFT_WRIST]
    rw = results.pose_landmarks.landmark[PoseLandmark.RIGHT_WRIST]

    lx, ly = int(lw.x * w), int(lw.y * h)
    rx, ry = int(rw.x * w), int(rw.y * h)

    distance = int(math.hypot(lx - rx, ly - ry))

    if distance < 130:
        status, color = "Hands Joined", (0, 255, 0)
    else:
        status, color = "Hands Not Joined", (0, 0, 255)

    if draw:
        cv2.putText(out, status, (10, 30),
                    cv2.FONT_HERSHEY_PLAIN, 2, color, 2)

    return out, status

# -------------------- LEFT / RIGHT CHECK --------------------
def checkLeftRight(img, results, draw=False):
    h, w, _ = img.shape
    out = img.copy()

    rs = results.pose_landmarks.landmark[PoseLandmark.RIGHT_SHOULDER]
    ls = results.pose_landmarks.landmark[PoseLandmark.LEFT_SHOULDER]

    rx = int(rs.x * w)
    lx = int(ls.x * w)

    if rx < w//2 and lx < w//2:
        pos = "Left"
    elif rx > w//2 and lx > w//2:
        pos = "Right"
    else:
        pos = "Center"

    if draw:
        cv2.line(out, (w//2, 0), (w//2, h), (255, 255, 255), 2)
        cv2.putText(out, pos, (10, h - 10),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)

    return out, pos

# -------------------- JUMP / CROUCH --------------------
def checkJumpCrouch(img, results, MID_Y, draw=False):
    h, w, _ = img.shape
    out = img.copy()

    rs = results.pose_landmarks.landmark[PoseLandmark.RIGHT_SHOULDER]
    ls = results.pose_landmarks.landmark[PoseLandmark.LEFT_SHOULDER]

    mid_y = int(((rs.y + ls.y) / 2) * h)

    if mid_y < MID_Y - int(0.05 * h):
        posture = "Jumping"
    elif mid_y > MID_Y + int(0.1 * h):
        posture = "Crouching"
    else:
        posture = "Standing"

    if draw:
        cv2.line(out, (0, MID_Y), (w, MID_Y), (255, 255, 255), 2)
        cv2.putText(out, posture, (10, h - 40),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 255, 255), 2)

    return out, posture

# -------------------- MAIN --------------------
if __name__ == "__main__":

    pose = mp_pose.Pose(
        static_image_mode=False,
        min_detection_confidence=0.5,
        min_tracking_confidence=0.5,
        model_complexity=1
    )

    cap = cv2.VideoCapture(0)
    cap.set(cv2.CAP_PROP_FRAME_WIDTH, 640)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 480)

    pTime = 0
    game_started = False
    x_pos_index = 1
    y_pos_index = 1
    MID_Y = None
    counter = 0
    num_of_frames = 10
    CENTER = 0.5
    DEAD_ZONE = 0.08
    MOVE_COOLDOWN = 0.4
    last_move_time = 0
    last_zone = "CENTER"

    while True:
        success, img = cap.read()
        if not success:
            break

        img = cv2.flip(img, 1)
        h, w, _ = img.shape

        img, landmarks, results = detectPose(img, pose)

        if landmarks:
            if not game_started:
                cv2.putText(img, "JOIN BOTH HANDS TO START",
                            (10, h - 10),
                            cv2.FONT_HERSHEY_PLAIN, 2,
                            (0, 255, 0), 2)

            _, hand_status = checkHandsJoined(img, results)

            if hand_status == "Hands Joined":
                counter += 1
                if counter == num_of_frames:
                    if not game_started:
                        game_started = True
                        rs = results.pose_landmarks.landmark[PoseLandmark.RIGHT_SHOULDER]
                        ls = results.pose_landmarks.landmark[PoseLandmark.LEFT_SHOULDER]
                        MID_Y = int(((rs.y + ls.y) / 2) * h)
                        pyautogui.press("space")
                    else:
                        pyautogui.press("space")
                    counter = 0
            else:
                counter = 0

            if game_started:
                # Use hips for more stable left/right detection
                lh = results.pose_landmarks.landmark[PoseLandmark.LEFT_HIP]
                rh = results.pose_landmarks.landmark[PoseLandmark.RIGHT_HIP]
                hip_center_x = (lh.x + rh.x) / 2

                # Determine current zone
                if hip_center_x < CENTER - DEAD_ZONE:
                    current_zone = "LEFT"
                elif hip_center_x > CENTER + DEAD_ZONE:
                    current_zone = "RIGHT"
                else:
                    current_zone = "CENTER"

                # Edge-triggered movement: only press on zone change from CENTER
                if current_zone != last_zone and last_zone == "CENTER":
                    if current_zone == "LEFT":
                        pyautogui.press("left")
                    elif current_zone == "RIGHT":
                        pyautogui.press("right")

                last_zone = current_zone

                if MID_Y:
                    img, posture = checkJumpCrouch(img, results, MID_Y, True)
                    if posture == "Jumping":
                        pyautogui.press("up")
                    elif posture == "Crouching":
                        pyautogui.press("down")

        cTime = time.time()
        fps = int(1 / (cTime - pTime)) if cTime != pTime else 0
        pTime = cTime

        cv2.putText(img, f"FPS: {fps}", (10, 40),
                    cv2.FONT_HERSHEY_PLAIN, 2, (255, 0, 0), 2)

        cv2.imshow("MotionRunIRL", img)
        if cv2.waitKey(1) & 0xFF in [27, ord("q")]:
            break

    cap.release()
    cv2.destroyAllWindows()
