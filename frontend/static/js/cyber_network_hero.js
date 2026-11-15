/**
 * CyberLab Ethiopia — Animated Cybersecurity Network Hero
 * High-performance, lightweight Canvas-based digital constellation & data pulse network.
 * Features:
 * - Floating nodes in cyan (#06B6D4) and blue (#3B82F6)
 * - Dynamic network connection lines with opacity falloff
 * - Faint geometric mesh facet fills (triangular constellation meshes)
 * - Flowing digital data packets traveling across network lines
 * - Subtle ambient pulse and depth
 * - Gentle mouse/touch interaction (desktop)
 * - Automatic pause on hidden tab and off-screen scroll (IntersectionObserver)
 * - Full prefers-reduced-motion accessibility support
 * - Dynamic particle scaling for mobile / low-power devices
 */

(function () {
  'use strict';

  const canvas = document.getElementById('cyberHeroCanvas');
  if (!canvas) return;

  const heroSection = document.getElementById('heroSection') || canvas.parentElement;
  const ctx = canvas.getContext('2d');
  if (!ctx) return;

  // Accessibility check
  const prefersReducedMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  // Configuration Tokens (Strictly aligned with CyberLab Palette)
  const PALETTE = {
    cyan: '#06B6D4',
    blue: '#3B82F6',
    white: '#F8FAFC',
    faintLineCyan: 'rgba(6, 182, 212, ',
    faintLineBlue: 'rgba(59, 130, 246, ',
    meshFillCyan: 'rgba(6, 182, 212, 0.022)',
    meshFillBlue: 'rgba(59, 130, 246, 0.018)',
    packetGlow: 'rgba(34, 211, 238, 0.85)'
  };

  let width = 0;
  let height = 0;
  let dpr = 1;
  let particles = [];
  let packets = [];
  let animFrameId = null;
  let isRunning = false;
  let isVisible = true;
  let maxConnectDist = 125;
  let maxConnectDistSq = maxConnectDist * maxConnectDist;
  let particleCount = 75;

  // Mouse interaction state
  const mouse = {
    x: -9999,
    y: -9999,
    radius: 130,
    active: false
  };

  // Determine optimal density based on viewport
  function calculateDensity() {
    const screenWidth = window.innerWidth;
    if (screenWidth < 576) {
      particleCount = 28;
      maxConnectDist = 85;
    } else if (screenWidth < 992) {
      particleCount = 50;
      maxConnectDist = 105;
    } else if (screenWidth < 1440) {
      particleCount = 78;
      maxConnectDist = 130;
    } else {
      particleCount = 95;
      maxConnectDist = 145;
    }
    maxConnectDistSq = maxConnectDist * maxConnectDist;
  }

  // Particle Constructor
  class Particle {
    constructor() {
      this.reset(true);
    }

    reset(initial = false) {
      this.x = initial ? Math.random() * width : (Math.random() < 0.5 ? -10 : width + 10);
      this.y = initial ? Math.random() * height : Math.random() * height;

      // Gentle, organic floating velocity
      const angle = Math.random() * Math.PI * 2;
      const speed = 0.22 + Math.random() * 0.35;
      this.vx = Math.cos(angle) * speed;
      this.vy = Math.sin(angle) * speed;

      // Color selection (65% cyan, 25% blue, 10% white accent)
      const roll = Math.random();
      if (roll < 0.65) {
        this.color = PALETTE.cyan;
        this.baseColor = 'cyan';
      } else if (roll < 0.90) {
        this.color = PALETTE.blue;
        this.baseColor = 'blue';
      } else {
        this.color = PALETTE.white;
        this.baseColor = 'white';
      }

      this.radius = 1.2 + Math.random() * 1.6;
      this.baseAlpha = 0.35 + Math.random() * 0.5;
      this.pulsePhase = Math.random() * Math.PI * 2;
      this.pulseSpeed = 0.02 + Math.random() * 0.025;
    }

    update() {
      this.x += this.vx;
      this.y += this.vy;

      // Wrap around bounds with gentle padding
      const pad = 20;
      if (this.x < -pad) this.x = width + pad;
      if (this.x > width + pad) this.x = -pad;
      if (this.y < -pad) this.y = height + pad;
      if (this.y > height + pad) this.y = -pad;

      // Gentle interactive mouse displacement
      if (mouse.active) {
        const dx = this.x - mouse.x;
        const dy = this.y - mouse.y;
        const distSq = dx * dx + dy * dy;
        const mouseRadSq = mouse.radius * mouse.radius;

        if (distSq < mouseRadSq && distSq > 0.1) {
          const dist = Math.sqrt(distSq);
          const force = (mouse.radius - dist) / mouse.radius;
          const pushX = (dx / dist) * force * 1.2;
          const pushY = (dy / dist) * force * 1.2;
          this.x += pushX;
          this.y += pushY;
        }
      }

      this.pulsePhase += this.pulseSpeed;
    }

    draw() {
      const currentAlpha = this.baseAlpha + Math.sin(this.pulsePhase) * 0.18;
      ctx.beginPath();
      ctx.arc(this.x, this.y, this.radius, 0, Math.PI * 2);

      if (this.baseColor === 'cyan') {
        ctx.fillStyle = `rgba(6, 182, 212, ${Math.max(0.15, currentAlpha)})`;
      } else if (this.baseColor === 'blue') {
        ctx.fillStyle = `rgba(59, 130, 246, ${Math.max(0.15, currentAlpha)})`;
      } else {
        ctx.fillStyle = `rgba(248, 250, 252, ${Math.max(0.2, currentAlpha)})`;
      }

      ctx.fill();

      // Subtle glow for larger particles
      if (this.radius > 2.0) {
        ctx.beginPath();
        ctx.arc(this.x, this.y, this.radius * 2.2, 0, Math.PI * 2);
        ctx.fillStyle = `rgba(6, 182, 212, ${currentAlpha * 0.18})`;
        ctx.fill();
      }
    }
  }

  // Flowing Data Packet traversing network lines
  class DataPacket {
    constructor(pA, pB) {
      this.pA = pA;
      this.pB = pB;
      this.progress = 0;
      this.speed = 0.008 + Math.random() * 0.012;
      this.alive = true;
    }

    update() {
      this.progress += this.speed;
      if (this.progress >= 1) {
        this.alive = false;
      }
    }

    draw() {
      const curX = this.pA.x + (this.pB.x - this.pA.x) * this.progress;
      const curY = this.pA.y + (this.pB.y - this.pA.y) * this.progress;

      ctx.beginPath();
      ctx.arc(curX, curY, 2.0, 0, Math.PI * 2);
      ctx.fillStyle = PALETTE.packetGlow;
      ctx.fill();

      // Soft trailing halo
      ctx.beginPath();
      ctx.arc(curX, curY, 4.5, 0, Math.PI * 2);
      ctx.fillStyle = 'rgba(6, 182, 212, 0.25)';
      ctx.fill();
    }
  }

  // Resize canvas to match hero section precisely
  function handleResize() {
    if (!heroSection) return;
    const rect = heroSection.getBoundingClientRect();
    width = rect.width;
    height = rect.height;
    dpr = Math.min(window.devicePixelRatio || 1, 2);

    canvas.width = Math.floor(width * dpr);
    canvas.height = Math.floor(height * dpr);
    canvas.style.width = `${width}px`;
    canvas.style.height = `${height}px`;

    ctx.scale(dpr, dpr);

    calculateDensity();

    // Re-seed particles when resized meaningfully
    if (particles.length === 0 || Math.abs(particles.length - particleCount) > 10) {
      particles = [];
      for (let i = 0; i < particleCount; i++) {
        particles.push(new Particle());
      }
    }
  }

  // Draw lines, facet fills, and moving packets
  function drawNetworkConnections() {
    const len = particles.length;
    const canDrawFills = width >= 768; // Disable facet fills on mobile for maximum battery savings

    for (let i = 0; i < len; i++) {
      const p1 = particles[i];

      for (let j = i + 1; j < len; j++) {
        const p2 = particles[j];
        const dx = p1.x - p2.x;
        const dy = p1.y - p2.y;
        const distSq = dx * dx + dy * dy;

        if (distSq < maxConnectDistSq) {
          const dist = Math.sqrt(distSq);
          const alpha = (1 - dist / maxConnectDist) * 0.22;

          ctx.beginPath();
          ctx.moveTo(p1.x, p1.y);
          ctx.lineTo(p2.x, p2.y);
          ctx.strokeStyle = p1.baseColor === 'blue' && p2.baseColor === 'blue'
            ? `${PALETTE.faintLineBlue}${alpha})`
            : `${PALETTE.faintLineCyan}${alpha})`;
          ctx.lineWidth = 0.85;
          ctx.stroke();

          // Occasionally spawn a flowing data packet between connected nodes
          if (packets.length < 8 && Math.random() < 0.0018) {
            packets.push(new DataPacket(p1, p2));
          }

          // Optional 3-node triangular facet fill (constellation mesh)
          if (canDrawFills && j + 1 < len) {
            for (let k = j + 1; k < len; k++) {
              const p3 = particles[k];
              const d2x = p2.x - p3.x;
              const d2y = p2.y - p3.y;
              const d3x = p1.x - p3.x;
              const d3y = p1.y - p3.y;

              if ((d2x * d2x + d2y * d2y < maxConnectDistSq) &&
                  (d3x * d3x + d3y * d3y < maxConnectDistSq)) {
                ctx.beginPath();
                ctx.moveTo(p1.x, p1.y);
                ctx.lineTo(p2.x, p2.y);
                ctx.lineTo(p3.x, p3.y);
                ctx.closePath();
                ctx.fillStyle = (i % 2 === 0) ? PALETTE.meshFillCyan : PALETTE.meshFillBlue;
                ctx.fill();
                break; // Limit facet per pair to avoid over-drawing
              }
            }
          }
        }
      }
    }
  }

  // Animation Loop
  function tick() {
    if (!isRunning) return;

    ctx.clearRect(0, 0, width, height);

    // 1. Draw Network Connection Lines & Triangle Mesh
    drawNetworkConnections();

    // 2. Update & Draw Flowing Data Packets
    for (let i = packets.length - 1; i >= 0; i--) {
      const pkt = packets[i];
      pkt.update();
      if (pkt.alive) {
        pkt.draw();
      } else {
        packets.splice(i, 1);
      }
    }

    // 3. Update & Draw Individual Nodes
    for (let i = 0; i < particles.length; i++) {
      particles[i].update();
      particles[i].draw();
    }

    animFrameId = window.requestAnimationFrame(tick);
  }

  function start() {
    if (isRunning) return;
    isRunning = true;
    animFrameId = window.requestAnimationFrame(tick);
  }

  function stop() {
    isRunning = false;
    if (animFrameId) {
      window.cancelAnimationFrame(animFrameId);
      animFrameId = null;
    }
  }

  // Render a single static aesthetic frame if user prefers reduced motion
  function renderStaticFrame() {
    ctx.clearRect(0, 0, width, height);
    drawNetworkConnections();
    for (let i = 0; i < particles.length; i++) {
      particles[i].draw();
    }
  }

  // Initialize
  handleResize();

  if (prefersReducedMotion) {
    renderStaticFrame();
  } else {
    start();
  }

  // Listeners
  window.addEventListener('resize', () => {
    handleResize();
    if (prefersReducedMotion) {
      renderStaticFrame();
    }
  }, { passive: true });

  // Mouse interaction on Hero Section
  heroSection.addEventListener('mousemove', (e) => {
    const rect = heroSection.getBoundingClientRect();
    mouse.x = e.clientX - rect.left;
    mouse.y = e.clientY - rect.top;
    mouse.active = true;
  }, { passive: true });

  heroSection.addEventListener('mouseleave', () => {
    mouse.active = false;
    mouse.x = -9999;
    mouse.y = -9999;
  }, { passive: true });

  // Pause when browser tab is inactive / hidden
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) {
      isVisible = false;
      stop();
    } else {
      isVisible = true;
      if (!prefersReducedMotion) {
        start();
      }
    }
  });

  // Pause when hero is scrolled out of viewport
  if ('IntersectionObserver' in window) {
    const observer = new IntersectionObserver((entries) => {
      entries.forEach(entry => {
        if (entry.isIntersecting) {
          if (isVisible && !prefersReducedMotion) start();
        } else {
          stop();
        }
      });
    }, { threshold: 0.05 });

    observer.observe(heroSection);
  }

})();

