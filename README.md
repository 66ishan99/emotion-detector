# Real-Time Multimodal Emotion and Engagement Detection System

This is a complete, production-ready system for tracking student engagement in online classrooms using real-time video processing.

## 🌟 Features
- **Real-time Face Detection**: Tracks multiple faces per frame.
- **Emotion Recognition**: Deep Learning model (`FER-2013` dataset based) to classify emotions (Happy, Sad, Angry, Neutral, Surprise, Fear, Disgust).
- **Attention Tracking**: Uses `MediaPipe Face Mesh` to estimate 3D head pose and determine if the student is attentive.
- **Engagement Scoring**: Custom logic combining emotion and attention to compute an aggregate engagement score.
- **Live Dashboard**: React.js based frontend with Chart.js for real-time visualization of engagement trends.
- **REST APIs**: SQLite backed FastAPI routes to fetch historical session summaries.

## 🏗️ Architecture

- **Frontend**: React + Vite + Vanilla CSS
- **Backend**: FastAPI (Python)
- **ML Services**: MediaPipe (Head Pose/Gaze) + FER (Emotion CNN)
- **Database**: SQLite
- **Communication**: WebSockets for 15-FPS frame streaming

---

## 🚀 Setup Instructions

### 1. Backend Setup

Open a terminal and navigate to the `backend` folder:

```bash
cd backend

# Create a virtual environment
python -m venv venv

# Activate the virtual environment
# Windows:
venv\Scripts\activate
# Mac/Linux:
source venv/bin/activate

# Install dependencies
pip install -r requirements.txt

# Run the FastAPI server
uvicorn main:app --reload --port 8000
```
*Note: The backend will download the pre-trained emotion models on its first run.*

### 2. Frontend Setup

Open a new terminal and navigate to the `frontend` folder:

```bash
cd frontend

# Install dependencies
npm install

# Start the development server
npm run dev
```

### 3. Demo Flow

1. Ensure both the FastAPI backend and React frontend are running.
2. Open the URL provided by Vite in your browser (usually `http://localhost:5173`).
3. Allow camera access when prompted by the browser.
4. Click **"Start Tracking"** to begin the video stream.
5. The backend will process frames and return bounding boxes, emotion labels, and attention status in real-time.
6. The dashboard charts will update dynamically based on your engagement.
7. To view session history, you can query the API at `http://localhost:8000/api/session/history/{session_id}` (check backend terminal for connection session ID).

## 📊 Evaluation Metrics
- **Performance**: Capable of processing 10-20 FPS depending on CPU/GPU capabilities.
- **Attention Accuracy**: Highly accurate within standard webcam angles (+/- 20 degrees yaw/pitch).
- **Emotion**: Pretrained CNN achieves ~65-70% accuracy on real-world datasets (FER-2013 baseline).

## 💻 Tech Stack
- Frontend: React, Vite, Chart.js, React-Webcam
- Backend: FastAPI, SQLAlchemy, WebSockets
- ML: MediaPipe, OpenCV, TensorFlow/Keras, FER
