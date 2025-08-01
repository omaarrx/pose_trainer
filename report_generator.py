from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas
import matplotlib
matplotlib.use('Agg') 
import matplotlib.pyplot as plt
import pandas as pd
import cv2
import os



def save_annotated_frames(video_path, frame_data, video_id, max_per_exercise=2):
    cap = cv2.VideoCapture(video_path)
    saved_frames = []
    selected = {}

    for entry in frame_data:
        ex = entry["exercise"]
        form_ok = entry["is_form_ok"]
        label = "Good Form" if form_ok else "Bad Form"
        frame_index = entry["frame_index"]

        selected.setdefault(ex, {"good": 0, "bad": 0})
        if form_ok and selected[ex]["good"] >= max_per_exercise:
            continue
        if not form_ok and selected[ex]["bad"] >= max_per_exercise:
            continue

        cap.set(cv2.CAP_PROP_POS_FRAMES, frame_index)
        ret, frame = cap.read()
        if not ret:
            continue

        cv2.putText(frame, f"{ex.capitalize()} - {label}", (30, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                    (0, 255, 0) if form_ok else (0, 0, 255), 2)

        save_path = os.path.join("reports", f"{video_id}_{ex}_{frame_index}.jpg")
        cv2.imwrite(save_path, frame)
        saved_frames.append(save_path)

        if form_ok:
            selected[ex]["good"] += 1
        else:
            selected[ex]["bad"] += 1

    cap.release()
    return saved_frames


def add_bar_chart(video_id, summary_data):
    exercises = []
    good_form = []
    bad_form = []

    for exercise, data in summary_data.items():
        exercises.append(exercise.capitalize())
        good_form.append(data["good_form_reps"])
        bad_form.append(data["total_reps"] - data["good_form_reps"])

    plt.figure(figsize=(6, 4))
    bar_width = 0.35
    x = range(len(exercises))

    plt.bar(x, good_form, width=bar_width, label="Good Form", color="green")
    plt.bar([i + bar_width for i in x], bad_form, width=bar_width, label="Bad Form", color="red")
    plt.xticks([i + bar_width / 2 for i in x], exercises)
    plt.ylabel("Reps")
    plt.title("Good vs Bad Form Reps")
    plt.legend()

    chart_path = os.path.join("reports", f"{video_id}_bar_chart.png")
    plt.tight_layout()
    plt.savefig(chart_path)
    plt.close()

    return chart_path


def generate_pdf_report(video_id, summary_data):
    output_path = os.path.join("reports", f"{video_id}.pdf")
    c = canvas.Canvas(output_path, pagesize=A4)
    width, height = A4

    # Title
    c.setFont("Helvetica-Bold", 16)
    c.drawString(50, height - 50, f"Exercise Summary Report - {video_id}")

    # Summary text
    y = height - 100
    c.setFont("Helvetica", 12)
    for exercise, data in summary_data.items():
        c.drawString(50, y, f"{exercise.capitalize()}:")
        y -= 20
        c.drawString(70, y, f"Total Reps: {data['total_reps']}")
        y -= 20
        c.drawString(70, y, f"Good Form Reps: {data['good_form_reps']}")
        y -= 20
        c.drawString(70, y, f"Common Issues: {', '.join(data['common_issues'])}")
        y -= 40

    # Knee angle plot
    csv_path = os.path.join("reports", f"{video_id}_results.csv")
    df = pd.read_csv(csv_path)
    squat_df = df[df["exercise"] == "squat"].copy()
    squat_df["knee_angle"] = squat_df["angles"].apply(lambda a: eval(a).get("knee", None))

    plt.figure(figsize=(6, 3))
    plt.plot(squat_df["frame_index"], squat_df["knee_angle"], marker='o')
    plt.title("Knee Angle vs Frame (Squats)")
    plt.xlabel("Frame Index")
    plt.ylabel("Knee Angle (degrees)")
    plot_path = os.path.join("reports", f"{video_id}_knee_plot.png")
    plt.tight_layout()
    plt.savefig(plot_path)
    plt.close()
    c.drawImage(plot_path, 50, y - 200, width=500, height=200)
    y -= 220

    # Bar chart
    chart_path = add_bar_chart(video_id, summary_data)
    c.drawImage(chart_path, 50, y - 220, width=500, height=200)
    y -= 240

    # Sample annotated frames
    for file in os.listdir("reports"):
        if file.startswith(video_id) and file.endswith(".jpg"):
            frame_path = os.path.join("reports", file)
            if y < 150:
                c.showPage()
                y = height - 100
            c.drawImage(frame_path, 50, y - 180, width=400, height=150)
            y -= 200

    c.save()
    print(f" PDF saved to {output_path}")
