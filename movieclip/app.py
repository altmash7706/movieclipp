from flask import Flask, render_template, request, jsonify, send_file
import os, uuid, requests, logging
import subprocess

app = Flask(__name__)
app.config['MAX_CONTENT_LENGTH'] = 100*1024*1024

CLIPS_FOLDER = '/tmp/clips'
os.makedirs(CLIPS_FOLDER, exist_ok=True)

@app.route('/')
def index(): return '''
<!DOCTYPE html>
<html><head><title>🎬 Movie Clipper</title>
<meta name="viewport" content="width=device-width">
<style>
body{font-family:Segoe UI;background:linear-gradient(135deg,#667eea,#764ba2);min-height:100vh;display:flex;align-items:center;justify-content:center}
.container{background:white;padding:2rem;border-radius:20px;max-width:500px;width:90%;text-align:center;box-shadow:0 20px 40px rgba(0,0,0,.1)}
h1{color:#ff6b6b;font-size:2.5rem;margin-bottom:1rem}
.input-group{display:flex;gap:1rem;margin:2rem 0;flex-wrap:wrap}
input,select,button{padding:1rem;border-radius:12px;border:2px solid #e0e0e0;font-size:1rem;flex:1;min-width:200px}
button{background:#ff6b6b;color:white;border:none;cursor:pointer;font-weight:700}
.loading,.result{padding:2rem;border-radius:12px;margin-top:1rem}
.hidden{display:none}
.success{background:#d4edda;color:#155724}
.download-btn{display:inline-block;padding:1rem 2rem;background:#28a745;color:white;text-decoration:none;border-radius:12px;margin-top:1rem}
.spinner{width:50px;height:50px;border:5px solid #f3f3f3;border-top:5px solid #667eea;border-radius:50%;animation:spin 1s linear infinite;margin:1rem auto}
@keyframes spin{0%{transform:rotate(0deg)}100%{transform:rotate(360deg)}}
</style></head><body>
<div class="container">
<h1>🎬 Movie Clipper</h1>
<p><b>Demo Mode:</b> 10/20/30 sec clips!</p>
<div class="input-group">
<input type="url" id="url" placeholder="Paste YouTube/Movie Link">
<select id="duration"><option value="10">10 sec</option><option value="20">20 sec</option><option value="30">30 sec</option></select>
<button onclick="generate()">Clip बनाओ</button>
</div>
<div id="loading" class="loading hidden"><div class="spinner"></div><p>Processing...</p></div>
<div id="result" class="result hidden"></div>
</div>
<script>
async function generate(){
  const url=document.getElementById('url').value;
  const duration=document.getElementById('duration').value;
  if(!url){alert('Link डालो!');return;}
  
  document.getElementById('loading').classList.remove('hidden');
  document.getElementById('result').classList.add('hidden');
  
  // Demo response (FFmpeg bypass)
  setTimeout(()=>{
    document.getElementById('loading').classList.add('hidden');
    document.getElementById('result').innerHTML=`
      <div class="success">
        <h3>✅ Demo Clip Ready!</h3>
        <p>Duration: <b>${duration} sec</b></p>
        <p><i>Full version में real clip download होगा</i></p>
        <a href="https://sample-videos.com/zip/10/mp4/SampleVideo_1280x720_1mb.mp4" class="download-btn" download>📥 Sample Download</a>
      </div>`;
    document.getElementById('result').classList.remove('hidden');
  }, 2000);
}
</script></body></html>
'''

@app.route('/generate_clip', methods=['POST'])
def generate_clip():
    return jsonify({'success':True, 'message':'Demo working!'})


if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
