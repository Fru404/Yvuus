from flask import Flask, send_from_directory
import os
import threading

# Folder to scan for videos
VIDEO_FOLDER = "/sdcard/Movies"  # Adjust path for Android device

app = Flask(__name__)

@app.route('/videos/<filename>')
def serve_video(filename):
    """Serve a video file to clients"""
    return send_from_directory(VIDEO_FOLDER, filename)

@app.route('/list')
def list_videos():
    """List all video files"""
    files = os.listdir(VIDEO_FOLDER)
    videos = [f for f in files if f.endswith(('.mp4', '.mkv', '.avi'))]
    return {"videos": videos}

def start_host_server():
    """Start Flask server on local network (0.0.0.0)"""
    threading.Thread(target=lambda: app.run(host='0.0.0.0', port=8080)).start()
    print("Host server started at http://<device-ip>:8080")
