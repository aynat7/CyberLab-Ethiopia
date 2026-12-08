'use strict';

const CyberLab = {
  getCookie(name) {
    let cookieValue = null;
    if (document.cookie && document.cookie !== '') {
      const cookies = document.cookie.split(';');
      for (let i = 0; i < cookies.length; i++) {
        const cookie = cookies[i].trim();
        if (cookie.substring(0, name.length + 1) === (name + '=')) {
          cookieValue = decodeURIComponent(cookie.substring(name.length + 1));
          break;
        }
      }
    }
    return cookieValue;
  },

  toast(title, message, type = 'info', duration = 4500) {
    let container = document.getElementById('cyber-toast-container');
    if (!container) {
      container = document.createElement('div');
      container.id = 'cyber-toast-container';
      container.className = 'toast-cyber-container';
      document.body.appendChild(container);
    }

    const icons = {
      success: '<i class="bi bi-check-circle-fill text-green"></i>',
      danger: '<i class="bi bi-exclamation-triangle-fill text-red"></i>',
      warning: '<i class="bi bi-exclamation-circle-fill text-orange"></i>',
      info: '<i class="bi bi-info-circle-fill text-cyan"></i>'
    };

    const toastEl = document.createElement('div');
    toastEl.className = `toast-cyber toast-${type}`;
    toastEl.innerHTML = `
      <div class="toast-cyber-icon">${icons[type] || icons.info}</div>
      <div class="toast-cyber-body">
        <div class="toast-cyber-title">${title}</div>
        <div class="toast-cyber-message">${message}</div>
      </div>
      <button type="button" class="toast-cyber-close" aria-label="Close">&times;</button>
    `;

    container.appendChild(toastEl);

    // Trigger animation
    requestAnimationFrame(() => {
      toastEl.classList.add('show');
    });

    const closeBtn = toastEl.querySelector('.toast-cyber-close');
    const dismiss = () => {
      toastEl.classList.remove('show');
      setTimeout(() => toastEl.remove(), 350);
    };

    if (closeBtn) closeBtn.addEventListener('click', dismiss);
    if (duration > 0) setTimeout(dismiss, duration);
  },

  confirmDialog(options = {}) {
    const {
      title = 'Confirm Action',
      message = 'Are you sure you want to proceed?',
      confirmText = 'Confirm',
      confirmClass = 'btn-cyber-primary',
      cancelText = 'Cancel',
      onConfirm = () => {}
    } = options;

    let modalEl = document.getElementById('cyber-confirm-modal');
    if (!modalEl) {
      modalEl = document.createElement('div');
      modalEl.id = 'cyber-confirm-modal';
      modalEl.className = 'modal fade modal-cyber';
      modalEl.tabIndex = -1;
      modalEl.innerHTML = `
        <div class="modal-dialog modal-dialog-centered">
          <div class="modal-content">
            <div class="modal-header">
              <h5 class="modal-title h6 fw-bold text-white mb-0" id="cyberConfirmTitle"></h5>
              <button type="button" class="btn-close btn-close-white" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <div class="modal-body">
              <p class="text-secondary small mb-0" id="cyberConfirmMessage"></p>
            </div>
            <div class="modal-footer">
              <button type="button" class="btn btn-sm btn-cyber-outline" data-bs-dismiss="modal" id="cyberConfirmCancelBtn"></button>
              <button type="button" class="btn btn-sm" id="cyberConfirmActionBtn"></button>
            </div>
          </div>
        </div>
      `;
      document.body.appendChild(modalEl);
    }

    const titleEl = modalEl.querySelector('#cyberConfirmTitle');
    const msgEl = modalEl.querySelector('#cyberConfirmMessage');
    const cancelBtn = modalEl.querySelector('#cyberConfirmCancelBtn');
    const actionBtn = modalEl.querySelector('#cyberConfirmActionBtn');

    titleEl.textContent = title;
    msgEl.textContent = message;
    cancelBtn.textContent = cancelText;
    actionBtn.textContent = confirmText;
    actionBtn.className = `btn btn-sm ${confirmClass}`;

    const modal = new bootstrap.Modal(modalEl);

    // Replace click handler cleanly
    const newActionBtn = actionBtn.cloneNode(true);
    actionBtn.parentNode.replaceChild(newActionBtn, actionBtn);

    newActionBtn.addEventListener('click', () => {
      modal.hide();
      onConfirm();
    });

    modal.show();
  },

  initPasswordToggles() {
    document.querySelectorAll('.password-field-wrapper').forEach(wrapper => {
      const input = wrapper.querySelector('input[type="password"], input[type="text"]');
      let toggle = wrapper.querySelector('.btn-pw-toggle');
      if (!toggle && input) {
        toggle = document.createElement('button');
        toggle.type = 'button';
        toggle.className = 'btn-pw-toggle';
        toggle.setAttribute('aria-label', 'Toggle password visibility');
        toggle.innerHTML = '<i class="bi bi-eye"></i>';
        wrapper.appendChild(toggle);
      }
      if (toggle && input && !toggle._hasListener) {
        toggle._hasListener = true;
        toggle.addEventListener('click', () => {
          const isPw = input.type === 'password';
          input.type = isPw ? 'text' : 'password';
          toggle.innerHTML = isPw ? '<i class="bi bi-eye-slash text-cyan"></i>' : '<i class="bi bi-eye"></i>';
        });
      }
    });
  },

  copyText(text, btnEl) {
    if (!text) return;
    navigator.clipboard.writeText(text).then(() => {
      if (btnEl) {
        const origHtml = btnEl.innerHTML;
        btnEl.innerHTML = '<i class="bi bi-check2 text-green"></i> Copied!';
        setTimeout(() => { btnEl.innerHTML = origHtml; }, 2000);
      }
      CyberLab.toast('Copied', 'Content copied to clipboard.', 'success', 2500);
    }).catch(err => {
      console.error(err);
      CyberLab.toast('Error', 'Unable to copy text.', 'danger', 3000);
    });
  },

  async post(url, data = {}) {
    const csrf = this.getCookie('csrftoken') || document.querySelector('input[name="csrfmiddlewaretoken"]')?.value;
    const headers = { 'X-Requested-With': 'XMLHttpRequest' };
    if (csrf) headers['X-CSRFToken'] = csrf;

    let body;
    if (data instanceof FormData) {
      body = data;
    } else {
      headers['Content-Type'] = 'application/json';
      body = JSON.stringify(data);
    }

    const r = await fetch(url, { method: 'POST', body, headers });
    if (!r.ok) throw new Error('HTTP ' + r.status);
    return r.json();
  },

  initTooltips() {
    document.querySelectorAll('[data-bs-toggle="tooltip"]').forEach(el => new bootstrap.Tooltip(el));
  },

  animateCounter(el, target, duration = 1500) {
    let current = 0;
    const increment = target / (duration / 16);
    const t = setInterval(() => {
      current += increment;
      if (current >= target) {
        clearInterval(t);
        el.textContent = target.toLocaleString();
      } else {
        el.textContent = Math.floor(current).toLocaleString();
      }
    }, 16);
  },

  initCounters() {
    document.querySelectorAll('[data-counter]').forEach(el => {
      const target = parseInt(el.dataset.counter, 10);
      if (!isNaN(target)) {
        const obs = new IntersectionObserver(entries => {
          entries.forEach(e => {
            if (e.isIntersecting) {
              CyberLab.animateCounter(el, target);
              obs.unobserve(el);
            }
          });
        });
        obs.observe(el);
      }
    });
  },

  animateProgressBars() {
    document.querySelectorAll('.progress-bar[data-width]').forEach(b => {
      setTimeout(() => { b.style.width = b.dataset.width + '%'; }, 200);
    });
  },

  initSidebar() {
    const toggle = document.getElementById('sidebar-toggle');
    const sidebar = document.getElementById('sidebar');
    const overlay = document.getElementById('sidebar-overlay');
    if (toggle && sidebar) {
      toggle.addEventListener('click', () => {
        sidebar.classList.toggle('sidebar-open');
        if (overlay) overlay.classList.toggle('active');
      });
    }
    if (overlay) {
      overlay.addEventListener('click', () => {
        if (sidebar) sidebar.classList.remove('sidebar-open');
        overlay.classList.remove('active');
      });
    }
  },

  startQuizTimer(seconds, displayEl, onExpire) {
    let remaining = seconds;
    const update = () => {
      const m = Math.floor(remaining / 60).toString().padStart(2, '0');
      const s = (remaining % 60).toString().padStart(2, '0');
      if (displayEl) {
        displayEl.textContent = `${m}:${s}`;
        if (remaining <= 30) displayEl.classList.add('warning');
        if (remaining <= 10) {
          displayEl.classList.remove('warning');
          displayEl.classList.add('danger');
        }
      }
      if (remaining <= 0) {
        clearInterval(CyberLab._quizTimer);
        if (onExpire) onExpire();
      }
      remaining--;
    };
    update();
    CyberLab._quizTimer = setInterval(update, 1000);
  },

  init() {
    this.initTooltips();
    this.initCounters();
    this.animateProgressBars();
    this.initSidebar();
    this.initPasswordToggles();

    // Hook data-confirm using cyber confirmation modal
    document.querySelectorAll('[data-confirm]').forEach(el => {
      el.addEventListener('click', e => {
        const msg = el.dataset.confirm;
        if (msg) {
          e.preventDefault();
          CyberLab.confirmDialog({
            title: 'Confirmation Required',
            message: msg,
            confirmText: 'Yes, Proceed',
            confirmClass: el.classList.contains('btn-cyber-danger') ? 'btn-cyber-danger' : 'btn-cyber-primary',
            onConfirm: () => {
              if (el.tagName === 'A') {
                window.location.href = el.href;
              } else if (el.type === 'submit' && el.form) {
                el.form.submit();
              }
            }
          });
        }
      });
    });
  }
};

