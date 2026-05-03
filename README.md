# 🎯 Smart Attendance System using Face Recognition

An AI-powered attendance system that uses **Face Recognition + Object Tracking** to automatically mark attendance in real-time and visualize insights through an interactive dashboard.

---

## 🚀 Features

* ✅ Real-time face detection using OpenCV
* ✅ Face recognition using **FaceNet embeddings**
* ✅ Multi-person tracking with **DeepSort**
* ✅ Automatic **IN / OUT attendance logging**
* ✅ SQLite database integration
* ✅ Interactive **Streamlit dashboard** for analytics
* ✅ Handles unknown faces and duplicate detections

---

## 🧠 Tech Stack

* **Language:** Python
* **Computer Vision:** OpenCV
* **Deep Learning:** Keras FaceNet
* **Tracking:** DeepSort
* **Database:** SQLite
* **Visualization:** Streamlit
* **Libraries:** NumPy, Pandas

---

## 📂 Project Structure

```
smart-attendance-system/
│
├── app.py                 # Streamlit dashboard
├── main.py                # Real-time face recognition
├── recognize.py           # Face recognition logic
├── database.py            # Attendance database handling
├── tracker.py             # DeepSort tracking
├── create_embeddings.py   # Generate face embeddings
├── dataset/               # Face images (not uploaded to GitHub)
├── embeddings.pkl         # Saved embeddings (ignored)
├── attendance.db          # Database (ignored)
├── requirements.txt       # Dependencies
└── README.md
```

---

## ⚙️ How It Works

1. Capture face images and store them in the dataset
2. Generate embeddings using FaceNet
3. Detect and recognize faces in real-time
4. Track individuals using DeepSort
5. Mark attendance (IN/OUT) in SQLite database
6. Visualize attendance using Streamlit dashboard

---

## 🛠️ Installation

Clone the repository:

```bash
git clone https://github.com/YOUR_USERNAME/smart-attendance-system.git
cd smart-attendance-system
```

Create virtual environment:

```bash
python -m venv venv
source venv/bin/activate   # Mac/Linux
venv\Scripts\activate      # Windows
```

Install dependencies:

```bash
pip install -r requirements.txt
```

---

## ▶️ Usage

### Step 1: Capture dataset

Run your image capture script to collect face images.

### Step 2: Generate embeddings

```bash
python create_embeddings.py
```

### Step 3: Run attendance system

```bash
python main.py
```

### Step 4: Launch dashboard

```bash
streamlit run app.py
```

---

## 📊 Dashboard Preview

* Person-wise attendance count
* Daily attendance trends
* Interactive data table

---

## ⚠️ Notes

* `dataset/`, `.db`, and `.pkl` files are excluded from GitHub
* For best accuracy, use **50–100 images per person**
* Adjust recognition threshold for better performance

---

## 🔮 Future Improvements

* 🔹 Deploy on cloud (Streamlit Cloud / AWS)
* 🔹 Add user authentication
* 🔹 Improve accuracy with RetinaFace
* 🔹 Add notification system
* 🔹 Mobile integration

---

## 🤝 Contributing

Contributions are welcome! Feel free to fork and improve the project.

---

## 📜 License

This project is for educational purposes.

---

## 👩‍💻 Author

**Zeba Akther**
🔗 GitHub: https://github.com/YOUR_USERNAME

---


