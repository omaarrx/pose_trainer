# tests/test_api.py

import os
import pytest
from app import app

@pytest.fixture
def client():
    app.config['TESTING'] = True
    with app.test_client() as client:
        yield client

def test_analyze_endpoint(client):
    # Get full absolute path to the test video
    video_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'squat_video.mp4.mp4'))
    with open(video_path, 'rb') as f:
        data = {
            'video': (f, 'squat_video.mp4.mp4')
        }
        response = client.post('/analyze', content_type='multipart/form-data', data=data)

    assert response.status_code == 200
    json_data = response.get_json()
    assert "summary" in json_data
    assert "squats" in json_data["summary"]
    assert "pushups" in json_data["summary"]

def test_report_download(client):
    # Step 1: trigger analyze endpoint to generate the report
    video_path = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', 'squat_video.mp4.mp4'))
    with open(video_path, 'rb') as f:
        data = {
            'video': (f, 'squat_video.mp4.mp4')
        }
        response = client.post('/analyze', content_type='multipart/form-data', data=data)

    assert response.status_code == 200
    video_id = response.get_json()["video_id"]

    # Step 2: test report download
    download_response = client.get(f'/report/{video_id}')
    assert download_response.status_code == 200
    assert download_response.headers["Content-Type"] == "application/pdf"
    assert f"attachment; filename={video_id}_report.pdf" in download_response.headers["Content-Disposition"]
