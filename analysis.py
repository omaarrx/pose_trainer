import os
import json
import csv
from report_generator import generate_pdf_report
from shutil import copyfile

def analyze_video(video_path, video_id):
    # Mock result from video analysis
    result = {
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
        "frame_data": [
            {
                "frame_index": 0,
                "exercise": "squat",
                "rep_id": 1,
                "is_form_ok": True,
                "angles": {"knee": 85}
            },
            {
                "frame_index": 1,
                "exercise": "squat",
                "rep_id": 1,
                "is_form_ok": True,
                "angles": {"knee": 88}
            }
        ]
    }

    reports_dir = "reports"
    os.makedirs(reports_dir, exist_ok=True)

    # Save summary.json
    summary_path = os.path.join(reports_dir, f"{video_id}_summary.json")
    with open(summary_path, 'w') as f:
        json.dump(result["summary"], f, indent=2)

    # Save results.csv
    csv_path = os.path.join(reports_dir, f"{video_id}_results.csv")
    with open(csv_path, 'w', newline='') as f:
        writer = csv.DictWriter(f, fieldnames=["frame_index", "exercise", "rep_id", "is_form_ok", "angles"])
        writer.writeheader()
        for frame in result["frame_data"]:
            writer.writerow(frame)

    # === Add sample annotated frame images ===
    sample_dir = "sample_frames"
    for form in ["good", "bad"]:
        for exercise in ["squat", "pushup"]:
            src = os.path.join(sample_dir, f"{exercise}_{form}.png")
            dst = os.path.join(reports_dir, f"{video_id}_{exercise}_{form}.png")
            if os.path.exists(src):
                copyfile(src, dst)

    # Generate PDF report
    generate_pdf_report(video_id, result["summary"])

    return result


#  FSM logic extracted for unit testing
def process_squat_sequence(knee_angles):
    """
    Simulate FSM logic for squats using a list of knee angles.
    Returns: (rep_count, state_sequence)
    """
    state = "up"
    rep_count = 0
    state_sequence = []

    for angle in knee_angles:
        if angle > 160:
            if state == "down":
                rep_count += 1
                state = "up"
        elif angle < 90:
            if state == "up":
                state = "down"
        state_sequence.append(state)

    return rep_count, state_sequence

#  form logic extracted for unit testing
def is_squat_form_good(angles):
    """Simple check: squat is good if knee angle < 100 degrees."""
    return angles.get("knee", 180) < 100

def is_pushup_form_good(angles):
    """
    Push-up is good if:
    - Hip angle > 140 degrees (body straight)
    - Shoulder angle > 140 degrees (arms not collapsed)
    """
    return angles.get("hip", 0) > 140 and angles.get("shoulder", 0) > 140
