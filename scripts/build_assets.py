#!/usr/bin/env python3
"""Builds the animated SVGs used by the profile README.

No dependencies. Edit the CONTENT block, then run:

    python3 scripts/build_assets.py

Everything is written into assets/. The SVGs use only inline CSS and SMIL, no
scripts, fonts or external files, so they render inside a GitHub README.
Motion is switched off for visitors who ask their system for reduced motion.
"""
import html
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets")

# ----------------------------------------------------------------- CONTENT --
NAME = "Rishav Kumar"
ROLE = "AI software engineer, exploring quantum computing"
OUTCOMES = [  # keep each under ~40 characters
    "LLM agents that run real terminals",
    "fine-tuning vision-language models",
    "semantic change detection research",
    "learning quantum circuits with Qiskit",
    "B.Tech CSE, Galgotias University, 2027",
]
MOTTO = "Turn data into decisions, and questions into qubits."

PROJECTS = [  # lines: up to 3; keep the first two under ~40 characters (they sit beside the drawing)
    dict(slug="docvlm-robust", title="DocVLM-Robust", glyph="doc",
         lines=["Fine-tunes Qwen2-VL with QLoRA for",
                "document VQA, then measures how accuracy",
                "holds up under 8 kinds of image corruption."],
         tags=["PyTorch", "Transformers", "PEFT"]),
    dict(slug="second-change-detection", title="SECOND change detection", glyph="change",
         lines=["Finds where land changed in aerial",
                "image pairs, and from what to what.",
                "Bi-SRNet-DF lifts SeK from 13.92 to 21.00."],
         tags=["PyTorch", "ResNet-34", "Remote sensing"]),
    dict(slug="competeai", title="CompeteAI", glyph="bars",
         lines=["Paste an Amazon product URL and get the",
                "reviews scored, summarized and compared",
                "head to head by an LLM pipeline."],
         tags=["FastAPI", "React", "Live demo"]),
    dict(slug="aievollve-cli", title="AiEvollve CLI", glyph="term",
         lines=["A coding agent for the terminal: it plans",
                "the task, runs the commands, reads the",
                "errors and retries on its own."],
         tags=["Python", "LLM agents", "CLI"]),
    dict(slug="healthcare-analytics", title="Healthcare Analytics", glyph="pulse",
         lines=["Interactive dashboard over 50,000",
                "synthetic patient records, with a Random",
                "Forest that predicts disease and risk level."],
         tags=["Streamlit", "Plotly", "scikit-learn"]),
    dict(slug="portfolio", title="Portfolio site", glyph="site",
         lines=["Experience, projects and a résumé you",
                "can explore as an interactive terminal.",
                "Built with Next.js and Three.js."],
         tags=["Next.js", "TypeScript", "Three.js"]),
]

# ------------------------------------------------------------------ TOKENS --
BG = "#0d1117"       # GitHub's dark canvas
PANEL = "#0f1823"
PANEL2 = "#122733"
LINE = "#24404f"
BORDER = "#263a4a"
CYAN = "#00b4d8"
MINT = "#00f5d4"
BLUE = "#0466c8"
HI = "#f0f6fc"
BODY = "#c0ccd8"
MUTE = "#8b9bb0"

SANS = '-apple-system,BlinkMacSystemFont,"Segoe UI","Noto Sans",Helvetica,Arial,sans-serif'
SERIF = '"Times New Roman",Times,"Liberation Serif","Nimbus Roman",serif'
MONO = 'ui-monospace,SFMono-Regular,"SF Mono",Menlo,Consolas,"Liberation Mono",monospace'

BASE_CSS = f"""
.sans{{font-family:{SANS}}}
.mth{{font-family:{SERIF}}}
.mi{{font-family:{SERIF};font-style:italic}}
.mono{{font-family:{MONO}}}
.still{{display:none}}
"""
REDUCED = "@media (prefers-reduced-motion:reduce){*{animation:none!important}.motion{display:none}.still{display:inline}%s}"


def esc(s):
    return html.escape(str(s), quote=True)


def n(x):
    return ("%.2f" % x).rstrip("0").rstrip(".")


def ket(x, y, label, fs, color, lw=None, italic=False):
    """Dirac ket |label> with drawn brackets, so no font needs U+27E9.

    Returns (svg, advance width)."""
    lw = 0.5 * fs * len(label) if lw is None else lw
    sw = max(1.2, fs * 0.065)
    top, bot = y - 0.74 * fs, y + 0.2 * fs
    x0 = x + sw
    tx = x0 + 0.2 * fs
    c0 = tx + lw + 0.14 * fs
    c1 = c0 + 0.26 * fs
    mid = (top + bot) / 2
    cls = "mi" if italic else "mth"
    svg = (
        f'<path d="M{n(x0)},{n(top)}V{n(bot)}M{n(c0)},{n(top)}L{n(c1)},{n(mid)}L{n(c0)},{n(bot)}" '
        f'fill="none" stroke="{color}" stroke-width="{n(sw)}" stroke-linecap="round" stroke-linejoin="round"/>'
        f'<text x="{n(tx)}" y="{n(y)}" class="{cls}" font-size="{n(fs)}" fill="{color}" '
        f'textLength="{n(lw)}" lengthAdjust="spacingAndGlyphs">{esc(label)}</text>'
    )
    return svg, (c1 + sw) - x


