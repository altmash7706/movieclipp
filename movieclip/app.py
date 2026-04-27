from flask import Flask, render_template, request, jsonify, send_file
import os, uuid, subprocess, yt_dlp, logging
from werkzeug.utils import secure_filename

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 500*1024*1024

UPLOAD_FOLDER = '/tmp/uploads'
CLIPS_FOLDER = '/tmp/clips'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)
os.makedirs(CLIPS_FOLDER, exist_ok=True)

ALLOWED_DURATIONS = ['10sec', '20sec', '30sec']

def download_video(url, filename):
    ydl_opts = {
        'format': 'best[height<=720]',
        'outtmpl': f'{UPLOAD_FOLDER}/{filename}.%(ext)s',
    }
    with yt_dlp.YoutubeDL(ydl_opts) as ydl:
        ydl.download([url])
    for f in os.listdir(UPLOAD_FOLDER):
        if f.startswith(filename): return os.path.join(UPLOAD_FOLDER, f)
    return None

def create_clip(video_path, duration, output_path):
    duration_map = {'10sec':'00:00:10','20sec':'00:00:20','30sec':'00:00:30'}
    cmd = ['ffmpeg', '-ss', '00:02:30', '-i', video_path, '-t', duration_map[duration], '-c:v', 'libx264', '-preset', 'fast', '-y', output_path]
    return subprocess.run(cmd, capture_output=True).returncode == 0

@app.route('/')
def index(): return render_template('index.html')

@app.route('/generate_clip', methods=['POST'])
def generate_clip():
    try:
        data = request.json
        url, duration = data.get('url'), data.get('duration')
        if duration not in ALLOWED_DURATIONS: return jsonify({'error':'Invalid'}),400
        
        unique_id = str(uuid.uuid4())
        filename = f"v_{unique_id}"
        video_path = download_video(url, filename)
        if not video_path: return jsonify({'error':'Download failed'}),500
        
        clip_filename = f"c_{unique_id}.mp4"
        clip_path = os.path.join(CLIPS_FOLDER, clip_filename)
        success = create_clip(video_path, duration, clip_path)
        os.remove(video_path)
        
        return jsonify({'success':True, 'clip_url':f'/download/{clip_filename}', 'duration':duration})
    except: return jsonify({'error':'Server error'}),500

@app.route('/download/<filename>')
def download(filename):
    path = os.path.join(CLIPS_FOLDER, filename)
    return send_file(path, as_attachment=True, download_name='clip.mp4') if os.path.exists(path) else '404'

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)