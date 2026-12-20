<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<title>🍪 Cookies Eater — Netflix NFToken Platform</title>
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Orbitron:wght@500;700;900&family=Share+Tech+Mono&family=Rajdhani:wght@500;600;700&display=swap" rel="stylesheet">
<style>
  :root {
    --nf-red: #e50914;
    --nf-red-dark: #8b0000;
    --cyber-green: #00ff9c;
    --cyber-cyan: #00e5ff;
    --bg-deep: #030407;
    --bg-panel: rgba(12, 14, 22, 0.82);
    --border-glow: rgba(229, 9, 20, 0.55);
    --text-main: #f3f5f7;
    --text-dim: #8b98a5;
  }
  * { box-sizing: border-box; }
  html, body {
    margin: 0;
    padding: 0;
    min-height: 100vh;
    background: var(--bg-deep);
    color: var(--text-main);
    font-family: 'Rajdhani', system-ui, sans-serif;
    overflow-x: hidden;
  }
  #space-canvas {
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
  }
  .nebula {
    position: fixed;
    inset: 0;
    z-index: 0;
    pointer-events: none;
    background:
      radial-gradient(900px 500px at 15% 10%, rgba(229, 9, 20, 0.20), transparent 60%),
      radial-gradient(800px 500px at 85% 20%, rgba(120, 0, 255, 0.14), transparent 65%),
      radial-gradient(700px 500px at 50% 100%, rgba(0, 229, 255, 0.10), transparent 65%);
  }
  .scanlines {
    position: fixed;
    inset: 0;
    z-index: 1;
    pointer-events: none;
    background: repeating-linear-gradient(
      to bottom,
      rgba(255,255,255,0.025) 0px,
      rgba(255,255,255,0.025) 1px,
      transparent 2px,
      transparent 4px
    );
    mix-blend-mode: overlay;
  }
  .app {
    position: relative;
    z-index: 2;
    max-width: 1180px;
    margin: 0 auto;
    padding: 28px 20px 60px;
  }
  header {
    display: flex;
    justify-content: space-between;
    align-items: center;
    gap: 16px;
    flex-wrap: wrap;
    margin-bottom: 26px;
  }
  .brand {
    display: flex;
    align-items: center;
    gap: 12px;
  }
  .brand-icon {
    font-size: 34px;
    filter: drop-shadow(0 0 12px rgba(229,9,20,.8));
    animation: float 3.5s ease-in-out infinite;
  }
  @keyframes float {
    0%, 100% { transform: translateY(0); }
    50% { transform: translateY(-5px); }
  }
  .brand-title {
    font-family: 'Orbitron', sans-serif;
    font-weight: 900;
    font-size: clamp(1.35rem, 3vw, 2rem);
    letter-spacing: 2px;
    line-height: 1;
    background: linear-gradient(90deg, #ff2a2a, #e50914 45%, #ff7b7b);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    text-shadow: 0 0 24px rgba(229,9,20,.35);
  }
  .brand-sub {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.74rem;
    color: var(--cyber-green);
    letter-spacing: 1.5px;
    margin-top: 2px;
  }
  .status-pill {
    display: inline-flex;
    align-items: center;
    gap: 8px;
    padding: 7px 13px;
    border: 1px solid rgba(0,255,156,0.35);
    border-radius: 999px;
    background: rgba(0,255,156,0.07);
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    color: var(--cyber-green);
  }
  .status-dot {
    width: 8px; height: 8px; border-radius: 50%;
    background: var(--cyber-green);
    box-shadow: 0 0 10px var(--cyber-green);
    animation: pulse 1.8s infinite;
  }
  @keyframes pulse {
    0%, 100% { opacity: 1; transform: scale(1); }
    50% { opacity: .45; transform: scale(.8); }
  }
  .card {
    background: var(--bg-panel);
    border: 1px solid rgba(255,255,255,0.09);
    border-radius: 14px;
    padding: 20px;
    backdrop-filter: blur(10px);
    box-shadow: 0 12px 40px rgba(0,0,0,.55), inset 0 0 0 1px rgba(229,9,20,0.08);
    margin-bottom: 20px;
  }
  .section-title {
    font-family: 'Orbitron', sans-serif;
    font-size: 0.95rem;
    letter-spacing: 2px;
    color: #ff6b6b;
    margin: 0 0 14px;
    text-transform: uppercase;
  }
  .backend-row {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    align-items: center;
  }
  input[type="text"], input[type="number"] {
    background: rgba(0,0,0,0.55);
    border: 1px solid rgba(255,255,255,0.15);
    color: var(--text-main);
    padding: 11px 14px;
    border-radius: 8px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.9rem;
    outline: none;
    transition: border-color .2s, box-shadow .2s;
  }
  input[type="text"]:focus, input[type="number"]:focus {
    border-color: var(--nf-red);
    box-shadow: 0 0 0 3px rgba(229,9,20,0.22);
  }
  #backend-url { flex: 1; min-width: 260px; }
  button {
    cursor: pointer;
    border: none;
    border-radius: 8px;
    padding: 11px 20px;
    font-family: 'Orbitron', sans-serif;
    font-size: 0.82rem;
    font-weight: 700;
    letter-spacing: 1px;
    color: #fff;
    background: linear-gradient(135deg, #e50914, #b20710);
    box-shadow: 0 0 18px rgba(229,9,20,.35);
    transition: transform .15s, box-shadow .2s, filter .2s;
  }
  button:hover { transform: translateY(-1px); box-shadow: 0 0 26px rgba(229,9,20,.65); }
  button:active { transform: translateY(0); }
  button:disabled { opacity: .5; cursor: not-allowed; transform: none; }
  button.ghost {
    background: transparent;
    border: 1px solid rgba(255,255,255,0.25);
    color: var(--text-main);
    box-shadow: none;
  }
  button.ghost:hover { border-color: var(--cyber-cyan); color: var(--cyber-cyan); box-shadow: 0 0 14px rgba(0,229,255,.25); }
  button.green {
    background: linear-gradient(135deg, #00b377, #008f5a);
    box-shadow: 0 0 18px rgba(0,255,156,.28);
  }
  .dropzone {
    border: 2px dashed rgba(229,9,20,0.45);
    border-radius: 12px;
    padding: 34px 20px;
    text-align: center;
    background: rgba(229,9,20,0.04);
    transition: background .2s, border-color .2s;
    cursor: pointer;
  }
  .dropzone.dragover {
    background: rgba(229,9,20,0.14);
    border-color: #ff4d4d;
    box-shadow: inset 0 0 40px rgba(229,9,20,.15);
  }
  .dropzone .icon { font-size: 42px; margin-bottom: 8px; }
  .dropzone .main-txt { font-weight: 700; font-size: 1.05rem; }
  .dropzone .sub-txt {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.78rem;
    color: var(--text-dim);
    margin-top: 6px;
  }
  .upload-actions {
    display: flex;
    gap: 10px;
    flex-wrap: wrap;
    justify-content: center;
    margin-top: 14px;
  }
  .file-chip-list {
    display: flex;
    flex-wrap: wrap;
    gap: 8px;
    margin-top: 12px;
  }
  .chip {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    padding: 5px 10px;
    border-radius: 999px;
    background: rgba(0,229,255,0.09);
    border: 1px solid rgba(0,229,255,0.28);
    color: var(--cyber-cyan);
  }
  .options-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(210px, 1fr));
    gap: 16px;
    margin-top: 4px;
  }
  .opt-box {
    background: rgba(0,0,0,0.35);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 12px 14px;
  }
  .opt-box label {
    display: block;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.74rem;
    color: var(--text-dim);
    margin-bottom: 7px;
    letter-spacing: 0.5px;
  }
  .opt-box input[type="number"] { width: 100%; }
  .checkbox-row {
    display: flex;
    align-items: center;
    gap: 10px;
    font-size: 0.92rem;
    padding: 4px 0;
  }
  input[type="checkbox"] { accent-color: var(--nf-red); width: 17px; height: 17px; }
  .actions-row {
    display: flex;
    gap: 12px;
    flex-wrap: wrap;
    margin-top: 18px;
    align-items: center;
  }
  .stats-grid {
    display: grid;
    grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
    gap: 12px;
    margin-bottom: 18px;
  }
  .stat-card {
    background: rgba(0,0,0,0.42);
    border: 1px solid rgba(255,255,255,0.08);
    border-radius: 10px;
    padding: 12px 14px;
    text-align: center;
  }
  .stat-num {
    font-family: 'Orbitron', sans-serif;
    font-size: 1.6rem;
    font-weight: 900;
  }
  .stat-label {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.72rem;
    color: var(--text-dim);
    margin-top: 2px;
    letter-spacing: 1px;
  }
  .stat-valid .stat-num { color: var(--cyber-green); }
  .stat-invalid .stat-num { color: #ff4d4d; }
  .stat-skipped .stat-num { color: var(--cyber-cyan); }
  .two-col {
    display: grid;
    grid-template-columns: 1.05fr 1fr;
    gap: 18px;
  }
  @media (max-width: 900px) { .two-col { grid-template-columns: 1fr; } }
  .terminal {
    background: #05070a;
    border: 1px solid rgba(0,255,156,0.25);
    border-radius: 10px;
    padding: 14px;
    height: 360px;
    overflow-y: auto;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    line-height: 1.55;
    box-shadow: inset 0 0 30px rgba(0,255,156,0.04);
  }
  .terminal::-webkit-scrollbar, .results-list::-webkit-scrollbar { width: 7px; }
  .terminal::-webkit-scrollbar-thumb, .results-list::-webkit-scrollbar-thumb {
    background: rgba(229,9,20,0.45); border-radius: 6px;
  }
  .log-line { white-space: pre-wrap; word-break: break-word; }
  .log-line .ts { color: #566573; margin-right: 8px; }
  .log-ok { color: var(--cyber-green); }
  .log-invalid { color: #ff4d4d; }
  .log-info { color: #ffd166; }
  .log-cached { color: var(--cyber-cyan); }
  .log-skip { color: #9aa5b1; }
  .log-error { color: #ff2a2a; font-weight: bold; }
  .results-list {
    height: 360px;
    overflow-y: auto;
    display: flex;
    flex-direction: column;
    gap: 10px;
    padding-right: 4px;
  }
  .result-item {
    background: rgba(0,0,0,0.45);
    border: 1px solid rgba(229,9,20,0.28);
    border-left: 3px solid var(--nf-red);
    border-radius: 8px;
    padding: 11px 12px;
  }
  .result-top {
    display: flex;
    justify-content: space-between;
    gap: 8px;
    align-items: center;
    flex-wrap: wrap;
  }
  .result-path {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.78rem;
    color: var(--cyber-cyan);
    word-break: break-all;
  }
  .result-meta {
    font-size: 0.78rem;
    color: var(--text-dim);
    margin: 4px 0 7px;
  }
  .result-url {
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.75rem;
    color: #ffb3b3;
    word-break: break-all;
    background: rgba(229,9,20,0.10);
    padding: 6px 8px;
    border-radius: 6px;
    margin-bottom: 8px;
  }
  .mini-btn {
    padding: 5px 10px;
    font-size: 0.68rem;
    border-radius: 6px;
  }
  .empty-state {
    color: var(--text-dim);
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.82rem;
    text-align: center;
    padding: 40px 10px;
  }
  .cold-banner {
    display: none;
    background: rgba(255, 209, 102, 0.12);
    border: 1px solid rgba(255, 209, 102, 0.45);
    color: #ffd166;
    padding: 11px 14px;
    border-radius: 10px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.8rem;
    margin-bottom: 16px;
  }
  .cold-banner.show { display: block; }
  footer {
    text-align: center;
    margin-top: 36px;
    font-family: 'Share Tech Mono', monospace;
    font-size: 0.72rem;
    color: #5d6d7e;
  }
</style>
</head>
<body>
<canvas id="space-canvas"></canvas>
<div class="nebula"></div>
<div class="scanlines"></div>

<div class="app">
  <header>
    <div class="brand">
      <div class="brand-icon">🍪</div>
      <div>
        <div class="brand-title">COOKIES EATER</div>
        <div class="brand-sub">NETFLIX NFToken Scanner // Render Edge</div>
      </div>
    </div>
    <div class="status-pill" id="health-pill">
      <span class="status-dot"></span>
      <span id="health-text">Checking backend...</span>
    </div>
  </header>

  <div class="cold-banner" id="cold-banner">
    ⏳ Render free tier spins down after 15 min inactivity. First request may take 30–50 seconds to wake the backend. Please wait...
  </div>

  <div class="card">
    <div class="section-title">01 // Backend Connection</div>
    <div class="backend-row">
      <input type="text" id="backend-url" placeholder="https://your-backend.onrender.com" />
      <button class="ghost" id="save-backend-btn">Save URL</button>
      <button class="ghost" id="test-backend-btn">Test Connection</button>
    </div>
  </div>

  <div class="card">
    <div class="section-title">02 // Upload Cookie Archive / Files</div>
    <div class="dropzone" id="dropzone">
      <div class="icon">📦</div>
      <div class="main-txt">Drag &amp; drop .rar / .zip / .7z / .tar / .txt here</div>
      <div class="sub-txt">or choose files / folder below — priority: Premium Extra Member → Premium → Standard → Basic → other</div>
      <div class="upload-actions">
        <button class="ghost" id="pick-archive-btn" type="button">Choose Archive / TXT</button>
        <button class="ghost" id="pick-folder-btn" type="button">Choose Folder</button>
        <button class="ghost" id="clear-files-btn" type="button">Clear</button>
      </div>
      <input type="file" id="archive-input" accept=".zip,.rar,.7z,.tar,.gz,.tgz,.txt" multiple hidden />
      <input type="file" id="folder-input" webkitdirectory directory multiple hidden />
      <div class="file-chip-list" id="file-chips"></div>
    </div>

    <div class="options-grid" style="margin-top:18px;">
      <div class="opt-box">
        <label>CONCURRENT WORKERS (1–20)</label>
        <input type="number" id="workers-input" min="1" max="20" value="10" />
      </div>
      <div class="opt-box">
        <label>SCAN OPTIONS</label>
        <div class="checkbox-row">
          <input type="checkbox" id="use-cache" checked />
          <span>Use cache (skip already processed files)</span>
        </div>
        <div class="checkbox-row">
          <input type="checkbox" id="reset-state" />
          <span>Reset cache before scan</span>
        </div>
      </div>
    </div>

    <div class="actions-row">
      <button id="start-btn" class="green">🚀 START SCAN</button>
      <button id="download-btn" disabled>⬇ Download Results TXT</button>
    </div>
  </div>

  <div class="stats-grid">
    <div class="stat-card stat-valid">
      <div class="stat-num" id="stat-valid">0</div>
      <div class="stat-label">VALID TOKENS</div>
    </div>
    <div class="stat-card stat-invalid">
      <div class="stat-num" id="stat-invalid">0</div>
      <div class="stat-label">INVALID / FAILED</div>
    </div>
    <div class="stat-card stat-skipped">
      <div class="stat-num" id="stat-skipped">0</div>
      <div class="stat-label">SKIPPED / CACHED</div>
    </div>
    <div class="stat-card">
      <div class="stat-num" id="stat-status" style="font-size:1.1rem;">IDLE</div>
      <div class="stat-label">STATUS</div>
    </div>
  </div>

  <div class="two-col">
    <div class="card" style="margin-bottom:0;">
      <div class="section-title">03 // Live Terminal</div>
      <div class="terminal" id="terminal">
        <div class="empty-state">Waiting for scan to start...</div>
      </div>
    </div>
    <div class="card" style="margin-bottom:0;">
      <div class="section-title">04 // Valid Netflix URLs</div>
      <div class="results-list" id="results-list">
        <div class="empty-state">Valid URLs will appear here live...</div>
      </div>
    </div>
  </div>

  <footer>
    COOKIES EATER · Built for Render Free Tier + Persistent Upstash Cache · Netflix NFToken Engine
  </footer>
</div>

<script>
// ---------- Starfield background ----------
(function starfield() {
  const canvas = document.getElementById('space-canvas');
  const ctx = canvas.getContext('2d');
  let stars = [];
  let w, h;

  function resize() {
    w = canvas.width = window.innerWidth;
    h = canvas.height = window.innerHeight;
    stars = Array.from({ length: 160 }, () => ({
      x: Math.random() * w,
      y: Math.random() * h,
      r: Math.random() * 1.5 + 0.3,
      speed: Math.random() * 0.25 + 0.05,
      alpha: Math.random() * 0.7 + 0.2,
      red: Math.random() > 0.85
    }));
  }

  function draw() {
    ctx.clearRect(0, 0, w, h);
    for (const s of stars) {
      ctx.beginPath();
      ctx.arc(s.x, s.y, s.r, 0, Math.PI * 2);
      ctx.fillStyle = s.red
        ? `rgba(255, 60, 60, ${s.alpha})`
        : `rgba(255, 255, 255, ${s.2})`;
      ctx.fill();
      s.y += s.speed;
      if (s.y > h) { s.y = -2; s.x = Math.random() * w; }
    }
    requestAnimationFrame(draw);
  }

  window.addEventListener('resize', resize);
  resize();
  draw();
})();

// ---------- State ----------
const state = {
  backend: localStorage.getItem('cookies_eater_backend') || '',
  selectedFiles: [],      // { file, relPath }
  activeJobId: null,
  pollTimer: null,
  running: false,
};

const $ = (id) => document.getElementById(id);

// ---------- Backend URL ----------
function initBackendUrl() {
  const input = $('backend-url');
  if (state.backend) {
    input.value = state.backend;
  } else {
    // Allow global override if user edits index.html
    if (window.COOKIES_EATER_BACKEND_URL) {
      input.value = window.COOKIES_EATER_BACKEND_URL;
    }
  }
}

function getBackend() {
  return ($('backend-url').value || '').trim().replace(/\/+$/, '');
}

$('save-backend-btn').addEventListener('click', () => {
  state.backend = getBackend();
  localStorage.setItem('cookies_eater_backend', state.backend);
  $('health-text').textContent = 'Saved — testing...';
  checkHealth();
});

$('test-backend-btn').addEventListener('click', checkHealth);

async function checkHealth() {
  const base = getBackend();
  const pill = $('health-text');
  const banner = $('cold-banner');
  if (!base) {
    pill.textContent = 'No backend URL';
    return;
  }
  pill.textContent = 'Connecting...';
  banner.classList.remove('show');
  const start = Date.now();
  const coldTimer = setTimeout(() => {
    if (pill.textContent === 'Connecting...') {
      banner.classList.add('show');
    }
  }, 3500);

  try {
    const res = await fetch(`${base}/api/health`, { method: 'GET' });
    clearTimeout(coldTimer);
    banner.classList.remove('show');
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const data = await res.json();
    const secs = ((Date.now() - start) / 1000).toFixed(1);
    pill.textContent = `ONLINE · Upstash: ${data.upstash_connected ? 'ON' : 'OFF'} · ${secs}s`;
    pill.style.color = 'var(--cyber-green)';
  } catch (e) {
    clearTimeout(coldTimer);
    banner.classList.add('show');
    pill.textContent = 'OFFLINE / Cold Start';
    pill.style.color = '#ff4d4d';
  }
}

// ---------- File selection ----------
const dropzone = $('dropzone');
const archiveInput = $('archive-input');
const folderInput = $('folder-input');

$('pick-archive-btn').addEventListener('click', () => archiveInput.click());
$('pick-folder-btn').addEventListener('click', () => folderInput.click());
dropzone.addEventListener('click', (e) => {
  if (e.target.closest('button')) return;
  archiveInput.click();
});

dropzone.addEventListener('dragover', (e) => {
  e.preventDefault();
  dropzone.classList.add('dragover');
});
dropzone.addEventListener('dragleave', () => dropzone.classList.remove('dragover'));
dropzone.addEventListener('drop', (e) => {
  e.preventDefault();
  dropzone.classList.remove('dragover');
  const files = Array.from(e.dataTransfer.files || []);
  addFiles(files.map(f => ({ file: f, relPath: f.webkitRelativePath || f.name })));
});

archiveInput.addEventListener('change', () => {
  const files = Array.from(archiveInput.files || []);
  addFiles(files.map(f => ({ file: f, relPath: f.name })));
  archiveInput.value = '';
});

folderInput.addEventListener('change', () => {
  const files = Array.from(folderInput.files || []);
  addFiles(files.map(f => ({ file: f, relPath: f.webkitRelativePath || f.name })));
  folderInput.value = '';
});

$('clear-files-btn').addEventListener('click', () => {
  state.selectedFiles = [];
  renderFileChips();
});

function addFiles(items) {
  state.selectedFiles.push(...items);
  renderFileChips();
}

function renderFileChips() {
  const wrap = $('file-chips');
  wrap.innerHTML = '';
  if (!state.selectedFiles.length) return;

  const isSingleArchive = state.selectedFiles.length === 1 &&
    /\.(zip|rar|7z|tar|tar\.gz|tgz|tar\.bz2|tbz2|tar\.xz|txz)$/i.test(state.selectedFiles[0].file.name);

  state.selectedFiles.slice(0, 40).forEach(item => {
    const chip = document.createElement('div');
    chip.className = 'chip';
    chip.textContent = item.relPath + ' (' + formatBytes(item.file.size) + ')';
    wrap.appendChild(chip);
  });
  if (state.selectedFiles.length > 40) {
    const more = document.createElement('div');
    more.className = 'chip';
    more.textContent = `+${state.selectedFiles.length - 40} more...`;
    wrap.appendChild(more);
  }
}

function formatBytes(bytes) {
  if (bytes < 1024) return bytes + ' B';
  if (bytes < 1048576) return (bytes / 1024).toFixed(1) + ' KB';
  return (bytes / 1048576).toFixed(2) + ' MB';
}

// ---------- Terminal ----------
function appendLog(msg, ts) {
  const term = $('terminal');
  const empty = term.querySelector('.empty-state');
  if (empty) empty.remove();

  const div = document.createElement('div');
  div.className = 'log-line';

  let cls = '';
  if (msg.includes('[OK]')) cls = 'log-ok';
  else if (msg.includes('[INVALID]')) cls = 'log-invalid';
  else if (msg.includes('[CACHED]')) cls = 'log-cached';
  else if (msg.includes('[SKIP]')) cls = 'log-skip';
  else if (msg.includes('[ERROR]')) cls = 'log-error';
  else if (msg.includes('[INFO]') || msg.includes('[WARN]') || msg.includes('[FAIL]')) cls = 'log-info';

  const timeStr = ts || new Date().toTimeString().slice(0, 8);
  const spanTs = document.createElement('span');
  spanTs.className = 'ts';
  spanTs.textContent = `[${timeStr}]`;
  const spanMsg = document.createElement('span');
  spanMsg.className = cls;
  spanMsg.textContent = msg;

  div.appendChild(spanTs);
  div.appendChild(spanMsg);
  term.appendChild(div);
  term.scrollTop = term.scrollHeight;
}

function clearTerminal() {
  $('terminal').innerHTML = '<div class="empty-state">Starting scan...</div>';
}

// ---------- Results rendering ----------
function renderResultCard(res, idx) {
  const list = $('results-list');
  const empty = list.querySelector('.empty-state');
  if (empty) empty.remove();

  const item = document.createElement('div');
  item.className = 'result-item';

  const top = document.createElement('div');
  top.className = 'result-top';
  const path = document.createElement('div');
  path.className = 'result-path';
  path.textContent = `#${idx} · ${res.relative_path}`;
  top.appendChild(path);
  item.appendChild(top);

  const meta = document.createElement('div');
  meta.className = 'result-meta';
  meta.textContent = `Source: ${res.source} · Expiry: ${res.expiry}`;
  item.appendChild(meta);

  const urlBox = document.createElement('div');
  urlBox.className = 'result-url';
  urlBox.textContent = res.url;
  item.appendChild(urlBox);

  const btnRow = document.createElement('div');
  btnRow.style.display = 'flex';
  btnRow.style.gap = '8px';

  const copyBtn = document.createElement('button');
  copyBtn.className = 'mini-btn';
  copyBtn.textContent = 'Copy URL';
  copyBtn.addEventListener('click', () => {
    navigator.clipboard.writeText(res.url).then(() => {
      copyBtn.textContent = 'Copied!';
      setTimeout(() => copyBtn.textContent = 'Copy URL', 1500);
    });
  });

  const openBtn = document.createElement('button');
  openBtn.className = 'mini-btn ghost';
  openBtn.textContent = 'Open URL';
  openBtn.addEventListener('click', () => window.open(res.url, '_blank'));

  btnRow.appendChild(copyBtn);
  btnRow.appendChild(openBtn);
  item.appendChild(btnRow);

  list.appendChild(item);
  list.scrollTop = list.scrollHeight;
}

// ---------- Start Scan ----------
$('start-btn').addEventListener('click', startScan);

async function startScan() {
  if (state.running) return;
  const base = getBackend();
  if (!base) {
    alert('Please enter and save your Render backend URL first.');
    return;
  }
  if (!state.selectedFiles.length) {
    alert('Please choose an archive (.rar/.zip/.7z/.tar), a .txt file, or a folder.');
    return;
  }

  state.running = true;
  $('start-btn').disabled = true;
  $('download-btn').disabled = true;
  $('results-list').innerHTML = '<div class="empty-state">Waiting for valid URLs...</div>';
  clearTerminal();
  updateStats(0, 0, 0, 'UPLOADING');

  const form = new FormData();
  const archiveExtRe = /\.(zip|rar|7z|tar|tar\.gz|tgz|tar\.bz2|tbz2|tar\.xz|txz)$/i;

  if (state.selectedFiles.length === 1 && archiveExtRe.test(state.selectedFiles[0].file.name)) {
    form.append('archive', state.selectedFiles[0].file, state.selectedFiles[0].file.name);
  } else {
    const relPaths = [];
    for (const item of state.selectedFiles) {
      form.append('files', item.file, item.file.name);
      relPaths.push(item.relPath);
    }
    form.append('relative_paths', JSON.stringify(relPaths));
  }

  form.append('workers', $('workers-input').value || '10');
  form.append('use_cache', $('use-cache').checked ? 'true' : 'false');
  form.append('reset_state', $('reset-state').checked ? 'true' : 'false');

  appendLog('[INFO] Uploading files to backend...', null);

  try {
    const res = await fetch(`${base}/api/scan`, { method: 'POST', body: form });
    if (!res.ok) {
      const errText = await res.text();
      throw new Error(`HTTP ${res.status}: ${errText}`);
    }
    const data = await res.json();
    state.activeJobId = data.job_id;
    appendLog(`[INFO] Job created: ${data.job_id} (${data.input_label})`, null);
    updateStats(0, 0, 0, 'RUNNING');
    pollJob(base, data.job_id);
  } catch (e) {
    appendLog(`[ERROR] ${e.message}`, null);
    updateStats(0, 0, 0, 'FAILED');
    state.running = false;
    $('start-btn').disabled = false;
  }
}

let renderedValidCount = 0;

async function pollJob(base, jobId) {
  if (state.pollTimer) clearTimeout(state.pollTimer);

  try {
    const res = await fetch(`${base}/api/jobs/${jobId}`);
    if (!res.ok) throw new Error('HTTP ' + res.status);
    const job = await res.json();

    // Render logs incrementally
    if (Array.isArray(job.logs)) {
      const existingCount = document.querySelectorAll('#terminal .log-line').length;
      for (let i = existingCount; i < job.logs.length; i++) {
        appendLog(job.logs[i].msg, job.logs[i].t);
      }
    }

    // Render valid results incrementally
    if (Array.isArray(job.valid_results)) {
      while (renderedValidCount < job.valid_results.length) {
        renderResultCard(job.valid_results[renderedValidCount], renderedValidCount + 1);
        renderedValidCount++;
      }
    }

    const stats = job.stats || {};
    updateStats(
      stats.valid || 0,
      stats.invalid || 0,
      stats.skipped || 0,
      (job.status || 'RUNNING').toUpperCase()
    );

    if (job.status === 'completed') {
      appendLog(`[INFO] Scan completed! Output file: ${job.output_filename}`, null);
      $('download-btn').disabled = false;
      state.running = false;
      $('start-btn').disabled = false;
      return;
    }
    if (job.status === 'failed') {
      appendLog(`[ERROR] Job failed: ${job.error || 'unknown error'}`, null);
      state.running = false;
      $('start-btn').disabled = false;
      return;
    }

    state.pollTimer = setTimeout(() => pollJob(base, jobId), 800);
  } catch (e) {
    appendLog(`[WARN] Poll error (retrying): ${e.message}`, null);
    state.pollTimer = setTimeout(() => pollJob(base, jobId), 1500);
  }
}

function updateStats(valid, invalid, skipped, status) {
  $('stat-valid').textContent = valid;
  $('stat-invalid').textContent = invalid;
  $('stat-skipped').textContent = skipped;
  $('stat-status').textContent = status;
}

// ---------- Download ----------
$('download-btn').addEventListener('click', async () => {
  const base = getBackend();
  if (!base || !state.activeJobId) return;
  try {
    const url = `${base}/api/jobs/${state.activeJobId}/download`;
    const res = await fetch(url);
    if (!res.ok) throw new Error('Download failed');
    const blob = await res.blob();
    const cd = res.headers.get('Content-Disposition') || '';
    let filename = 'valid_netflix_tokens.txt';
    const m = cd.match(/filename="?([^"]+)"?/);
    if (m) filename = m[1];

    const a = document.createElement('a');
    a.href = URL.createObjectURL(blob);
    a.download = filename;
    document.body.appendChild(a);
    a.click();
    a.remove();
    URL.revokeObjectURL(a.href);
  } catch (e) {
    alert('Download error: ' + e.message);
  }
});

// ---------- Init ----------
initBackendUrl();
if (getBackend()) checkHealth();
</script>
</body>
</html>