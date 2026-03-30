/**
 * Troque para a URL pública do Railway em produção, ex.:
 * const API_BASE = 'https://seu-app.up.railway.app';
 */
const API_BASE = 'http://127.0.0.1:8000';

const fileInput = document.getElementById('file');
const btn = document.getElementById('btn');
const list = document.getElementById('list');
const err = document.getElementById('err');

function setError(msg) {
  if (!msg) {
    err.hidden = true;
    err.textContent = '';
    return;
  }
  err.hidden = false;
  err.textContent = msg;
}

fileInput.addEventListener('change', () => {
  btn.disabled = !fileInput.files?.length;
});

btn.addEventListener('click', async () => {
  const f = fileInput.files?.[0];
  if (!f) return;
  setError('');
  list.innerHTML = '';
  btn.disabled = true;

  const fd = new FormData();
  fd.append('file', f, f.name);

  try {
    const res = await fetch(`${API_BASE}/authenticate`, {
      method: 'POST',
      body: fd,
    });
    if (!res.ok) {
      const t = await res.text();
      throw new Error(t || `HTTP ${res.status}`);
    }
    const data = await res.json();
    const hashes = data.hashes || [];
    hashes.forEach((h) => {
      const li = document.createElement('li');
      li.textContent = h;
      list.appendChild(li);
    });
  } catch (e) {
    setError(e.message || String(e));
  } finally {
    btn.disabled = false;
  }
});
