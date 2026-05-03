🚀 HeadCountAI++
HeadCountAI++ is a real-time AI-powered crowd detection and analysis system that counts human heads from images, videos, and live webcam feeds using computer vision and deep learning.

🔥 Features
Detects people in images, videos, and live webcam feeds
Real-time head counting
Bubble Density Visualization
Large bubbles → high crowd density
Small bubbles → low crowd density
Person Tracking with unique IDs
Modern GUI Interface with dark theme
Scrollable dashboard UI
Live status updates

🧠 How It Works
The system uses a deep learning model (YOLOv8) to detect people in each frame.
From each detected person, the head region is estimated and counted.

Centroid-based tracking is used to assign unique IDs to each person and track them across frames.

Instead of traditional heatmaps, the system uses a bubble density visualization method:

Each detected head is represented as a circle (bubble)
Bubble size increases based on nearby crowd density
This provides an intuitive and visually clear understanding of crowd distribution

🛠️ Tech Stack
Python
OpenCV
Ultralytics YOLOv8
NumPy
Tkinter (GUI)
Pillow (Image processing)
SciPy (tracking calculations)

📁 Project Structure
HeadCountAI/
│
├── venv/ Virtual environment
├── output/ Processed outputs
│ └── result_image_bubble.jpg
│
├── app.py GUI application
├── detect_utils.py Detection and bubble visualization
├── tracker.py Person tracking logic
├── requirements.txt Dependencies
└── README.md Documentation

⚙️ Installation
Clone the repository
git clone https://github.com/your-username/HeadCountAI.git
cd HeadCountAI
Create virtual environment
python -m venv venv
Activate environment (Windows)
venv\Scripts\activate
Install dependencies
pip install -r requirements.txt

▶️ Run the Project
python app.py

🎮 Usage
Image Mode
Click "Upload Image"
Select an image
View detected heads and bubble density

Video Mode
Click "Upload Video"
Press ESC to stop
View real-time detection, tracking IDs, and bubble density

Live Camera Mode
Click "Start Live Camera"
Press ESC to stop
Works like a CCTV crowd monitoring system

🎨 Bubble Density Visualization
Instead of using heatmaps, this project uses bubble-based density mapping.

Each bubble represents a detected head:

Small bubble → low density
Medium bubble → moderate density
Large bubble → high density

This approach is easier to understand and more visually appealing for users.

📊 Applications
Retail crowd analytics
Stadium monitoring
Campus surveillance
Public transport systems
Hospital crowd management
Shopping mall traffic analysis

⚠️ Limitations
Accuracy may drop in highly crowded scenes
Occlusion can affect detection
Works best in good lighting conditions
Uses person detection (not a dedicated head detection model)

🚀 Future Enhancements
Zone-based crowd monitoring
Entry and exit tracking
Overcrowding alerts
Export reports (CSV or PDF)
Mobile-friendly UI
Performance optimization

🏆 Project Highlights
Fully offline AI system
No external APIs required
Real-time processing
Modular and scalable architecture
Modern user interface

👨‍💻 Author
Dinesh Kumar

📜 License
This project is open-source and free to use for learning and development.