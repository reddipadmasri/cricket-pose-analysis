import cv2
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import mediapipe as mp

# Initialize MediaPipe Pose
mp_pose = mp.pose
mp_drawing = mp.drawing_utils

pose = mp_pose.Pose(static_image_mode=False,
                    min_detection_confidence=0.5,
                    min_tracking_confidence=0.5)

# Load video
video_path = "cricket_sideview.mp4"  # Your video name
cap = cv2.VideoCapture(video_path)

# Output video
fourcc = cv2.VideoWriter_fourcc(*'mp4v')
out = cv2.VideoWriter('skeleton_overlay.mp4', fourcc,
                      cap.get(cv2.CAP_PROP_FPS),
                      (int(cap.get(cv2.CAP_PROP_FRAME_WIDTH)),
                       int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))))

keypoints_all = []
elbow_angles = []
knee_angles = []

def calculate_angle(a, b, c):
    a = np.array(a)
    b = np.array(b)
    c = np.array(c)
    ba = a - b
    bc = c - b
    cosine_angle = np.dot(ba, bc) / (np.linalg.norm(ba) * np.linalg.norm(bc) + 1e-6)
    angle = np.arccos(np.clip(cosine_angle, -1.0, 1.0))
    return np.degrees(angle)

frame_num = 0
while cap.isOpened():
    ret, frame = cap.read()
    if not ret:
        break

    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = pose.process(frame_rgb)
    frame_keypoints = {}

    if results.pose_landmarks:
        landmarks = results.pose_landmarks
        mp_drawing.draw_landmarks(frame, landmarks, mp_pose.POSE_CONNECTIONS)

        for idx, lm in enumerate(landmarks.landmark):
            frame_keypoints[f"{idx}_x"] = lm.x
            frame_keypoints[f"{idx}_y"] = lm.y
            frame_keypoints[f"{idx}_z"] = lm.z

        # Right Elbow
        r_sh = [landmarks.landmark[mp_pose.PoseLandmark.RIGHT_SHOULDER].x,
                landmarks.landmark[mp_pose.PoseLandmark.RIGHT_SHOULDER].y]
        r_el = [landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ELBOW].x,
                landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ELBOW].y]
        r_wr = [landmarks.landmark[mp_pose.PoseLandmark.RIGHT_WRIST].x,
                landmarks.landmark[mp_pose.PoseLandmark.RIGHT_WRIST].y]
        elbow_angle = calculate_angle(r_sh, r_el, r_wr)
        elbow_angles.append(elbow_angle)

        # Right Knee
        r_hip = [landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP].x,
                 landmarks.landmark[mp_pose.PoseLandmark.RIGHT_HIP].y]
        r_kn = [landmarks.landmark[mp_pose.PoseLandmark.RIGHT_KNEE].x,
                 landmarks.landmark[mp_pose.PoseLandmark.RIGHT_KNEE].y]
        r_an = [landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ANKLE].x,
                 landmarks.landmark[mp_pose.PoseLandmark.RIGHT_ANKLE].y]
        knee_angle = calculate_angle(r_hip, r_kn, r_an)
        knee_angles.append(knee_angle)

    frame_keypoints['frame'] = frame_num
    keypoints_all.append(frame_keypoints)

    out.write(frame)
    frame_num += 1

cap.release()
out.release()
pose.close()

# Save keypoints CSV
df = pd.DataFrame(keypoints_all)
df.to_csv("keypoints.csv", index=False)

# Metrics
elbow_rom = max(elbow_angles) - min(elbow_angles)
knee_rom = max(knee_angles) - min(knee_angles)
elbow_stability = np.var(elbow_angles)
knee_stability = np.var(knee_angles)

# Plot
plt.figure(figsize=(10,5))
plt.plot(elbow_angles, label="Right Elbow Angle")
plt.plot(knee_angles, label="Right Knee Angle")
plt.xlabel("Frame")
plt.ylabel("Angle (degrees)")
plt.title("Joint Angles Over Time")
plt.legend()
plt.savefig("angles_plot.png")
plt.show()

print(f"Elbow ROM: {elbow_rom:.2f}, Knee ROM: {knee_rom:.2f}")
print(f"Elbow stability: {elbow_stability:.2f}, Knee stability: {knee_stability:.2f}")
