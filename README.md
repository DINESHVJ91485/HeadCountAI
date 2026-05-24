# 🚀 HeadCountAI++

HeadCountAI++ is a real-time AI-powered crowd detection and analysis system that counts human heads from images, videos, and live webcam feeds using computer vision and deep learning.

---

# 🔥 Features

- ✅ Detects people in:
  - Images 📷
  - Videos 🎥
  - Live webcam feeds 📡

- ✅ Real-time head counting

- ✅ Bubble Density Visualization
  - Large bubbles → High crowd density
  - Small bubbles → Low crowd density

- ✅ Person Tracking with unique IDs

- ✅ Modern GUI Interface
  - Dark theme
  - Scrollable dashboard UI
  - Interactive buttons
  - Live status updates

---

# 🧠 How It Works

The system uses a deep learning model (**YOLOv8**) to detect people in each frame.

From each detected person:
- The head region is estimated
- Heads are counted in real-time

The project also uses:
- **Centroid-based tracking** for assigning unique IDs
- **Bubble Density Visualization** for crowd distribution analysis

### Bubble Density Logic
- Each detected head is represented as a bubble
- Bubble size increases based on nearby crowd density
- Larger bubble = Higher crowd concentration

This creates a visually intuitive crowd analytics system.

---

# 🛠️ Tech Stack

- Python 🐍
- OpenCV
- Ultralytics YOLOv8
- NumPy
- Tkinter (GUI)
- Pillow (PIL)
- SciPy

---

# 📁 Project Structure

```bash
HeadCountAI/
│
├── venv/                  # Virtual environment
│
├── output/                # Processed outputs
│   └── result_image_bubble.jpg
│
├── app.py                 # GUI application
├── detect_utils.py        # Detection + bubble logic
├── tracker.py             # Person tracking logic
├── requirements.txt       # Dependencies
└── README.md              # Documentation
```

---

# ⚙️ Installation

## 1️⃣ Clone the Repository

```bash
git clone https://github.com/DINESHVJ91485/HeadCountAI.git
cd HeadCountAI
```

---

## 2️⃣ Create Virtual Environment

```bash
python -m venv venv
```

---

## 3️⃣ Activate Environment (Windows)

```bash
venv\Scripts\activate
```

---

## 4️⃣ Install Dependencies

```bash
pip install -r requirements.txt
```

---

# ▶️ Run the Project

```bash
python app.py
```

---

# 🎮 Usage

## 📷 Image Mode

- Click **Upload Image**
- Select an image
- View:
  - Detected heads
  - Bubble density visualization

---

## 🎥 Video Mode

- Click **Upload Video**
- Press `ESC` to stop
- View:
  - Real-time detection
  - Tracking IDs
  - Bubble density

---

## 📡 Live Camera Mode

- Click **Start Live Camera**
- Press `ESC` to stop
- Works like a CCTV crowd monitoring system

---

# 🎨 Bubble Density Visualization

Instead of traditional heatmaps, this project uses:

## 🔵 Bubble Density Mapping

### Bubble Meaning

| Bubble Size | Crowd Density |
|-------------|---------------|
| Small       | Low Density   |
| Medium      | Moderate Density |
| Large       | High Density  |

### Advantages
- ✔ Easy to understand
- ✔ Visually attractive
- ✔ Real-time analytics
- ✔ Better than static heatmaps

---

# 📊 Applications

- 🏬 Retail crowd analytics
- 🏟 Stadium monitoring
- 🏫 Campus surveillance
- 🚇 Public transport systems
- 🏥 Hospital crowd management
- 🛍 Shopping mall traffic analysis

---

# ⚠️ Limitations

- Accuracy may reduce in highly crowded scenes
- Occlusion can affect detection
- Works best in well-lit environments
- Uses person detection instead of dedicated head detection

---

# 🚀 Future Enhancements

- Zone-based crowd monitoring
- Entry/Exit tracking
- Overcrowding alerts
- CSV/PDF report export
- Mobile-friendly UI
- Performance optimization

---

# 🏆 Project Highlights

- ✅ Fully offline AI system
- ✅ No external APIs required
- ✅ Real-time processing
- ✅ Modular architecture
- ✅ Modern GUI interface

---

# 👨‍💻 Author

**Dinesh Kumar**

---

# 📜 License

This project is open-source and free to use for learning and development.

---

# ⭐ Support

If you like this project, consider giving it a ⭐ on GitHub.
