"""DocuMind AI — Premium 3D Enterprise SaaS Theme & Visual Primitives.

Exports:
    STYLES: Complete dark-navy glassmorphism CSS design system.
    HERO_COPY: Brand headline, tagline, and value proposition markup.
    ORB: Multi-axis 3D neural AI orb with independent orbital rotations.
    BACKDROP: Ambient aurora glow and architectural grid background layer.
"""

STYLES = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@600;700;800&family=Outfit:wght@400;500;600;700&family=Figtree:wght@400;500;600&family=JetBrains+Mono:wght@400;500;600&display=swap');

:root {
  --bg-deep: #050814;
  --bg-navy: #080f24;
  --surface: rgba(13, 21, 44, 0.62);
  --surface-strong: rgba(11, 18, 38, 0.84);
  --surface-soft: rgba(16, 26, 54, 0.42);
  --ink: #ecf2ff;
  --ink-soft: #cad8f5;
  --muted: #8fa3c8;
  --line: rgba(148, 184, 255, 0.14);
  --line-strong: rgba(130, 186, 255, 0.34);
  --glass: linear-gradient(155deg, rgba(20, 34, 68, 0.72) 0%, rgba(8, 14, 30, 0.84) 100%);
  --glass-elevated: linear-gradient(145deg, rgba(26, 44, 86, 0.76) 0%, rgba(9, 15, 34, 0.88) 100%);
  --blue: #4f8cff;
  --blue-bright: #70a8ff;
  --cyan: #38e0ff;
  --cyan-soft: #9cebff;
  --violet: #9b7bff;
  --emerald: #5ff5cf;
  --amber: #ffd180;
  --rose: #ff8ea6;
  --radius-sm: 12px;
  --radius-md: 18px;
  --radius-lg: 24px;
  --shadow-card: 0 18px 46px rgba(2, 6, 18, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.06);
  --shadow-hover: 0 26px 56px rgba(2, 6, 18, 0.5), 0 0 32px rgba(79, 140, 255, 0.16), inset 0 1px 0 rgba(255, 255, 255, 0.1);
}

html, body, [class*="css"] {
  font-family: "Figtree", "Segoe UI", system-ui, sans-serif;
  -webkit-font-smoothing: antialiased;
}

::-webkit-scrollbar { width: 8px; height: 8px; }
::-webkit-scrollbar-track { background: rgba(5, 8, 20, 0.6); }
::-webkit-scrollbar-thumb {
  background: rgba(112, 152, 230, 0.24);
  border-radius: 999px;
}
::-webkit-scrollbar-thumb:hover { background: rgba(112, 168, 255, 0.42); }

.stApp {
  color: var(--ink);
  background:
    radial-gradient(980px 540px at 8% -12%, rgba(59, 130, 246, 0.22), transparent 58%),
    radial-gradient(820px 480px at 92% -4%, rgba(139, 92, 246, 0.18), transparent 54%),
    radial-gradient(720px 520px at 78% 108%, rgba(34, 211, 238, 0.11), transparent 48%),
    radial-gradient(600px 420px at 18% 82%, rgba(79, 140, 255, 0.08), transparent 52%),
    var(--bg-deep);
}

header[data-testid="stHeader"] { background: transparent; }
[data-testid="stDecoration"], footer, #MainMenu { display: none; }

[data-testid="stSidebar"] {
  background:
    radial-gradient(360px 260px at 20% 0%, rgba(56, 224, 255, 0.09), transparent 70%),
    linear-gradient(180deg, rgba(8, 13, 29, 0.96) 0%, rgba(5, 8, 20, 0.98) 100%);
  border-right: 1px solid var(--line);
}

[data-testid="stSidebar"] [data-testid="stVerticalBlock"] { gap: 0.7rem; }

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3,
h1, h2, h3 {
  font-family: "Outfit", "Figtree", sans-serif;
  letter-spacing: -0.03em;
  color: #f4f7ff;
}

.dm-backdrop {
  position: fixed;
  inset: 0;
  pointer-events: none;
  z-index: 0;
  overflow: hidden;
}

.dm-grid {
  position: absolute;
  inset: 0;
  background-image:
    linear-gradient(rgba(130, 170, 255, 0.045) 1px, transparent 1px),
    linear-gradient(90deg, rgba(130, 170, 255, 0.045) 1px, transparent 1px);
  background-size: 64px 64px;
  mask-image: radial-gradient(ellipse 75% 65% at 50% 28%, rgba(0, 0, 0, 0.7) 0%, transparent 82%);
  -webkit-mask-image: radial-gradient(ellipse 75% 65% at 50% 28%, rgba(0, 0, 0, 0.7) 0%, transparent 82%);
}

.dm-aurora {
  position: absolute;
  border-radius: 50%;
  filter: blur(72px);
  opacity: 0.42;
  will-change: transform;
  animation: dm-drift 26s ease-in-out infinite;
}

