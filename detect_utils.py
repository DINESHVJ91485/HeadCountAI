import cv2
import numpy as np
from ultralytics import YOLO
from tracker import CentroidTracker
import os

os.makedirs("output", exist_ok=True)

model = YOLO("yolov8m.pt")
tracker = CentroidTracker()

# ===============================
# IMAGE PROCESSING (Bubble Map)
# ===============================
def process_image(image_path):
    img = cv2.imread(image_path)
    results = model(img)

    centroids = []
    count = 0

    for r in results:
        for box in r.boxes:
            if int(box.cls[0]) == 0:
                count += 1
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cx = (x1 + x2) // 2
                cy = y1 + int((y2 - y1) * 0.25)
                centroids.append((cx, cy))
                cv2.rectangle(img, (x1, y1), (x2, cy), (0, 255, 0), 2)

    # Draw bubbles
    img = draw_bubbles(img, centroids)

    cv2.putText(img, f"Heads: {count}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1,
                (255, 255, 255), 2)

    out = "output/result_image_bubble.jpg"
    cv2.imwrite(out, img)
    return out, count


# ===============================
# VIDEO PROCESSING (Bubble Map)
# ===============================
def process_video(video_path):
    cap = cv2.VideoCapture(video_path)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        centroids = []

        for r in results:
            for box in r.boxes:
                if int(box.cls[0]) == 0:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cx = (x1 + x2) // 2
                    cy = y1 + int((y2 - y1) * 0.25)
                    centroids.append((cx, cy))
                    cv2.rectangle(frame, (x1, y1), (x2, cy), (0, 255, 0), 2)

        objects = tracker.update(centroids)
        current_count = len(objects)

        # Draw bubbles
        frame = draw_bubbles(frame, centroids)

        for obj_id, centroid in objects.items():
            cv2.putText(frame, f"ID {obj_id}", centroid,
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                        (0, 255, 255), 1)

        cv2.putText(frame, f"Current Heads: {current_count}",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255, 255, 255), 2)

        cv2.imshow("HeadCountAI - Bubble Density", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()


# ===============================
# BUBBLE DENSITY FUNCTION
# ===============================
def draw_bubbles(image, centroids):
    overlay = image.copy()

    for i, (cx, cy) in enumerate(centroids):

        # Count nearby heads
        density = 0
        for (ox, oy) in centroids:
            distance = np.sqrt((cx - ox)**2 + (cy - oy)**2)
            if distance < 80:  # radius threshold
                density += 1

        # Bubble size based on density
        radius = 15 + density * 5

        # Color based on density
        if density <= 2:
            color = (0, 255, 0)      # Green
        elif density <= 5:
            color = (0, 255, 255)    # Yellow
        else:
            color = (0, 0, 255)      # Red

        cv2.circle(overlay, (cx, cy), radius, color, -1)

    # Make bubbles transparent
    cv2.addWeighted(overlay, 0.4, image, 0.6, 0, image)

    return image

# ===============================
# LIVE WEBCAM MODE (CCTV STYLE)
# ===============================
def process_webcam():
    cap = cv2.VideoCapture(0)

    if not cap.isOpened():
        print("Cannot access camera")
        return

    print("Webcam started. Press ESC to exit.")

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        results = model(frame)
        centroids = []

        for r in results:
            for box in r.boxes:
                if int(box.cls[0]) == 0:
                    x1, y1, x2, y2 = map(int, box.xyxy[0])
                    cx = (x1 + x2) // 2
                    cy = y1 + int((y2 - y1) * 0.25)
                    centroids.append((cx, cy))
                    cv2.rectangle(frame, (x1, y1), (x2, cy), (0, 255, 0), 2)

        objects = tracker.update(centroids)
        current_count = len(objects)

        # Draw bubble density
        frame = draw_bubbles(frame, centroids)

        for obj_id, centroid in objects.items():
            cv2.putText(frame, f"ID {obj_id}", centroid,
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5,
                        (0, 255, 255), 1)

        cv2.putText(frame, f"Live Heads: {current_count}",
                    (20, 40), cv2.FONT_HERSHEY_SIMPLEX,
                    1, (255, 255, 255), 2)

        cv2.imshow("HeadCountAI - Live CCTV Mode", frame)

        if cv2.waitKey(1) & 0xFF == 27:
            break

    cap.release()
    cv2.destroyAllWindows()