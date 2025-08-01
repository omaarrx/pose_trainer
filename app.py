from flask import Flask, request, jsonify, send_file
import uuid
import os
import json
import csv
from analysis import analyze_video

app = Flask(__name__)

@app.route('/analyze', methods=['POST'])
def analyze_video_route():
    if 'video' not in request.files:
        return jsonify({"error": "No video file provided"}), 400

    video_file = request.files['video']
    video_id = str(uuid.uuid4())
    temp_path = f"temp_{video_id}.mp4"
    video_file.save(temp_path)

    result = analyze_video(temp_path, video_id)
    result["video_id"] = video_id

    return jsonify(result)


@app.route('/report/<video_id>', methods=['GET'])
def download_report(video_id):
    pdf_path = os.path.join("reports", f"{video_id}.pdf")
    if os.path.exists(pdf_path):
        return send_file(pdf_path, as_attachment=True, download_name=f"{video_id}_report.pdf")
    else:
        return jsonify({"error": "Report not found"}), 404


if __name__ == '__main__':
    app.run(debug=True)