.dm-aurora-a { width: 440px; height: 440px; left: -6%; top: 6%; background: rgba(59, 130, 246, 0.28); }
.dm-aurora-b { width: 380px; height: 380px; right: -4%; top: 12%; background: rgba(139, 92, 246, 0.24); animation-duration: 32s; animation-delay: -6s; }
.dm-aurora-c { width: 340px; height: 340px; right: 26%; bottom: -10%; background: rgba(34, 211, 238, 0.16); animation-duration: 24s; animation-delay: -11s; }

.block-container {
  padding-top: 1.35rem;
  padding-bottom: 3rem;
  max-width: 1240px;
  position: relative;
  z-index: 1;
}

.dm-hero {
  display: grid;
  grid-template-columns: minmax(0, 1.15fr) minmax(290px, 0.85fr);
  gap: 20px;
  align-items: center;
  margin-bottom: 10px;
}

.dm-hero-copy { position: relative; padding: 12px 0 6px; }

.dm-badge {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  margin: 0 0 18px;
  padding: 6px 14px;
  border-radius: 999px;
  border: 1px solid rgba(56, 224, 255, 0.26);
  background: linear-gradient(120deg, rgba(16, 36, 72, 0.72), rgba(22, 18, 56, 0.58));
  color: var(--cyan-soft);
  font-family: "JetBrains Mono", monospace;
  font-size: 0.71rem;
  font-weight: 500;
  letter-spacing: 0.14em;
  text-transform: uppercase;
  box-shadow: 0 0 24px rgba(56, 224, 255, 0.1), inset 0 1px 0 rgba(255, 255, 255, 0.08);
  backdrop-filter: blur(12px);
}

.dm-badge i {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--cyan);
  box-shadow: 0 0 10px var(--cyan);
  animation: dm-pulse-dot 2.6s ease-in-out infinite;
}

.dm-kicker {
  margin: 0 0 10px;
  color: var(--cyan);
  font-family: "JetBrains Mono", "Outfit", sans-serif;
  font-size: 0.72rem;
  font-weight: 500;
  letter-spacing: 0.16em;
  text-transform: uppercase;
}

.dm-brand {
  margin: 0;
  font-family: "Syne", "Outfit", sans-serif;
  font-weight: 800;
  font-size: clamp(3.1rem, 6.4vw, 5.7rem);
  line-height: 0.92;
  letter-spacing: -0.05em;
  color: #f6f9ff;
  text-shadow: 0 10px 40px rgba(79, 140, 255, 0.18);
}

