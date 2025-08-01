# Pose Trainer

Pose Trainer is a Flask-based REST API for analyzing human exercise form from video. It uses BlazePose for pose estimation and performs form analysis for **squats** and **push-ups** using rep-counting finite state machines (FSMs), exponential moving average (EMA) smoothing, and rule-based form checks.

The system supports:
- Uploading exercise videos via an API.
- Counting repetitions and detecting good/bad form.
- Generating per-frame CSV data and a summary JSON report.
- Producing a PDF report with key metrics and annotated sample frames.
- Downloadable output reports (CSV, JSON, PDF, images) via the API.

The project is modular, testable, and includes:
- Unit tests for FSM logic, smoothing algorithm, and form evaluation.
- Integration tests for API endpoints, status codes, and file downloads.


##  Setup & Installation

You can run the project either using a **virtual environment** or **Docker**.

###  Virtual Environment (for local development)

```bash
# Clone the repo
git clone https://github.com/omaarrx/pose_trainer.git
cd pose_trainer

# Create and activate virtual environment
python -m venv venv
venv\Scripts\activate        # On Windows

# Install dependencies
pip install -r requirements.txt

# Run the app
python app.py

# (Optional) Run tests
python -m pytest
```

###  Docker (alternative option)

```bash
# Build the Docker image
docker build -t pose_trainer .

# Run the container
docker run -p 5000:5000 pose_trainer
```

---

##  API Usage Examples with `curl`

### 1. Analyze a video (POST `/analyze`)

```bash
curl -X POST http://127.0.0.1:5000/analyze \
  -F "video=@squat_video.mp4"

  
```

 **Expected Response:**

```json
{
  "summary": {
    "squats": {
      "total_reps": 10,
      "good_form_reps": 8,
      "common_issues": ["DEPTH_ISSUE"]
    },
    "pushups": {
      "total_reps": 7,
      "good_form_reps": 6,
      "common_issues": ["BODY_ALIGNMENT"]
    }
  },
  "video_id": "your_generated_video_id"
}
```

---

### 2. Download report (GET `/report/<video_id>`)

```bash
curl -O http://127.0.0.1:5000/report/your_generated_video_id
```

This will download `your_generated_video_id_report.pdf` to your current directory — containing key performance stats and annotated sample frames.

---

##  Model Choices, Form Rules & Limitations

###  Pose Estimation Model

We use **MediaPipe BlazePose** for its real-time performance and full-body keypoint coverage — ideal for fitness pose analysis in both squats and push-ups.

---

###  Form-Check Rules

- **Squat**:
  - Good form: **knee angle < 100°** at the bottom
  - Issue: `DEPTH_ISSUE` if not deep enough

- **Push-up**:
  - Good form:
    - **Hip angle > 140°** (aligned body)
    - **Shoulder angle > 140°** (elbow extension)
  - Issue: `BODY_ALIGNMENT` if either fails

---

###  Known Limitations

- Currently supports **only two exercises**: squats and push-ups
- Uses simple rule-based logic — may not generalize across all body types or camera angles
- Accuracy depends on **BlazePose** which may struggle with low-light or occluded input
- Only supports **single-person** videos at a time

---

##  Testing

The project is modular and includes:

-  **Unit tests** for FSM logic, EMA smoothing, and form evaluation
-  **Integration tests** for API routes, status codes, and file downloads

---