def write(name, svg):
    path = os.path.join(OUT, name)
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(svg.strip() + "\n")
    print(f"{name:42s} {len(svg.encode()) / 1024:5.1f} KB")


# -------------------------------------------------------------------- HERO --
def hero():
    W, H = 1000, 320
    CX, CY, R = 846, 162, 88
    SE = 0.27                      # sine of the camera's elevation
    CE = math.sqrt(1 - SE * SE)
    Y0, Y1 = 44, 280               # the two circuit wires
    XH, XC = 598, 676              # Hadamard and CNOT positions
    X_START, TRAVEL, PERIOD = 46, 954, 6.4
    STEP = 3.4                     # seconds each outcome stays on screen
    TOTAL = STEP * len(OUTCOMES)

    def proj(v):
        x, y, z = v
        return CX + R * x, CY - R * z * CE + R * y * SE

    def unit(theta, phi):
        t, p = math.radians(theta), math.radians(phi)
        return (math.sin(t) * math.cos(p), math.sin(t) * math.sin(p), math.cos(t))

    def slerp(a, b, u):
        dot = max(-1.0, min(1.0, sum(i * j for i, j in zip(a, b))))
        om = math.acos(dot)
        if om < 1e-6:
            return a
        s = math.sin(om)
        ka, kb = math.sin((1 - u) * om) / s, math.sin(u * om) / s
        return tuple(ka * i + kb * j for i, j in zip(a, b))

    # One orientation of the state vector per outcome: (polar, azimuth) in degrees.
    orient = [(38, 300), (72, 205), (118, 330), (52, 110), (96, 250)]
    orient = (orient * (len(OUTCOMES) // len(orient) + 1))[: len(OUTCOMES)]
    SNAP, SNAP_N, HOLD_N = 0.6, 12, 14
    samples = []                   # (time, x, y)
    for i, (th, ph) in enumerate(orient):
        prev = unit(*orient[i - 1])
        cur = unit(th, ph)
        t0 = i * STEP
        for k in range(SNAP_N):
            u = k / SNAP_N
            e = u * u * (3 - 2 * u)
            samples.append((t0 + u * SNAP, *proj(slerp(prev, cur, e))))
        for k in range(HOLD_N):
            u = k / HOLD_N
            wob = unit(th + 3 * math.sin(4 * math.pi * u), ph + 8 * math.sin(2 * math.pi * u))
            samples.append((t0 + SNAP + u * (STEP - SNAP), *proj(wob)))
    samples.append((TOTAL, samples[0][1], samples[0][2]))
    key_times = ";".join(("%.4f" % (t / TOTAL)).rstrip("0").rstrip(".") or "0" for t, _, _ in samples)
    xs = ";".join(n(x) for _, x, _ in samples)
    ys = ";".join(n(y) for _, _, y in samples)
    xy = ";".join(f"{n(x)},{n(y)}" for _, x, y in samples)
    sx, sy = proj(unit(*orient[0]))
    smil = f'dur="{n(TOTAL)}s" repeatCount="indefinite" calcMode="linear" keyTimes="{key_times}"'

    def flash_delay(x, offset=0.0):
        t = ((x - X_START) / TRAVEL * PERIOD + offset) % (PERIOD / 2)
        return n(t - PERIOD / 2)

    psi, psi_w = ket(64, 236, "ψ", 23, MINT, lw=14, italic=True)
    k0, _ = ket(CX - 12, CY - R - 9, "0", 15, "#6f8ea3")
    k1, _ = ket(CX - 12, CY + R + 20, "1", 15, "#6f8ea3")
    ax = 64 + psi_w + 10           # arrow after the ket
    out_x = ax + 44

    out_css = "".join(f".o{i + 1}{{animation-delay:{n(i * STEP)}s}}" for i in range(len(OUTCOMES)))
    pct = 100 / len(OUTCOMES)
    css = BASE_CSS + f"""
.name{{font-family:{SANS};font-weight:700;font-size:66px;fill:{HI};letter-spacing:-1.2px}}
.role{{font-family:{SANS};font-size:21px;fill:{MUTE}}}
.out{{font-family:{SANS};font-weight:500;font-size:20px;fill:#e6edf3;opacity:0;animation:out {n(TOTAL)}s linear infinite}}
{out_css}
@keyframes out{{0%{{opacity:0;transform:translateY(5px)}}{n(pct * .16)}%{{opacity:1;transform:translateY(0)}}{n(pct * .9)}%{{opacity:1;transform:translateY(0)}}{n(pct)}%{{opacity:0;transform:translateY(-5px)}}100%{{opacity:0;transform:translateY(-5px)}}}}
.ph{{animation:run {PERIOD}s linear infinite}}
@keyframes run{{0%{{transform:translateX(0);opacity:0}}5%{{opacity:1}}94%{{opacity:1}}100%{{transform:translateX({TRAVEL}px);opacity:0}}}}
.fl{{opacity:0;animation:fl {PERIOD / 2}s linear infinite}}
@keyframes fl{{0%{{opacity:0}}5%{{opacity:1}}30%{{opacity:0}}100%{{opacity:0}}}}
.mer{{transform-origin:{CX}px {CY}px;animation:mer 7s linear infinite}}
.m2{{animation-delay:-3.5s}}
@keyframes mer{{0%{{transform:scaleX(1);animation-timing-function:cubic-bezier(.12,0,.39,0)}}50%{{transform:scaleX(.002);animation-timing-function:cubic-bezier(.61,1,.88,1)}}100%{{transform:scaleX(1)}}}}
.pulse{{transform-origin:{CX}px {CY}px;opacity:0;animation:pulse {STEP}s ease-out infinite}}
@keyframes pulse{{0%{{opacity:.8;transform:scale(1)}}30%{{opacity:0;transform:scale(1.2)}}100%{{opacity:0;transform:scale(1.2)}}}}
""" + REDUCED % ".o1{opacity:1}.ph{opacity:0}"

    outs = "".join(
        f'<text x="{n(out_x)}" y="236" class="out o{i + 1}">{esc(o)}</text>' for i, o in enumerate(OUTCOMES)
    )

    def photon(y, delay):
        return (f'<g class="ph" style="animation-delay:{n(delay)}s">'
                f'<circle cx="{X_START}" cy="{y}" r="10" fill="url(#halo)"/>'
                f'<circle cx="{X_START}" cy="{y}" r="2.6" fill="{MINT}"/></g>')

    eq_ry = R * SE
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ht hd">
<title id="ht">{esc(NAME)}: {esc(ROLE)}</title>
<desc id="hd">Banner with a two-qubit circuit running behind the name and a Bloch sphere whose state vector settles on a new direction as each line of work appears: {esc("; ".join(OUTCOMES))}.</desc>
<style>{css}</style>
<defs>
<clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset=".55" stop-color="#0e1a22"/><stop offset="1" stop-color="#13333e"/></linearGradient>
<radialGradient id="glow" cx="{CX}" cy="{CY}" r="230" gradientUnits="userSpaceOnUse"><stop offset="0" stop-color="{CYAN}" stop-opacity=".26"/><stop offset="1" stop-color="{CYAN}" stop-opacity="0"/></radialGradient>
<radialGradient id="ball" cx=".36" cy=".3" r=".8"><stop offset="0" stop-color="#1e5566"/><stop offset=".55" stop-color="#0f2a36"/><stop offset="1" stop-color="#0a1820"/></radialGradient>
<linearGradient id="rim" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{CYAN}"/><stop offset="1" stop-color="{MINT}"/></linearGradient>
<radialGradient id="halo"><stop offset="0" stop-color="{MINT}" stop-opacity=".75"/><stop offset="1" stop-color="{MINT}" stop-opacity="0"/></radialGradient>
<pattern id="lat" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="2" cy="2" r="1" fill="#1c2e3b"/></pattern>
</defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#bg)"/>
<rect width="{W}" height="{H}" fill="url(#lat)"/>
<rect width="{W}" height="{H}" fill="url(#glow)"/>

<g stroke="{LINE}" stroke-width="1.5" fill="none">
<path d="M{X_START},{Y0}H{W}M{X_START},{Y1}H{W}"/>
<path d="M{XC},{Y0}V{Y1 - 13}"/>
</g>
<text x="20" y="{Y0 + 5}" class="mi" font-size="17" fill="#6f8ea3">q<tspan dy="4" font-size="11" font-style="normal">0</tspan></text>
<text x="20" y="{Y1 + 5}" class="mi" font-size="17" fill="#6f8ea3">q<tspan dy="4" font-size="11" font-style="normal">1</tspan></text>

{photon(Y0, 0)}{photon(Y0, -PERIOD / 2)}{photon(Y1, -PERIOD / 4)}{photon(Y1, -PERIOD * 3 / 4)}

<rect x="{XH - 18}" y="{Y0 - 18}" width="36" height="36" rx="7" fill="{BG}" stroke="{CYAN}" stroke-width="1.5"/>
<rect class="fl" style="animation-delay:{flash_delay(XH)}s" x="{XH - 18}" y="{Y0 - 18}" width="36" height="36" rx="7" fill="{MINT}" fill-opacity=".22" stroke="{MINT}" stroke-width="2"/>
<text x="{XH}" y="{Y0 + 7}" text-anchor="middle" class="mth" font-size="21" fill="{HI}">H</text>
<circle cx="{XC}" cy="{Y0}" r="5.5" fill="{CYAN}"/>
<circle cx="{XC}" cy="{Y1}" r="13" fill="{BG}" stroke="{CYAN}" stroke-width="1.5"/>
<path d="M{XC - 13},{Y1}H{XC + 13}M{XC},{Y1 - 13}V{Y1 + 13}" stroke="{CYAN}" stroke-width="1.5"/>
<g class="fl" style="animation-delay:{flash_delay(XC)}s"><circle cx="{XC}" cy="{Y0}" r="9" fill="{MINT}" fill-opacity=".35"/><path d="M{XC},{Y0}V{Y1 - 13}" stroke="{MINT}" stroke-width="2"/><circle cx="{XC}" cy="{Y1}" r="13" fill="{MINT}" fill-opacity=".2" stroke="{MINT}" stroke-width="2"/></g>

<text x="64" y="150" class="name">{esc(NAME)}</text>
<text x="66" y="188" class="role">{esc(ROLE)}</text>
{psi}
<path d="M{n(ax)},229H{n(ax + 26)}m-7,-5l7,5l-7,5" fill="none" stroke="{MINT}" stroke-width="1.6" stroke-linecap="round" stroke-linejoin="round"/>
{outs}

<circle class="pulse" cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="{MINT}" stroke-width="2"/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="url(#ball)" fill-opacity=".92"/>
<path d="M{CX - R},{CY}A{R},{n(eq_ry)} 0 0 1 {CX + R},{CY}" fill="none" stroke="#2f5c6e" stroke-width="1.2" stroke-dasharray="3 5"/>
<path d="M{CX},{n(CY - R * CE)}V{n(CY + R * CE)}" stroke="#2f5c6e" stroke-width="1.2" stroke-dasharray="3 5"/>
<g fill="none" stroke="#2c6a7f" stroke-width="1.1">
<circle class="mer" cx="{CX}" cy="{CY}" r="{R}" vector-effect="non-scaling-stroke"/>
<circle class="mer m2" cx="{CX}" cy="{CY}" r="{R}" vector-effect="non-scaling-stroke"/>
</g>
<path d="M{CX - R},{CY}A{R},{n(eq_ry)} 0 0 0 {CX + R},{CY}" fill="none" stroke="#4b93aa" stroke-width="1.4"/>
<circle cx="{CX}" cy="{CY}" r="{R}" fill="none" stroke="url(#rim)" stroke-width="1.8"/>
<circle cx="{CX}" cy="{n(CY - R * CE)}" r="2.4" fill="#6f8ea3"/><circle cx="{CX}" cy="{n(CY + R * CE)}" r="2.4" fill="#6f8ea3"/>
{k0}{k1}

<g class="motion">
<line x1="{CX}" y1="{CY}" x2="{n(sx)}" y2="{n(sy)}" stroke="{MINT}" stroke-width="2.4" stroke-linecap="round">
<animate attributeName="x2" values="{xs}" {smil}/><animate attributeName="y2" values="{ys}" {smil}/></line>
<g><circle r="13" fill="url(#halo)"/><circle r="4.6" fill="{MINT}"/>
<animateTransform attributeName="transform" type="translate" values="{xy}" {smil}/></g>
</g>
<g class="still">
<line x1="{CX}" y1="{CY}" x2="{n(sx)}" y2="{n(sy)}" stroke="{MINT}" stroke-width="2.4" stroke-linecap="round"/>
<circle cx="{n(sx)}" cy="{n(sy)}" r="13" fill="url(#halo)"/><circle cx="{n(sx)}" cy="{n(sy)}" r="4.6" fill="{MINT}"/>
</g>
<circle cx="{CX}" cy="{CY}" r="3" fill="{HI}"/>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="17.25" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
</svg>"""
    write("hero.svg", svg)


# -------------------------------------------------------------- BELL STATE --
def kf(name, pts, prop="opacity", fmt="{}"):
    """Keyframes from [(percent, value), ...]."""
    body = "".join(f"{n(p)}%{{{prop}:{fmt.format(v)}}}" for p, v in pts)
    return f"@keyframes {name}{{{body}}}"


def window(name, a, b, lo=0, hi=1, fade=2.5, tail=None):
    """Visible between a% and b% of the loop; `tail` is the level kept afterwards."""
    tail = lo if tail is None else tail
    pts = []
    if a <= 0:
        pts += [(0, lo), (fade, hi)]
    else:
        pts += [(0, lo), (a, lo), (a + fade, hi)]
    if b >= 100:
        pts += [(100 - fade, hi), (100, lo)]
    else:
        pts += [(b - fade, hi), (b, tail)]
        if tail != lo:
            pts += [(100 - fade, tail)]
        pts += [(100, lo)]
    return kf(name, pts)


def bell():
    W, H = 1000, 404
    T = 12
    YA, YB = 152, 236              # wires q0, q1
    X0, XH, XC, XM, XE = 362, 440, 530, 640, 702
    DOT0 = 394
    BASE = 264                     # histogram baseline
    BARS = [("00", 772, 104, "517"), ("01", 828, 0, "0"), ("10", 884, 0, "0"), ("11", 940, 102, "507")]
    steps = ["Initialize", "Hadamard", "CNOT", "Measure"]
    step_x = [62, 300, 538, 776]
    step_w = [74, 78, 48, 66]      # rough label widths, only used to start the connector
    code = ["qc = QuantumCircuit(2)", "qc.h(0)", "qc.cx(0, 1)", "qc.measure_all()"]
    code_y = [142, 176, 210, 244]
    captions = [
        "Both qubits start in the 0 state.",
        "The Hadamard gate puts q0 into an equal superposition.",
        "CNOT flips q1 only when q0 is 1, which entangles the pair.",
        "Every shot reads 00 or 11. The two qubits always agree.",
    ]
    bounds = [(0, 20), (20, 40), (40, 60), (60, 100)]

    css = BASE_CSS + f"""
.lbl{{font-family:{SANS};font-size:16px}}
.cap{{font-family:{SANS};font-size:15.5px;fill:{BODY}}}
.code{{font-family:{MONO};font-size:15.5px;fill:{BODY}}}
.a{{animation-duration:{T}s;animation-timing-function:linear;animation-iteration-count:infinite}}
.ez{{animation-timing-function:cubic-bezier(.45,0,.2,1)}}
.dash{{stroke-dasharray:3 4;animation:dash 1.2s linear infinite}}
@keyframes dash{{to{{stroke-dashoffset:-14}}}}
"""
    reduced_extra = ""
    body = []

    # --- stepper -----------------------------------------------------------
    for i, (label, x) in enumerate(zip(steps, step_x)):
        a, b = bounds[i]
        css += window(f"s{i}", a, b, tail=.45) + f".s{i}{{animation-name:s{i}}}"
        body.append(
            f'<circle cx="{x}" cy="48" r="13" fill="none" stroke="#3a5262" stroke-width="1.5"/>'
            f'<text x="{x}" y="53.5" text-anchor="middle" class="lbl" font-weight="600" fill="{MUTE}">{i + 1}</text>'
            f'<text x="{x + 24}" y="53.5" class="lbl" font-weight="600" fill="{MUTE}">{label}</text>'
            f'<g class="a s{i}"><circle cx="{x}" cy="48" r="13" fill="{MINT}"/>'
            f'<text x="{x}" y="53.5" text-anchor="middle" class="lbl" font-weight="600" fill="#06231f">{i + 1}</text>'
            f'<text x="{x + 24}" y="53.5" class="lbl" font-weight="600" fill="{HI}">{label}</text></g>'
        )
        if i < len(steps) - 1:
            x1, x2 = x + 24 + step_w[i] + 16, step_x[i + 1] - 24
            body.append(f'<path d="M{x1},48H{x2}" stroke="#2a3f4e" stroke-width="1.5"/>')
    body.append(f'<path d="M36,82H{W - 36}" stroke="#1c2c38" stroke-width="1"/>')

    # --- code --------------------------------------------------------------
    for i, (line, y) in enumerate(zip(code, code_y)):
        a, b = bounds[i]
        css += window(f"c{i}", a, b) + f".c{i}{{opacity:0;animation-name:c{i}}}"
        body.append(
            f'<g class="a c{i}"><rect x="36" y="{y - 22}" width="266" height="33" rx="7" fill="{MINT}" fill-opacity=".11"/>'
            f'<rect x="36" y="{y - 22}" width="3.5" height="33" rx="1.75" fill="{MINT}"/></g>'
            f'<text x="52" y="{y}" class="code" fill="#5d7386">{i + 1}</text>'
            f'<text x="76" y="{y}" class="code">{esc(line)}</text>'
        )

    # --- circuit -----------------------------------------------------------
    ka, _ = ket(326, YA + 7, "0", 21, MUTE)
    kb, _ = ket(326, YB + 7, "0", 21, MUTE)
    css += (
        kf("hg", [(0, 0), (20.5, 0), (23.5, 1), (33, 0), (100, 0)]) + ".hg{opacity:0;animation-name:hg}"
        + kf("cg", [(0, 0), (40.5, 0), (43.5, 1), (53, 0), (100, 0)]) + ".cg{opacity:0;animation-name:cg}"
        + kf("mg", [(0, 0), (62, 0), (66, 1), (96, 1), (100, 0)]) + ".mg{opacity:0;animation-name:mg}"
        + kf("nd", [(0, -38), (64, -38), (68, 34), (71, 24), (96, 24), (100, -38)], "transform", "rotate({}deg)")
        + ".nd{transform:rotate(24deg);animation-name:nd}"
        + kf("mv", [(0, 0), (20, 0), (27, 92), (40, 92), (47, 192), (60, 192), (65, 246), (100, 246)], "transform", "translateX({}px)")
        + kf("mo", [(0, 0), (3, 1), (63.5, 1), (66, 0), (100, 0)])
        + ".dots{opacity:0;animation-name:mv,mo}"
        + kf("ra", [(0, 0), (23, 0), (24.5, 1), (63.5, 1), (66, 0), (100, 0)]) + ".ra{opacity:0;animation-name:ra}"
        + kf("rb", [(0, 0), (43, 0), (44.5, 1), (63.5, 1), (66, 0), (100, 0)]) + ".rb{opacity:0;animation-name:rb}"
    )

    def meter(y, cls):
        px, py = XM, y + 9
        return (
            f'<rect x="{XM - 20}" y="{y - 18}" width="40" height="36" rx="7" fill="{PANEL}" stroke="{CYAN}" stroke-width="1.5"/>'
            f'<rect class="a mg" x="{XM - 20}" y="{y - 18}" width="40" height="36" rx="7" fill="{MINT}" fill-opacity=".16" stroke="{MINT}" stroke-width="2"/>'
            f'<path d="M{XM - 12},{py}A12,12 0 0 1 {XM + 12},{py}" fill="none" stroke="{BODY}" stroke-width="1.4"/>'
            f'<path class="a ez nd" style="transform-origin:{px}px {py}px" d="M{px},{py}V{py - 15}" stroke="{HI}" stroke-width="1.6" stroke-linecap="round"/>'
        )

    link = f"M0,{YA + 13}" + "".join("q7,7 0,14q-7,7 0,14" for _ in range(2)) + "q7,7 0,14"
    body.append(f"""
<g stroke="{LINE}" stroke-width="1.5" fill="none">
<path d="M{X0},{YA}H{XM - 20}M{X0},{YB}H{XM - 20}"/>
<path d="M{XM + 20},{YA - 2.5}H{XE}M{XM + 20},{YA + 2.5}H{XE}M{XM + 20},{YB - 2.5}H{XE}M{XM + 20},{YB + 2.5}H{XE}"/>
<path d="M{XC},{YA}V{YB - 13}"/>
</g>
{ka}{kb}
<rect x="{XH - 19}" y="{YA - 19}" width="38" height="38" rx="7" fill="{PANEL}" stroke="{CYAN}" stroke-width="1.5"/>
<rect class="a hg" x="{XH - 19}" y="{YA - 19}" width="38" height="38" rx="7" fill="{MINT}" fill-opacity=".2" stroke="{MINT}" stroke-width="2"/>
<text x="{XH}" y="{YA + 7.5}" text-anchor="middle" class="mth" font-size="22" fill="{HI}">H</text>
<circle cx="{XC}" cy="{YA}" r="5.5" fill="{CYAN}"/>
<circle cx="{XC}" cy="{YB}" r="13" fill="{PANEL}" stroke="{CYAN}" stroke-width="1.5"/>
<path d="M{XC - 13},{YB}H{XC + 13}M{XC},{YB - 13}V{YB + 13}" stroke="{CYAN}" stroke-width="1.5"/>
<g class="a cg"><circle cx="{XC}" cy="{YA}" r="9" fill="{MINT}" fill-opacity=".35"/><path d="M{XC},{YA}V{YB - 13}" stroke="{MINT}" stroke-width="2"/><circle cx="{XC}" cy="{YB}" r="13" fill="{MINT}" fill-opacity=".18" stroke="{MINT}" stroke-width="2"/></g>
{meter(YA, "a")}{meter(YB, "b")}
<g transform="translate({DOT0},0)"><g class="a ez dots">
<g class="a rb"><path class="dash" d="{link}" fill="none" stroke="{MINT}" stroke-width="1.6"/></g>
<circle class="a ra" cy="{YA}" r="11" fill="{MINT}" fill-opacity=".14" stroke="{MINT}" stroke-width="1.4"/>
<circle class="a rb" cy="{YB}" r="11" fill="{MINT}" fill-opacity=".14" stroke="{MINT}" stroke-width="1.4"/>
<circle cy="{YA}" r="4.6" fill="{MINT}"/><circle cy="{YB}" r="4.6" fill="{MINT}"/>
</g></g>""")

    # --- histogram ---------------------------------------------------------
    css += (
        kf("grow", [(0, 0), (66, 0), (80, 1), (100, 1)], "transform", "scaleY({})")
        + kf("gone", [(0, 1), (96, 1), (100, 0)])
        + ".bar{animation-name:grow,gone}"
        + kf("cnt", [(0, 0), (79, 0), (83, 1), (96, 1), (100, 0)]) + ".cnt{animation-name:cnt}"
    )
    body.append(f'<text x="755" y="112" class="lbl" font-size="14.5" fill="{MUTE}">1024 shots</text>'
                f'<path d="M748,{BASE}H964" stroke="#3a5262" stroke-width="1.5"/>')
    for label, x, h, count in BARS:
        if h:
            body.append(
                f'<rect class="a ez bar" style="transform-origin:{x}px {BASE}px" x="{x - 17}" y="{BASE - h}" width="34" height="{h}" rx="4" fill="url(#bar)"/>'
                f'<text class="a cnt mono" x="{x}" y="{BASE - h - 9}" text-anchor="middle" font-size="14" fill="{HI}">{count}</text>'
            )
        else:
            body.append(
                f'<rect x="{x - 17}" y="{BASE - 2}" width="34" height="2" fill="#3a5262"/>'
                f'<text class="a cnt mono" x="{x}" y="{BASE - 11}" text-anchor="middle" font-size="14" fill="#5d7386">{count}</text>'
            )
        body.append(f'<text x="{x}" y="{BASE + 22}" text-anchor="middle" class="mono" font-size="14.5" fill="{BODY}">{label}</text>')

    # --- state readout -----------------------------------------------------
    FS, RY, RX = 29, 338, 48

    def expr(a, b):
        """( |a> + |b> ) / sqrt(2), laid out left to right."""
        out, x = [], RX
        out.append(f'<text x="{x}" y="{RY}" class="mth" font-size="{FS}" fill="{HI}">(</text>')
        x += 14
        s, w = ket(x, RY, a, FS, HI)
        out.append(s)
        x += w + 9
        out.append(f'<text x="{x}" y="{RY}" class="mth" font-size="{FS}" fill="{MUTE}">+</text>')
        x += 25
        s, w = ket(x, RY, b, FS, HI)
        out.append(s)
        x += w + 5
        out.append(f'<text x="{x}" y="{RY}" class="mth" font-size="{FS}" fill="{HI}">)</text>')
        x += 16
        out.append(f'<text x="{x}" y="{RY}" class="mth" font-size="{FS}" fill="{MUTE}">/</text>')
        x += 14
        # square root of two, drawn so the radical bar always meets the digit
        out.append(f'<path d="M{x},{RY - 9}l4,-3l6,12l8,-27h17" fill="none" stroke="{HI}" stroke-width="1.7" stroke-linecap="round" stroke-linejoin="round"/>'
                   f'<text x="{x + 19}" y="{RY}" class="mth" font-size="{FS}" fill="{HI}" textLength="14.5" lengthAdjust="spacingAndGlyphs">2</text>')
        return "".join(out), x + 40

    k00, w00 = ket(RX, RY, "00", FS, HI)
    e2, x2 = expr("00", "10")
    e3, x3 = expr("00", "11")
    k4a, w4a = ket(RX, RY, "00", FS, HI)
    k4b, w4b = ket(RX + w4a + 52, RY, "11", FS, HI)
    readouts = [
        k00,
        e2,
        e3 + f'<text x="{x3 + 6}" y="{RY - 2}" class="lbl" font-size="15" font-weight="600" fill="{MINT}">entangled</text>',
        k4a + f'<text x="{RX + w4a + 14}" y="{RY - 2}" class="lbl" font-size="17" fill="{MUTE}">or</text>' + k4b,
    ]
    for i, (r, cap) in enumerate(zip(readouts, captions)):
        a, b = bounds[i]
        base_op = 1 if i == 2 else 0     # the entangled state is the still frame
        css += window(f"r{i}", a, b) + f".r{i}{{opacity:{base_op};animation-name:r{i}}}"
        body.append(f'<g class="a r{i}">{r}<text x="{RX}" y="{RY + 38}" class="cap">{esc(cap)}</text></g>')
    body.append(f'<text x="{W - 40}" y="{RY + 38}" text-anchor="end" class="lbl" font-size="13.5" fill="#5d7386">kets are written q0 then q1</text>')

    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="bt bd">
<title id="bt">Preparing a Bell state, step by step</title>
<desc id="bd">Four steps shown side by side as Qiskit code, a circuit and a measurement histogram. Initialize: two qubits in state 00. Hadamard on q0: an equal superposition of 00 and 10. CNOT: the entangled state 00 plus 11 over root two. Measure: 1024 shots give 517 readings of 00 and 507 of 11, with no 01 or 10.</desc>
<style>{css}{REDUCED % reduced_extra}</style>
<defs><linearGradient id="bar" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{MINT}"/><stop offset="1" stop-color="{CYAN}"/></linearGradient>
<linearGradient id="pan" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{PANEL2}"/></linearGradient></defs>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="17.25" fill="url(#pan)" stroke="{BORDER}" stroke-width="1.5"/>
{"".join(body)}
</svg>"""
    write("bell-state.svg", svg)


# ----------------------------------------------------------- PROJECT CARDS --
def glyph(kind):
    """72x72 line drawings, one small motion each. Returns (css, svg)."""
    def st(color=CYAN, width=1.6):
        return f'fill="none" stroke="{color}" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round"'

    s, dim, hot = st(), st("#3f6f84"), st(MINT, 2)
    if kind == "doc":
        css = ".g1{animation:g1 3.6s ease-in-out infinite}@keyframes g1{0%,100%{transform:translateY(0)}50%{transform:translateY(40px)}}"
        svg = (f'<path d="M16,6h28l12,12v48H16z M44,6v12h12" {s}/>'
               f'<path d="M24,30h24M24,40h24M24,50h16" {dim}/>'
               f'<path class="g1" d="M10,18H62" stroke="{MINT}" stroke-width="2" stroke-linecap="round"/>')
    elif kind == "change":
        css = ".g1{animation:g1 2.8s ease-in-out infinite}@keyframes g1{0%,100%{opacity:.15}50%{opacity:.95}}"
        svg = (f'<rect x="6" y="6" width="40" height="40" rx="5" {dim}/>'
               f'<rect x="26" y="26" width="40" height="40" rx="5" {s}/>'
               f'<rect class="g1" x="29" y="29" width="14" height="14" rx="3" fill="{MINT}"/>')
    elif kind == "bars":
        css = ("".join(f".g{i}{{transform-origin:10px 0;animation:g{i} 4s ease-in-out infinite}}" for i in (1, 2, 3))
               + "@keyframes g1{0%,100%{transform:scaleX(.45)}50%{transform:scaleX(1)}}"
               + "@keyframes g2{0%,100%{transform:scaleX(1)}50%{transform:scaleX(.55)}}"
               + "@keyframes g3{0%,100%{transform:scaleX(.7)}50%{transform:scaleX(.85)}}")
        svg = (f'<path d="M10,6V66" {dim}/>'
               f'<rect class="g1" x="10" y="14" width="52" height="10" rx="3" fill="{MINT}"/>'
               f'<rect class="g2" x="10" y="31" width="52" height="10" rx="3" fill="{CYAN}"/>'
               f'<rect class="g3" x="10" y="48" width="52" height="10" rx="3" fill="{BLUE}"/>')
    elif kind == "term":
        css = ".g1{animation:g1 1.1s steps(1) infinite}@keyframes g1{0%{opacity:1}50%{opacity:0}}"
        svg = (f'<rect x="4" y="10" width="64" height="52" rx="7" {s}/>'
               f'<path d="M4,24H68" {dim}/>'
               f'<path d="M14,36l8,6l-8,6" {hot}/>'
               f'<rect class="g1" x="28" y="44" width="12" height="3.5" rx="1" fill="{MINT}"/>')
    elif kind == "pulse":
        css = ".g1{stroke-dasharray:150;animation:g1 3.2s linear infinite}@keyframes g1{0%{stroke-dashoffset:150}60%,100%{stroke-dashoffset:0}}"
        svg = (f'<path d="M4,62H68" {dim}/>'
               f'<path d="M4,40h14l6,-22l10,40l8,-28l5,10h21" {dim}/>'
               f'<path class="g1" d="M4,40h14l6,-22l10,40l8,-28l5,10h21" {hot}/>')
    else:  # site
        css = ("".join(f".g{i}{{animation:g1 4.5s ease-in-out infinite;animation-delay:{d}s}}" for i, d in ((1, 0), (2, .5), (3, 1)))
               + "@keyframes g1{0%,15%{opacity:.2}35%,80%{opacity:1}100%{opacity:.2}}")
        svg = (f'<rect x="4" y="8" width="64" height="56" rx="7" {s}/>'
               f'<path d="M4,22H68" {dim}/>'
               f'<circle cx="13" cy="15" r="1.8" fill="{CYAN}"/><circle cx="20" cy="15" r="1.8" fill="{CYAN}"/>'
               f'<rect class="g1" x="12" y="30" width="30" height="6" rx="2" fill="{MINT}"/>'
               f'<rect class="g2" x="12" y="42" width="48" height="4" rx="2" fill="#3f6f84"/>'
               f'<rect class="g3" x="12" y="51" width="36" height="4" rx="2" fill="#3f6f84"/>')
    return css, svg


def project(p):
    W, H = 490, 206
    gcss, gsvg = glyph(p["glyph"])
    css = BASE_CSS + f"""
.t{{font-family:{SANS};font-weight:600;font-size:22px;fill:{HI}}}
.d{{font-family:{SANS};font-size:16px;fill:{BODY}}}
.tag{{font-family:{SANS};font-size:13.5px;font-weight:500;fill:{MINT}}}
{gcss}
""" + REDUCED % ""
    lines = "".join(f'<text x="28" y="{86 + 24 * i}" class="d">{esc(l)}</text>' for i, l in enumerate(p["lines"]))
    tags = "".join(f'<tspan{"" if i == 0 else " dx=18"}>{esc(t)}</tspan>'.replace("dx=18", 'dx="18"') for i, t in enumerate(p["tags"]))
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="pt pd">
<title id="pt">{esc(p["title"])}</title>
<desc id="pd">{esc(" ".join(p["lines"]))} Built with {esc(", ".join(p["tags"]))}.</desc>
<style>{css}</style>
<defs><linearGradient id="pan" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{PANEL}"/><stop offset="1" stop-color="{PANEL2}"/></linearGradient></defs>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="15.25" fill="url(#pan)" stroke="{BORDER}" stroke-width="1.5"/>
<text x="28" y="50" class="t">{esc(p["title"])}</text>
{lines}
<path d="M28,{H - 50}H{W - 28}" stroke="#1c2c38" stroke-width="1"/>
<text x="28" y="{H - 24}" class="tag">{tags}</text>
<g transform="translate({W - 92},22) scale(.88)">{gsvg}</g>
</svg>"""
    write(f"projects/{p['slug']}.svg", svg)


# ------------------------------------------------------------------ FOOTER --
def footer():
    W, H = 1000, 150
    P = 250                       # wave period

    def wave(y, amp, shift=0):
        d = f"M{-2 * P + shift},{y}"
        for _ in range(int((W + 3 * P) / P) + 1):
            d += f"q{P / 4},{-amp} {P / 2},0t{P / 2},0"
        return d

    css = BASE_CSS + f"""
.q{{font-family:{SERIF};font-style:italic;font-size:25px;fill:#e6edf3}}
.w{{animation:w linear infinite}}
.w1{{animation-duration:11s}}.w2{{animation-duration:17s;animation-direction:reverse}}.w3{{animation-duration:23s}}
@keyframes w{{from{{transform:translateX(0)}}to{{transform:translateX({P}px)}}}}
""" + REDUCED % ""
    svg = f"""
<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img" aria-labelledby="ft">
<title id="ft">{esc(MOTTO)}</title>
<style>{css}</style>
<defs><clipPath id="card"><rect width="{W}" height="{H}" rx="18"/></clipPath>
<linearGradient id="pan" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{BG}"/><stop offset="1" stop-color="#13333e"/></linearGradient></defs>
<g clip-path="url(#card)">
<rect width="{W}" height="{H}" fill="url(#pan)"/>
<g fill="none" stroke-linecap="round">
<path class="w w3" d="{wave(108, 22, 85)}" stroke="{BLUE}" stroke-width="1.5" opacity=".8"/>
<path class="w w2" d="{wave(110, 30, 170)}" stroke="{CYAN}" stroke-width="1.5" opacity=".75"/>
<path class="w w1" d="{wave(112, 16)}" stroke="{MINT}" stroke-width="1.7" opacity=".95"/>
</g>
<text x="{W / 2}" y="62" text-anchor="middle" class="q">{esc(MOTTO)}</text>
</g>
<rect x=".75" y=".75" width="{W - 1.5}" height="{H - 1.5}" rx="17.25" fill="none" stroke="{BORDER}" stroke-width="1.5"/>
</svg>"""
    write("footer.svg", svg)


if __name__ == "__main__":
    hero()
    bell()
    for proj_ in PROJECTS:
        project(proj_)
    footer()