function initMatrixRain(canvasId) {
  const canvas = document.getElementById(canvasId);
  if (!canvas) return;
  const ctx = canvas.getContext('2d');
  canvas.width = canvas.offsetWidth;
  canvas.height = canvas.offsetHeight;
  const chars = '01アイウエオABCDEFGHIJKLMNOP<>{}[]';
  const fontSize = 14;
  const columns = Math.floor(canvas.width / fontSize);
  const drops = Array(columns).fill(1);
  function draw() {
    ctx.fillStyle = 'rgba(11, 17, 32, 0.08)';
    ctx.fillRect(0, 0, canvas.width, canvas.height);
    for (let i = 0; i < drops.length; i++) {
      const char = chars[Math.floor(Math.random() * chars.length)];
      ctx.fillStyle = i % 3 === 0 ? '#06b6d433' : '#3b82f622';
      ctx.font = fontSize + 'px monospace';
      ctx.fillText(char, i * fontSize, drops[i] * fontSize);
      if (drops[i] * fontSize > canvas.height && Math.random() > 0.975) drops[i] = 0;
      drops[i]++;
    }
  }
  const id = setInterval(draw, 60);
  window.addEventListener('resize', () => {
    clearInterval(id);
    canvas.width = canvas.offsetWidth;
    canvas.height = canvas.offsetHeight;
    drops.length = Math.floor(canvas.width / fontSize);
    drops.fill(1);
  });
}