.dm-brand i {
  font-style: normal;
  background: linear-gradient(120deg, #9cebff 0%, #6ea8ff 52%, #b79eff 100%);
  -webkit-background-clip: text;
  background-clip: text;
  color: transparent;
}

.dm-brand-ai { font-weight: 600; color: rgba(236, 242, 255, 0.86); }

.dm-tagline {
  margin: 20px 0 0;
  max-width: 36rem;
  color: #dae5fa;
  font-family: "Outfit", "Figtree", sans-serif;
  font-size: clamp(1.14rem, 1.9vw, 1.44rem);
  font-weight: 400;
  line-height: 1.42;
  letter-spacing: -0.01em;
}

.dm-support {
  margin: 12px 0 22px;
  max-width: 33rem;
  color: var(--muted);
  font-size: 0.96rem;
  line-height: 1.56;
}

.dm-trust-row { display: flex; flex-wrap: wrap; gap: 10px; margin: 0 0 18px; }

.dm-trust-chip {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 5px 11px;
  border-radius: 999px;
  background: rgba(14, 24, 52, 0.6);
  border: 1px solid rgba(148, 184, 255, 0.14);
  color: var(--ink-soft);
  font-size: 0.78rem;
  font-weight: 500;
  backdrop-filter: blur(10px);
}

.dm-trust-chip b { color: var(--cyan); font-weight: 600; }

/* 3D Neural AI Orb — Multi-axis Orbital Gyroscope */
.dm-orb-stage {
  position: relative;
  height: 396px;
  perspective: 1200px;
  display: grid;
  place-items: center;
  cursor: default;
}

.dm-orb-glow {
  position: absolute;
  width: 330px;
  height: 330px;
  border-radius: 50%;
  background: radial-gradient(circle at 42% 38%, rgba(56, 224, 255, 0.24) 0%, rgba(79, 140, 255, 0.2) 34%, rgba(139, 92, 246, 0.14) 58%, transparent 74%);
  filter: blur(26px);
  animation: dm-halo-pulse 6.4s ease-in-out infinite;
  pointer-events: none;
}

.dm-orb-shadow {
  position: absolute;
  bottom: 22px;
  width: 196px;
  height: 28px;
  border-radius: 50%;
  background: radial-gradient(ellipse, rgba(79, 140, 255, 0.42) 0%, rgba(139, 92, 246, 0.18) 45%, transparent 74%);
  filter: blur(10px);
  animation: dm-shadow-sync 8s ease-in-out infinite;
  pointer-events: none;
}

.dm-orb {
  position: relative;
  width: 300px;
  height: 300px;
  transform-style: preserve-3d;
  animation: dm-float 8s ease-in-out infinite;
  transition: transform 0.6s cubic-bezier(0.22, 1, 0.36, 1);
}

.dm-orb-stage:hover .dm-orb { filter: brightness(1.08); }

.dm-sphere {
  position: absolute;
  inset: 58px;
  border-radius: 50%;
  overflow: hidden;
  transform: translateZ(0);
  background: radial-gradient(circle at 28% 24%, #ffffff 0%, #dcf6ff 9%, #78c8ff 24%, #3d7bff 48%, #222970 74%, #090d24 100%);
  box-shadow:
    inset -22px -26px 46px rgba(4, 6, 20, 0.72),
    inset 12px 14px 32px rgba(130, 224, 255, 0.35),
    0 0 28px rgba(56, 224, 255, 0.42),
    0 0 72px rgba(79, 140, 255, 0.38),
    0 0 120px rgba(139, 92, 246, 0.28);
}

.dm-sphere::before {
  content: "";
  position: absolute;
  width: 58px;
  height: 24px;
  left: 24px;
  top: 22px;
  border-radius: 50%;
  background: radial-gradient(ellipse, rgba(255, 255, 255, 0.92) 0%, rgba(210, 244, 255, 0.28) 65%, transparent 100%);
  filter: blur(1.5px);
  transform: rotate(-28deg);
  z-index: 3;
}

.dm-sphere::after {
  content: "";
  position: absolute;
  inset: 0;
  border-radius: 50%;
  border: 1.5px solid rgba(176, 232, 255, 0.38);
  background: radial-gradient(circle at 74% 80%, rgba(155, 123, 255, 0.42) 0%, transparent 48%);
  z-index: 2;
}

.dm-core {
  position: absolute;
  inset: 22%;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(255, 255, 255, 0.78) 0%, rgba(56, 224, 255, 0.48) 38%, rgba(139, 92, 246, 0.14) 72%, transparent 100%);
  filter: blur(8px);
  mix-blend-mode: screen;
  animation: dm-core-pulse 4.6s ease-in-out infinite;
  z-index: 1;
}

.dm-lattice {
  position: absolute;
  inset: -4px;
  width: calc(100% + 8px);
  height: calc(100% + 8px);
  opacity: 0.46;
  animation: dm-lattice-spin 28s linear infinite;
  z-index: 2;
  pointer-events: none;
}

.dm-ring {
  position: absolute;
  border-radius: 50%;
  transform-style: preserve-3d;
  pointer-events: none;
}

.dm-ring-a {
  inset: 16px;
  border: 1.6px solid rgba(116, 224, 255, 0.72);
  box-shadow: 0 0 18px rgba(56, 224, 255, 0.34), inset 0 0 12px rgba(56, 224, 255, 0.16);
  animation: dm-orbit-a 16s linear infinite;
}

.dm-ring-b {
  inset: 26px;
  border: 1.5px solid rgba(173, 146, 255, 0.74);
  box-shadow: 0 0 18px rgba(155, 123, 255, 0.32), inset 0 0 10px rgba(155, 123, 255, 0.12);
  animation: dm-orbit-b 22s linear infinite;
}

.dm-ring-c {
  inset: 0px;
  border: 1px solid rgba(96, 165, 250, 0.34);
  box-shadow: 0 0 14px rgba(79, 140, 255, 0.18);
  animation: dm-orbit-c 32s linear infinite;
}

.dm-ring-d {
  inset: 40px;
  border: 1.2px dashed rgba(156, 235, 255, 0.42);
  animation: dm-orbit-d 26s linear infinite;
}

.dm-node {
  position: absolute;
  width: 9px;
  height: 9px;
  border-radius: 50%;
  background: #ffffff;
  top: 50%;
  left: -4.5px;
  transform: translateY(-50%);
}

.dm-ring-a .dm-node { box-shadow: 0 0 10px #fff, 0 0 22px var(--cyan), 0 0 34px rgba(56, 224, 255, 0.6); }
.dm-ring-b .dm-node {
  top: -4.5px;
  left: 50%;
  transform: translateX(-50%);
  width: 8px;
  height: 8px;
  background: #efe9ff;
  box-shadow: 0 0 10px #fff, 0 0 20px var(--violet), 0 0 30px rgba(155, 123, 255, 0.55);
}
.dm-ring-c .dm-node {
  top: 50%;
  left: auto;
  right: -4px;
  width: 7px;
  height: 7px;
  background: #dceeff;
  box-shadow: 0 0 8px #fff, 0 0 16px var(--blue-bright);
}

.dm-particle {
  position: absolute;
  width: 4px;
  height: 4px;
  border-radius: 50%;
  background: #dff8ff;
  box-shadow: 0 0 10px var(--cyan);
  opacity: 0.72;
  animation: dm-twinkle 4.8s ease-in-out infinite;
  pointer-events: none;
}

.p1 { top: 14%; left: 20%; width: 5px; height: 5px; }
.p2 { top: 26%; right: 14%; animation-delay: 0.7s; background: #e8e0ff; box-shadow: 0 0 10px var(--violet); }
.p3 { bottom: 20%; left: 16%; animation-delay: 1.3s; }
.p4 { bottom: 28%; right: 20%; width: 5px; height: 5px; animation-delay: 1.9s; background: #c9e2ff; box-shadow: 0 0 12px var(--blue-bright); }
.p5 { top: 50%; left: 7%; animation-delay: 0.4s; }
.p6 { top: 10%; right: 34%; animation-delay: 2.2s; }
.p7 { bottom: 14%; left: 42%; width: 3px; height: 3px; animation-delay: 1.1s; }
.p8 { top: 64%; right: 8%; width: 3px; height: 3px; animation-delay: 2.8s; background: #e8e0ff; box-shadow: 0 0 9px var(--violet); }

/* Dashboard KPI Cards */
.dm-metrics {
  display: grid;
  grid-template-columns: repeat(4, minmax(0, 1fr));
  gap: 16px;
  margin: 10px 0 28px;
  perspective: 1400px;
}

.dm-card {
  position: relative;
  overflow: hidden;
  min-height: 158px;
  padding: 20px 20px 18px;
  border-radius: var(--radius-lg);
  background: var(--glass);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  backdrop-filter: blur(20px) saturate(135%);
  transform-style: preserve-3d;
  transition: transform 0.36s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.32s ease, box-shadow 0.36s ease;
}

.dm-card::before {
  content: "";
  position: absolute;
  width: 170px;
  height: 170px;
  right: -52px;
  top: -64px;
  border-radius: 50%;
  background: radial-gradient(circle, rgba(79, 140, 255, 0.22), transparent 68%);
  pointer-events: none;
}

.dm-card::after {
  content: "";
  position: absolute;
  left: 20px;
  right: 20px;
  top: 0;
  height: 1px;
  background: linear-gradient(90deg, transparent, rgba(156, 224, 255, 0.45), transparent);
  opacity: 0.65;
  pointer-events: none;
}

.dm-card.is-accent-cyan::before { background: radial-gradient(circle, rgba(56, 224, 255, 0.24), transparent 68%); }
.dm-card.is-accent-violet::before { background: radial-gradient(circle, rgba(155, 123, 255, 0.24), transparent 68%); }
.dm-card.is-accent-emerald::before { background: radial-gradient(circle, rgba(95, 245, 207, 0.2), transparent 68%); }
.dm-card.is-accent-amber::before { background: radial-gradient(circle, rgba(255, 209, 128, 0.2), transparent 68%); }
.dm-card.is-accent-rose::before { background: radial-gradient(circle, rgba(255, 142, 166, 0.2), transparent 68%); }

.dm-card:hover {
  transform: translateY(-6px) rotateX(2.5deg) rotateY(-1.5deg);
  border-color: var(--line-strong);
  box-shadow: var(--shadow-hover);
}

.dm-card .dm-kicker { margin: 0 0 18px; }

.dm-index {
  position: absolute;
  right: 16px;
  top: 16px;
  color: rgba(196, 216, 255, 0.3);
  font-family: "JetBrains Mono", monospace;
  font-size: 0.72rem;
  font-weight: 500;
  letter-spacing: 0.1em;
}

.dm-value {
  margin: 0;
  font-family: "Outfit", sans-serif;
  font-size: 2.65rem;
  font-weight: 650;
  letter-spacing: -0.045em;
  line-height: 1.02;
  color: #f8faff;
}

.dm-value.is-text {
  display: inline-flex;
  align-items: center;
  gap: 10px;
  font-size: 1.56rem;
  letter-spacing: -0.03em;
  padding-top: 8px;
}

.dm-value.is-ready { color: var(--emerald); }
.dm-value.is-connected { color: #b8dcff; }
.dm-value.is-missing { color: var(--amber); }
.dm-value.is-bad { color: var(--rose); }

.dm-status-dot { width: 10px; height: 10px; border-radius: 50%; flex-shrink: 0; }
.dm-status-dot.is-ready { background: var(--emerald); box-shadow: 0 0 12px var(--emerald); animation: dm-pulse-dot 2.4s ease-in-out infinite; }
.dm-status-dot.is-connected { background: var(--cyan); box-shadow: 0 0 12px var(--cyan); animation: dm-pulse-dot 2.8s ease-in-out infinite; }
.dm-status-dot.is-missing { background: var(--amber); box-shadow: 0 0 10px rgba(255, 209, 128, 0.7); }
.dm-status-dot.is-bad { background: var(--rose); box-shadow: 0 0 10px rgba(255, 142, 166, 0.7); }

.dm-note { margin: 12px 0 0; color: var(--muted); font-size: 0.87rem; line-height: 1.44; word-break: break-word; }

/* Section Headers */
.dm-section-head { display: flex; align-items: baseline; justify-content: space-between; gap: 12px; margin: 4px 0 6px; }
.dm-section-title { margin: 0; font-family: "Outfit", sans-serif; font-size: 1.32rem; font-weight: 640; letter-spacing: -0.025em; color: #f4f7ff; }
.dm-section-tag {
  font-family: "JetBrains Mono", monospace;
  font-size: 0.68rem;
  letter-spacing: 0.12em;
  text-transform: uppercase;
  color: var(--cyan-soft);
  padding: 3px 9px;
  border-radius: 999px;
  border: 1px solid rgba(56, 224, 255, 0.22);
  background: rgba(12, 26, 52, 0.64);
}
.dm-section-sub { margin: 0 0 14px; color: var(--muted); font-size: 0.9rem; line-height: 1.48; }

/* Sidebar Brand, Pills & Architecture Specs */
.dm-side-mark { font-family: "Syne", "Outfit", sans-serif; font-weight: 800; font-size: 1.38rem; letter-spacing: -0.04em; margin: 0 0 4px; color: #f6f9ff; }
.dm-side-mark span { background: linear-gradient(120deg, #9cebff, #70a8ff, #b79eff); -webkit-background-clip: text; background-clip: text; color: transparent; }
.dm-side-copy { color: var(--muted); font-size: 0.88rem; line-height: 1.48; margin: 0 0 14px; }
.dm-pill-stack { display: flex; flex-direction: column; gap: 8px; margin-bottom: 14px; }

.dm-pill {
  display: inline-flex;
  align-items: center;
  gap: 8px;
  width: fit-content;
  max-width: 100%;
  padding: 7px 12px;
  border-radius: 999px;
  border: 1px solid var(--line);
  background: rgba(12, 20, 42, 0.72);
  color: var(--ink);
  font-size: 0.81rem;
  font-weight: 500;
  backdrop-filter: blur(10px);
}

.dm-pill i { width: 8px; height: 8px; border-radius: 50%; background: #8b98b3; display: inline-block; flex-shrink: 0; }
.dm-pill.is-ready i, .dm-pill.is-connected i { background: var(--emerald); box-shadow: 0 0 10px var(--emerald); }
.dm-pill.is-missing i { background: var(--amber); box-shadow: 0 0 8px rgba(255, 209, 128, 0.6); }
.dm-pill.is-bad i { background: var(--rose); box-shadow: 0 0 8px rgba(255, 142, 166, 0.6); }

.dm-spec-grid {
  display: flex;
  flex-direction: column;
  gap: 7px;
  margin: 10px 0 14px;
  padding: 12px;
  border-radius: var(--radius-md);
  background: rgba(11, 19, 40, 0.66);
  border: 1px solid var(--line);
}

.dm-spec-row { display: flex; justify-content: space-between; align-items: center; gap: 10px; font-size: 0.79rem; }
.dm-spec-label { color: var(--muted); }
.dm-spec-val { font-family: "JetBrains Mono", monospace; font-size: 0.74rem; color: var(--ink-soft); text-align: right; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }

/* Document Vault Cards (Ready for Stage 2) */
.dm-doc-card { display: flex; align-items: center; gap: 14px; padding: 2px 0; }
.dm-doc-icon {
  width: 42px;
  height: 46px;
  flex-shrink: 0;
  border-radius: 11px;
  display: grid;
  place-items: center;
  font-family: "JetBrains Mono", monospace;
  font-size: 0.65rem;
  font-weight: 600;
  letter-spacing: 0.06em;
  color: var(--cyan-soft);
  background: linear-gradient(155deg, rgba(56, 224, 255, 0.16), rgba(79, 140, 255, 0.14));
  border: 1px solid rgba(56, 224, 255, 0.28);
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.1);
}
.dm-doc-body { min-width: 0; flex: 1; }
.dm-doc-name { margin: 0; color: #f3f7ff; font-family: "Outfit", sans-serif; font-size: 0.98rem; font-weight: 560; overflow: hidden; text-overflow: ellipsis; white-space: nowrap; }
.dm-doc-meta { display: flex; flex-wrap: wrap; align-items: center; gap: 8px; margin-top: 4px; color: var(--muted); font-size: 0.8rem; }
.dm-status-chip {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 2px 8px;
  border-radius: 999px;
  font-family: "JetBrains Mono", monospace;
  font-size: 0.67rem;
  font-weight: 500;
  color: var(--emerald);
  background: rgba(95, 245, 207, 0.1);
  border: 1px solid rgba(95, 245, 207, 0.26);
}
.dm-share-bar { margin-top: 8px; width: 100%; height: 4px; border-radius: 999px; background: rgba(148, 184, 255, 0.12); overflow: hidden; }
.dm-share-bar > span { display: block; height: 100%; border-radius: 999px; background: linear-gradient(90deg, var(--blue), var(--cyan), var(--violet)); }

/* AI Chat Response, Citations & Audit Cards (Ready for Stage 2) */
.dm-msg-user {
  padding: 13px 16px;
  border-radius: 16px 16px 4px 16px;
  background: linear-gradient(135deg, rgba(47, 107, 255, 0.24), rgba(114, 92, 255, 0.2));
  border: 1px solid rgba(112, 168, 255, 0.28);
  color: #f4f7ff;
  font-size: 0.96rem;
  line-height: 1.52;
  margin-bottom: 10px;
}

.dm-msg-ai {
  padding: 16px 18px;
  border-radius: 18px;
  background: var(--glass-elevated);
  border: 1px solid var(--line);
  box-shadow: var(--shadow-card);
  backdrop-filter: blur(18px);
  color: var(--ink);
  line-height: 1.62;
  margin-bottom: 10px;
}

.dm-ai-head { display: flex; align-items: center; justify-content: space-between; gap: 10px; margin-bottom: 10px; }

.dm-grounded-badge {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 3px 10px;
  border-radius: 999px;
  font-family: "JetBrains Mono", monospace;
  font-size: 0.68rem;
  font-weight: 500;
  letter-spacing: 0.06em;
  text-transform: uppercase;
  color: var(--emerald);
  background: rgba(95, 245, 207, 0.1);
  border: 1px solid rgba(95, 245, 207, 0.28);
}

.dm-cite-pill {
  display: inline-block;
  padding: 1px 7px;
  margin: 0 2px;
  border-radius: 999px;
  font-family: "JetBrains Mono", monospace;
  font-size: 0.72rem;
  font-weight: 600;
  color: var(--cyan-soft);
  background: rgba(56, 224, 255, 0.14);
  border: 1px solid rgba(56, 224, 255, 0.34);
  vertical-align: middle;
}

.dm-audit-footer {
  margin-top: 12px;
  padding-top: 10px;
  border-top: 1px solid rgba(148, 184, 255, 0.12);
  color: var(--muted);
  font-family: "JetBrains Mono", monospace;
  font-size: 0.71rem;
  display: flex;
  flex-wrap: wrap;
  gap: 12px;
}

.dm-evidence-quote {
  margin-top: 8px;
  padding: 11px 14px;
  border-radius: 12px;
  border-left: 2px solid var(--cyan);
  background: rgba(5, 10, 24, 0.56);
  color: var(--ink-soft);
  font-size: 0.88rem;
  line-height: 1.56;
}

.dm-unsupported {
  padding: 15px 18px;
  border-radius: 16px;
  background: linear-gradient(145deg, rgba(255, 196, 112, 0.09), rgba(139, 92, 246, 0.08));
  border: 1px solid rgba(255, 205, 132, 0.34);
  color: #ffe8c8;
  line-height: 1.54;
  box-shadow: inset 0 1px 0 rgba(255, 255, 255, 0.06);
}

.dm-error-card {
  padding: 14px 16px;
  border-radius: 16px;
  background: rgba(255, 112, 146, 0.09);
  border: 1px solid rgba(255, 142, 166, 0.34);
  color: #ffd5de;
  line-height: 1.5;
}

.dm-empty-state {
  padding: 24px 20px;
  border-radius: var(--radius-md);
  border: 1px dashed rgba(148, 184, 255, 0.24);
  background: rgba(9, 15, 34, 0.45);
  text-align: center;
  color: var(--muted);
  font-size: 0.9rem;
  line-height: 1.5;
}

.dm-thinking {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 14px 16px;
  border-radius: 16px;
  background: linear-gradient(90deg, rgba(16, 28, 58, 0.72), rgba(44, 68, 128, 0.42), rgba(16, 28, 58, 0.72));
  background-size: 220% 100%;
  border: 1px solid rgba(112, 168, 255, 0.28);
  color: var(--ink-soft);
  font-size: 0.88rem;
  animation: dm-shimmer 2.1s linear infinite;
}

.dm-thinking-dots { display: inline-flex; gap: 5px; }
.dm-thinking-dots span {
  width: 7px;
  height: 7px;
  border-radius: 50%;
  background: var(--cyan);
  box-shadow: 0 0 10px var(--cyan);
  animation: dm-bounce 1.2s ease-in-out infinite;
}
.dm-thinking-dots span:nth-child(2) { animation-delay: 0.16s; background: var(--blue-bright); box-shadow: 0 0 10px var(--blue-bright); }
.dm-thinking-dots span:nth-child(3) { animation-delay: 0.32s; background: var(--violet); box-shadow: 0 0 10px var(--violet); }

/* Streamlit Native Widget Refinements */
[data-testid="stVerticalBlockBorderWrapper"] {
  background: var(--glass);
  border: 1px solid var(--line) !important;
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-card);
  backdrop-filter: blur(16px);
  transition: border-color 0.28s ease, box-shadow 0.28s ease;
}

[data-testid="stVerticalBlockBorderWrapper"]:hover { border-color: rgba(148, 184, 255, 0.28) !important; }

button[data-testid="stBaseButton-primary"] {
  border: 1px solid rgba(170, 210, 255, 0.28);
  border-radius: 999px;
  background: linear-gradient(115deg, #2563eb 0%, #4f6cff 48%, #7c5cff 100%);
  color: #ffffff;
  font-family: "Outfit", sans-serif;
  font-weight: 600;
  letter-spacing: 0.015em;
  box-shadow: 0 10px 28px rgba(59, 108, 255, 0.38), inset 0 1px 0 rgba(255, 255, 255, 0.24);
  transition: transform 0.22s ease, box-shadow 0.22s ease, filter 0.22s ease;
}

button[data-testid="stBaseButton-primary"]:hover {
  transform: translateY(-2px);
  filter: brightness(1.09);
  box-shadow: 0 14px 34px rgba(59, 130, 246, 0.48), 0 0 22px rgba(56, 224, 255, 0.24);
}

button[data-testid="stBaseButton-secondary"] {
  border-radius: 999px;
  border: 1px solid rgba(148, 184, 255, 0.2);
  background: rgba(13, 22, 46, 0.68);
  color: var(--ink-soft);
  font-family: "Figtree", sans-serif;
  font-weight: 500;
  transition: border-color 0.22s ease, background 0.22s ease, transform 0.2s ease, color 0.22s ease;
}

button[data-testid="stBaseButton-secondary"]:hover {
  border-color: rgba(56, 224, 255, 0.46);
  background: rgba(20, 34, 68, 0.88);
  color: #f6f9ff;
  transform: translateY(-1px);
}

[data-testid="stTextArea"] textarea {
  border-radius: var(--radius-md);
  border: 1px solid rgba(148, 184, 255, 0.22);
  background: rgba(6, 11, 26, 0.78);
  color: #f4f7ff;
  font-size: 0.99rem;
  line-height: 1.54;
  padding: 14px 16px;
  transition: border-color 0.24s ease, box-shadow 0.24s ease;
}

[data-testid="stTextArea"] textarea:focus {
  border-color: rgba(56, 224, 255, 0.62);
  box-shadow: 0 0 0 3px rgba(56, 224, 255, 0.14);
}

[data-testid="stFileUploader"] section {
  border-radius: var(--radius-md);
  border: 1.5px dashed rgba(112, 168, 255, 0.34);
  background: linear-gradient(155deg, rgba(14, 24, 52, 0.54), rgba(8, 14, 30, 0.64));
  transition: border-color 0.25s ease, box-shadow 0.25s ease, background 0.25s ease;
}

[data-testid="stFileUploader"] section:hover {
  border-color: rgba(56, 224, 255, 0.64);
  box-shadow: 0 0 26px rgba(56, 224, 255, 0.14);
  background: linear-gradient(155deg, rgba(18, 32, 68, 0.66), rgba(10, 18, 38, 0.72));
}

[data-testid="stProgress"] > div > div > div > div {
  background: linear-gradient(90deg, var(--blue), var(--cyan), var(--violet));
  border-radius: 999px;
}

[data-testid="stExpander"] details {
  border-radius: var(--radius-sm);
  border: 1px solid var(--line);
  background: rgba(9, 16, 36, 0.58);
  backdrop-filter: blur(12px);
}

[data-testid="stExpander"] summary { color: var(--ink-soft); font-weight: 500; }
[data-testid="stChatMessage"] { background: transparent; padding: 0.4rem 0; }
[data-testid="stAlert"] { border-radius: 14px; backdrop-filter: blur(12px); }

/* Keyframes — Independent 3D Axes */
@keyframes dm-float {
  0%, 100% { transform: translateY(0) rotateX(0deg) rotateY(0deg); }
  50% { transform: translateY(-13px) rotateX(4deg) rotateY(-4deg); }
}
@keyframes dm-shadow-sync {
  0%, 100% { transform: scale(1); opacity: 0.72; }
  50% { transform: scale(0.84); opacity: 0.42; }
}
@keyframes dm-halo-pulse {
  0%, 100% { transform: scale(1); opacity: 0.78; }
  50% { transform: scale(1.08); opacity: 1; }
}
@keyframes dm-core-pulse {
  0%, 100% { transform: scale(0.92); opacity: 0.68; }
  50% { transform: scale(1.12); opacity: 1; }
}
@keyframes dm-lattice-spin {
  from { transform: rotate(0deg); }
  to { transform: rotate(360deg); }
}
@keyframes dm-orbit-a {
  from { transform: rotateX(74deg) rotateY(14deg) rotateZ(0deg); }
  to { transform: rotateX(74deg) rotateY(14deg) rotateZ(360deg); }
}
@keyframes dm-orbit-b {
  from { transform: rotateX(58deg) rotateY(-54deg) rotateZ(360deg); }
  to { transform: rotateX(58deg) rotateY(-54deg) rotateZ(0deg); }
}
@keyframes dm-orbit-c {
  from { transform: rotateX(81deg) rotateY(32deg) rotateZ(0deg); }
  to { transform: rotateX(81deg) rotateY(32deg) rotateZ(360deg); }
}
@keyframes dm-orbit-d {
  from { transform: rotateX(34deg) rotateY(68deg) rotateZ(360deg); }
  to { transform: rotateX(34deg) rotateY(68deg) rotateZ(0deg); }
}
@keyframes dm-twinkle {
  0%, 100% { opacity: 0.22; transform: translateY(0) scale(0.85); }
  50% { opacity: 0.96; transform: translateY(-7px) scale(1.2); }
}
@keyframes dm-drift {
  0%, 100% { transform: translate3d(0, 0, 0); }
  50% { transform: translate3d(20px, -24px, 0); }
}
@keyframes dm-pulse-dot {
  0%, 100% { opacity: 1; transform: scale(1); }
  50% { opacity: 0.58; transform: scale(0.82); }
}
@keyframes dm-shimmer {
  0% { background-position: 100% 0; }
  100% { background-position: -100% 0; }
}
@keyframes dm-bounce {
  0%, 80%, 100% { transform: translateY(0); opacity: 0.55; }
  40% { transform: translateY(-5px); opacity: 1; }
}

/* Responsive Breakpoints */
@media (max-width: 1080px) {
  .dm-metrics { grid-template-columns: repeat(2, minmax(0, 1fr)); }
  .dm-orb-stage { height: 340px; }
  .dm-orb { width: 264px; height: 264px; }
  .dm-sphere { inset: 50px; }
}
@media (max-width: 820px) {
  .dm-hero { grid-template-columns: 1fr; }
  .dm-orb-stage { height: 290px; }
  .dm-orb { width: 240px; height: 240px; }
  .dm-sphere { inset: 46px; }
}
@media (max-width: 640px) {
  .dm-metrics { grid-template-columns: 1fr; gap: 12px; }
  .dm-brand { font-size: 2.85rem; }
  .dm-tagline { font-size: 1.06rem; }
  .block-container { padding-left: 0.9rem; padding-right: 0.9rem; }
}

/* Accessibility — Reduced Motion */
@media (prefers-reduced-motion: reduce) {
  *, *::before, *::after {
    animation-duration: 0.001ms !important;
    animation-iteration-count: 1 !important;
    transition-duration: 0.001ms !important;
    scroll-behavior: auto !important;
  }
  .dm-card:hover { transform: none; }
}
</style>
"""

HERO_COPY = """
<div class="dm-hero-copy">
  <div class="dm-badge"><i></i>Enterprise RAG · Live Grounding</div>
  <h1 class="dm-brand">DOCU<i>MIND</i> <span class="dm-brand-ai">AI</span></h1>
  <p class="dm-tagline">Your organization's knowledge, one intelligent conversation away.</p>
  <p class="dm-support">Upload text-based PDFs, run semantic retrieval across your private vector store, and get concise answers verified with page-level citations.</p>
  <div class="dm-trust-row">
    <span class="dm-trust-chip"><b>◈</b> ChromaDB Vectors</span>
    <span class="dm-trust-chip"><b>◈</b> Local Ollama LLM</span>
    <span class="dm-trust-chip"><b>◈</b> Strict [S#] Citations</span>
  </div>
</div>
"""

ORB = (
    '<div class="dm-orb-stage" aria-hidden="true">'
    '<div class="dm-orb-glow"></div>'
    '<div class="dm-orb-shadow"></div>'
    '<div class="dm-orb">'
    '<span class="dm-ring dm-ring-c"><i class="dm-node"></i></span>'
    '<span class="dm-ring dm-ring-a"><i class="dm-node"></i></span>'
    '<span class="dm-ring dm-ring-b"><i class="dm-node"></i></span>'
    '<span class="dm-ring dm-ring-d"></span>'
    '<span class="dm-sphere">'
    '<span class="dm-core"></span>'
    '<svg class="dm-lattice" viewBox="0 0 200 200" fill="none" xmlns="http://www.w3.org/2000/svg">'
    '<ellipse cx="100" cy="100" rx="88" ry="30" stroke="rgba(180,235,255,0.45)" stroke-width="0.9"/>'
    '<ellipse cx="100" cy="100" rx="88" ry="62" stroke="rgba(160,210,255,0.32)" stroke-width="0.8"/>'
    '<ellipse cx="100" cy="100" rx="34" ry="88" stroke="rgba(180,235,255,0.42)" stroke-width="0.9"/>'
    '<ellipse cx="100" cy="100" rx="64" ry="88" stroke="rgba(192,166,255,0.34)" stroke-width="0.8"/>'
    '<line x1="12" y1="100" x2="188" y2="100" stroke="rgba(156,235,255,0.28)" stroke-width="0.8"/>'
    '<circle cx="64" cy="70" r="2.6" fill="#d9f6ff"/>'
    '<circle cx="136" cy="82" r="2.4" fill="#d9f6ff"/>'
    '<circle cx="96" cy="134" r="2.5" fill="#e6dcff"/>'
    '<circle cx="128" cy="126" r="2" fill="#9cebff"/>'
    '<line x1="64" y1="70" x2="136" y2="82" stroke="rgba(190,238,255,0.45)" stroke-width="0.7"/>'
    '<line x1="64" y1="70" x2="96" y2="134" stroke="rgba(190,238,255,0.35)" stroke-width="0.7"/>'
    '<line x1="136" y1="82" x2="128" y2="126" stroke="rgba(190,170,255,0.42)" stroke-width="0.7"/>'
    '</svg>'
    '</span>'
    '</div>'
    '<i class="dm-particle p1"></i>'
    '<i class="dm-particle p2"></i>'
    '<i class="dm-particle p3"></i>'
    '<i class="dm-particle p4"></i>'
    '<i class="dm-particle p5"></i>'
    '<i class="dm-particle p6"></i>'
    '<i class="dm-particle p7"></i>'
    '<i class="dm-particle p8"></i>'
    '</div>'
)

BACKDROP = (
    '<div class="dm-backdrop" aria-hidden="true">'
    '<span class="dm-grid"></span>'
    '<span class="dm-aurora dm-aurora-a"></span>'
    '<span class="dm-aurora dm-aurora-b"></span>'
    '<span class="dm-aurora dm-aurora-c"></span>'
    '</div>'
)
