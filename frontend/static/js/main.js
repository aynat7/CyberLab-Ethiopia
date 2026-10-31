'use strict';
const CyberLab = {
  showAlert(message, type = 'info', container = '#alert-container', duration = 5000) {
    const icons = { success:'✓', danger:'✗', warning:'⚠', info:'ℹ' };
    const html = `<div class="alert alert-${type} alert-dismissible fade show" role="alert"><span>${icons[type]||icons.info}</span> ${message}<button type="button" class="btn-close" data-bs-dismiss="alert"></button></div>`;
    const el = document.querySelector(container);
    if (el) { el.innerHTML = html; if (duration > 0) setTimeout(() => { const a = el.querySelector('.alert'); if (a) a.remove(); }, duration); }
  },
  async post(url, data = {}) {
    const csrf = document.querySelector('input[name="csrf_token"]');
    if (csrf) data.csrf_token = csrf.value;
    const fd = new FormData();
    Object.entries(data).forEach(([k,v]) => fd.append(k, v));
    const r = await fetch(url, { method:'POST', body:fd, headers:{'X-Requested-With':'XMLHttpRequest'} });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    return r.json();
  },
  initTooltips() { document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => new bootstrap.Tooltip(el)); },
  animateCounter(el, target, duration = 1500) {
    let current = 0; const increment = target / (duration / 16);
    const t = setInterval(() => { current += increment; if (current >= target) { clearInterval(t); el.textContent = target.toLocaleString(); } else { el.textContent = Math.floor(current).toLocaleString(); } }, 16);
  },
  initCounters() {
    document.querySelectorAll('[data-counter]').forEach(el => {
      const target = parseInt(el.dataset.counter, 10);
      if (!isNaN(target)) {
        const obs = new IntersectionObserver(entries => { entries.forEach(e => { if (e.isIntersecting) { CyberLab.animateCounter(el, target); obs.unobserve(el); } }); });
        obs.observe(el);
      }
    });
  },
  animateProgressBars() { document.querySelectorAll('.progress-bar[data-width]').forEach(b => { setTimeout(() => { b.style.width = b.dataset.width + '%'; }, 200); }); },
  initSidebar() {
    const toggle = document.getElementById('sidebar-toggle');
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebar-overlay');
    if (toggle && sidebar) { toggle.addEventListener('click', () => { sidebar.classList.toggle('sidebar-open'); if (overlay) overlay.classList.toggle('active'); }); }
    if (overlay) { overlay.addEventListener('click', () => { if (sidebar) sidebar.classList.remove('sidebar-open'); overlay.classList.remove('active'); }); }
  },
  startQuizTimer(seconds, displayEl, onExpire) {
    let remaining = seconds;
    const update = () => {
      const m = Math.floor(remaining / 60).toString().padStart(2,'0');
      const s = (remaining % 60).toString().padStart(2,'0');
      if (displayEl) { displayEl.textContent = `${m}:${s}`; if (remaining <= 30) displayEl.classList.add('warning'); if (remaining <= 10) { displayEl.classList.remove('warning'); displayEl.classList.add('danger'); } }
      if (remaining <= 0) { clearInterval(CyberLab._quizTimer); if (onExpire) onExpire(); } remaining--;
    };
    update(); CyberLab._quizTimer = setInterval(update, 1000);
  },
  init() {
    this.initTooltips(); this.initCounters(); this.animateProgressBars(); this.initSidebar();
    document.querySelectorAll('[data-confirm]').forEach(el => { el.addEventListener('click', e => { if (!confirm(el.dataset.confirm)) e.preventDefault(); }); });
  }
};

function initMatrixRain(canvasId) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  canvas.width = canvas.offsetWidth; canvas.height = canvas.offsetHeight;
  const chars = '01アイウエオABCDEFGHIJKLMNOP<>{}[]';
  const fontSize = 14; const columns = Math.floor(canvas.width / fontSize);
  const drops = Array(columns).fill(1);
  function draw() {
    ctx.fillStyle = 'rgba(10,15,30,0.05)'; ctx.fillRect(0,0,canvas.width,canvas.height);
    for (let i = 0; i < drops.length; i++) {
      const char = chars[Math.floor(Math.random() * chars.length)];
      ctx.fillStyle = i % 3 === 0 ? '#00d4ff33' : '#1a6ef722';
      ctx.font = fontSize + 'px monospace';
      ctx.fillText(char, i * fontSize, drops[i] * fontSize);
      if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) drops[i] = 0;
      drops[i]++;
    }
  }
  const id = setInterval(draw, 60);
  window.addEventListener('resize', () => { clearInterval(id); canvas.width = canvas.offsetWidth; canvas.height = canvas.offsetHeight; drops.length = Math.floor(canvas.width / fontSize); drops.fill(1); });
}

document.addEventListener('DOMContentLoaded', () => { CyberLab.init(); initMatrixRain('matrix-canvas'); });