function toggleNavSearch() {
  const popover = document.getElementById('navSearchPopover');
  const input = document.getElementById('navSearchInput');
  if (!popover) return;
  const isHidden = popover.classList.contains('hidden');
  popover.classList.toggle('hidden');
  if (isHidden && input) {
    setTimeout(() => input.focus(), 50);
  }
}

document.addEventListener('click', (e) => {
  const wrapper = document.getElementById('navSearchWrapper');
  const popover = document.getElementById('navSearchPopover');
  if (wrapper && popover && !wrapper.contains(e.target)) {
    popover.classList.add('hidden');
  }
});

document.addEventListener('keydown', (e) => {
  if ((e.ctrlKey && e.key.toLowerCase() === 'k') || (e.key === '/' && !['INPUT', 'TEXTAREA', 'SELECT'].includes(document.activeElement?.tagName))) {
    const popover = document.getElementById('navSearchPopover');
    const input = document.getElementById('navSearchInput');
    if (popover && input) {
      e.preventDefault();
      popover.classList.remove('hidden');
      input.focus();
      input.select();
    }
  } else if (e.key === 'Escape') {
    const popover = document.getElementById('navSearchPopover');
    if (popover) popover.classList.add('hidden');
  }
});

document.addEventListener('DOMContentLoaded', () => {
  CyberLab.init();
  initMatrixRain('matrix-canvas');
});
