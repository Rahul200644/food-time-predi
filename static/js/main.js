// ── Particle Background ───────────────────────────────────────
const canvas = document.getElementById("particles");
const ctx    = canvas.getContext("2d");
let W, H, dots = [];

function resize() {
  W = canvas.width  = window.innerWidth;
  H = canvas.height = window.innerHeight;
}
resize();
window.addEventListener("resize", resize);

for (let i = 0; i < 55; i++) {
  dots.push({
    x:  Math.random() * window.innerWidth,
    y:  Math.random() * window.innerHeight,
    r:  Math.random() * 1.5 + 0.4,
    dx: (Math.random() - 0.5) * 0.4,
    dy: (Math.random() - 0.5) * 0.4,
    o:  Math.random() * 0.5 + 0.1,
  });
}

function drawParticles() {
  ctx.clearRect(0, 0, W, H);
  dots.forEach(d => {
    d.x += d.dx; d.y += d.dy;
    if (d.x < 0 || d.x > W) d.dx *= -1;
    if (d.y < 0 || d.y > H) d.dy *= -1;
    ctx.beginPath();
    ctx.arc(d.x, d.y, d.r, 0, Math.PI * 2);
    ctx.fillStyle = `rgba(255,140,60,${d.o})`;
    ctx.fill();
  });
  // Draw connecting lines
  for (let i = 0; i < dots.length; i++) {
    for (let j = i + 1; j < dots.length; j++) {
      const dx   = dots[i].x - dots[j].x;
      const dy   = dots[i].y - dots[j].y;
      const dist = Math.sqrt(dx * dx + dy * dy);
      if (dist < 130) {
        ctx.beginPath();
        ctx.moveTo(dots[i].x, dots[i].y);
        ctx.lineTo(dots[j].x, dots[j].y);
        ctx.strokeStyle = `rgba(255,140,60,${0.06 * (1 - dist / 130)})`;
        ctx.lineWidth = 0.8;
        ctx.stroke();
      }
    }
  }
  requestAnimationFrame(drawParticles);
}
drawParticles();

// ── Navbar scroll effect ──────────────────────────────────────
window.addEventListener("scroll", () => {
  document.getElementById("navbar").classList.toggle("scrolled", window.scrollY > 40);
});

// ── Counter animation for hero stats ─────────────────────────
function animateCounter(el, target, duration = 1500) {
  let start = null;
  const step = (ts) => {
    if (!start) start = ts;
    const progress = Math.min((ts - start) / duration, 1);
    const ease     = 1 - Math.pow(1 - progress, 3);
    el.textContent = Math.floor(ease * target);
    if (progress < 1) requestAnimationFrame(step);
    else el.textContent = target;
  };
  requestAnimationFrame(step);
}

const observer = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      document.querySelectorAll(".stat-num[data-count]").forEach(el => {
        animateCounter(el, parseInt(el.dataset.count));
      });
      observer.disconnect();
    }
  });
}, { threshold: 0.3 });

const heroStats = document.querySelector(".hero-stats");
if (heroStats) observer.observe(heroStats);

// ── Scroll reveal for sections ────────────────────────────────
const revealObserver = new IntersectionObserver((entries) => {
  entries.forEach(e => {
    if (e.isIntersecting) {
      e.target.style.opacity    = "1";
      e.target.style.transform  = "translateY(0)";
    }
  });
}, { threshold: 0.1 });

document.querySelectorAll(".flow-step, .ml-card, .tech-card, .arch-box").forEach(el => {
  el.style.opacity   = "0";
  el.style.transform = "translateY(30px)";
  el.style.transition = "opacity .6s ease, transform .6s ease";
  revealObserver.observe(el);
});

// ── Predict function ──────────────────────────────────────────
async function predict() {
  const btn        = document.getElementById("predictBtn");
  const btnText    = btn.querySelector(".btn-text");
  const btnLoader  = btn.querySelector(".btn-loader");
  const resultPanel = document.getElementById("resultPanel");
  const errorBox   = document.getElementById("errorBox");

  resultPanel.style.display = "none";
  errorBox.style.display    = "none";

  btn.disabled     = true;
  btnText.hidden   = true;
  btnLoader.hidden = false;

  const payload = {
    restaurant:      document.getElementById("restaurant").value.trim(),
    delivery:        document.getElementById("delivery").value.trim(),
    prep_time:       parseFloat(document.getElementById("prep").value) || 15,
    traffic:         document.getElementById("traffic").value,
    manual_distance: document.getElementById("manualDist").value || null,
  };

  try {
    const res  = await fetch("/predict", {
      method:  "POST",
      headers: { "Content-Type": "application/json" },
      body:    JSON.stringify(payload),
    });
    const data = await res.json();

    if (!res.ok) throw new Error(data.error || "Prediction failed.");

    document.getElementById("resultTime").textContent = `${data.predicted_minutes} min`;

    document.getElementById("resultDetails").innerHTML = `
      <div class="result-chip">
        <div class="chip-label">📏 Distance</div>
        <div class="chip-val">${data.distance} km</div>
      </div>
      <div class="result-chip">
        <div class="chip-label">🗺️ Source</div>
        <div class="chip-val">${data.distance_source}</div>
      </div>
      <div class="result-chip">
        <div class="chip-label">🍳 Prep Time</div>
        <div class="chip-val">${data.prep_time} min</div>
      </div>
      <div class="result-chip">
        <div class="chip-label">🚦 Traffic</div>
        <div class="chip-val">${data.traffic}</div>
      </div>
    `;

    resultPanel.style.display = "block";
    resultPanel.scrollIntoView({ behavior: "smooth", block: "nearest" });

  } catch (err) {
    errorBox.textContent    = "❌ " + err.message;
    errorBox.style.display  = "block";
  } finally {
    btn.disabled     = false;
    btnText.hidden   = false;
    btnLoader.hidden = true;
  }
}

// Enter key support
document.addEventListener("keydown", e => { if (e.key === "Enter") predict(); });
