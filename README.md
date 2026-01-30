# Cricket Pose Estimation & Keypoint Analysis

## 1. Objective
The goal of this assignment is to simulate a cricket biomechanics analysis pipeline, focusing on batting and bowling movements captured from a side-on camera view. Using pose estimation, the project aims to extract meaningful movement metrics and provide interpretable outputs for performance analysis.

---

## 2. Video Selection
- Video used: `input_video.mp4`
- Reason for suitability:
  - Side-on camera angle clearly shows the full-body motion.
  - The player’s movements (bat swing, bowling action) are fully visible in each frame.
- Potential problems and struggles:
  - Lighting changes in some frames caused jitter in keypoints.
  - Occlusion: during certain frames, the bat or arm overlapped the body, leading to occasional misdetections.
  - Camera shake in a few frames required careful preprocessing to stabilize the video.

> **Reflection:** Choosing a clear side-on video was critical because most pose models perform poorly when angles are skewed or joints are occluded. We learned that even small video quality issues can affect downstream metric calculations.

---

## 3. Approach & Workflow
1. **Video Processing:**
   - Loaded video and read frame-by-frame using OpenCV.
   - Converted frames from BGR → RGB for MediaPipe compatibility.
2. **Pose Estimation:**
   - Used **MediaPipe Pose Landmarker Lite (`pose_landmarker_lite.task`)** for real-time pose detection.
   - Generated 33 body keypoints per frame.
   - Overlaid skeleton on frames to create `output_skeleton.mp4`.
3. **Data Extraction:**
   - Saved frame-wise keypoints in `pose_keypoints.csv`.
   - Computed joint angles (elbow, shoulder, hip, knee) and saved in `joint_angles.csv`.
4. **Movement Metrics:**
   - Calculated three core metrics: joint angles over time, range of motion, and motion smoothness.
   - Plotted metrics using matplotlib for visualization and analysis.
5. **Challenges & Solutions:**
   - **Problem:** Latest MediaPipe version changed API; `mp.solutions.pose` was removed.  
     **Solution:** Switched to **MediaPipe Tasks API (`mp.tasks.vision`)** and updated code accordingly.
   - **Problem:** Video frames occasionally missed detections due to fast motion or occlusion.  
     **Solution:** Added frame-by-frame validation and used temporal smoothing to reduce jitter.
   - **Problem:** Model required downloading the `.task` file separately.  
     **Solution:** Added clear instructions and included the file in the repo for reproducibility.

---

## 4. Model Used & Why
- **Model:** MediaPipe Pose Landmarker Lite (`pose_landmarker_lite.task`)
- **Reason for choice:**
  - Pretrained and lightweight → fast inference on video.
  - Provides stable and accurate keypoints for side-on cricket motions.
  - Well-documented and easy to integrate in Python / Colab environments.

---

## 5. Metrics Defined
1. **Joint Angles (Elbow, Shoulder, Hip, Knee):**
   - Computed per frame using keypoint coordinates.
   - **Why important:** Measures posture and technique. Correct elbow or hip angles affect batting/bowling effectiveness.
2. **Range of Motion (ROM):**
   - Difference between max and min angles during an action.
   - **Why important:** Evaluates flexibility, extension, and power generation.
3. **Motion Smoothness / Stability:**
   - Calculated variance of joint angles over time.
   - **Why important:** High variance indicates inconsistent technique or model instability.

> **Reflection:** These metrics are interpretable and can provide actionable insights for improving technique.

---

## 6. Observations & Limitations
- **Key observations:**
  - Model performs well with controlled side-on views.
  - Joints like elbow and wrist are slightly less stable during rapid motion.
  - Occasional misdetections when body parts overlap (occlusion).
- **Limitations:**
  - Lighting changes and motion blur can reduce detection accuracy.
  - Model not fine-tuned for cricket-specific motions; might misinterpret unusual postures.
  - Skeleton overlay video shows minor jitter during fast swings.

---

## 7. Answers to Key Questions

**1. What problems did you observe?**  
- Keypoint jitter in fast arm or bat movement frames.  
- Occlusion causing misdetections.  
- Slight inconsistencies in joint angle calculations when frames were skipped or detection failed.

**2. If given more time & data, how would you improve accuracy?**  
- Fine-tune the pose model using cricket-specific videos with varied angles.  
- Implement temporal smoothing (Kalman filter or moving average) to reduce jitter.  
- Preprocess videos to stabilize frames and improve contrast.

**3. How would you adapt the model to this sport?**  
- Collect annotated cricket videos for training.  
- Focus on elbow, shoulder, hip, knee, and wrist keypoints, as they are critical for swing and bowling technique.  
- Include diverse players, angles, and equipment variations (bat, ball, pads).

**4. What data would you collect?**  
- Side-on and semi-side videos of multiple players performing batting and bowling actions.  
- High frame-rate videos to capture fast motion.  
- Annotated keypoints for ground-truth evaluation.

**5. How would you split data (train/validation/test)?**  
- Train: 70% of videos  
- Validation: 15%  
- Test: 15%  
- Ensure diversity of players, actions, and angles in each split.

**6. How would you evaluate improvement?**  
- Compare predicted keypoints to manually annotated ground truth using Mean Absolute Error (MAE).  
- Measure reduction in joint angle variance (less jitter).  
- Visual inspection of skeleton overlays and metrics over multiple test videos.

---

## 8. Folder Contents / Outputs
- `notebook.ipynb` → Full code for pose estimation and metric computation.  
- `pose_landmarker_lite.task` → Model file.  
- `input_video.mp4` → Sample cricket video.  
- `output_skeleton.mp4` → Skeleton overlay video.  
- `pose_keypoints.csv` → Frame-wise keypoints.  
- `joint_angles.csv` → Joint angles over time.  
- `README.md` → Full explanation of approach, metrics, observations, and improvement plan.

> **Reflection:** Through this assignment, I learned to adapt to API changes, handle real-world video challenges, and derive meaningful metrics from pose estimation for sports biomechanics analysis.
