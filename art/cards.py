"""Project cards, toolkit, link buttons and footer. To change a project, edit CARDS and run this file."""
import math, random
from kit import *

H = 300
PX, PY, PW, PH = 836, 0, 444, H     # picture panel on the right


def card(slug, title, tag, lines, chips, color, pic, css=""):
    b = R(0, 0, W, H, 0, INK) + blob(300, 330, 620, 260, "a") + R(PX, PY, PW, PH, 0, "#10191c")
    b += R(56, 46, width(tag, 24) + 36, 42, 21, color, 'opacity=".16"') + tx(tag, 74, 75, 24, color)
    b += tx(title, 54, 146, 52, "#fff", 800) + "".join(tx(l, 56, 194 + i * 40, 29, "#c3d0d2", 400) for i, l in enumerate(lines))
    x = 56
    b += tx("  ".join(chips), x, 274, 24, color)
    assert all(width(l, 29, 400) < PX - 76 for l in lines) and width(title, 52, 800) < PX - 76, slug
    b += f'<g transform="translate({PX + PW / 2} {H / 2})">{pic}</g>' + f'<rect x="1" y="1" width="{W-2}" height="{H-2}" rx="19" fill="none" stroke="#2b3a3f" stroke-width="2"/>'
    save(slug, H, b, f"{title}. {tag}. {' '.join(lines)} {', '.join(chips)}.", css, grad("a", color, .22) + f'<clipPath id="p"><rect x="{-PW/2}" y="{-H/2}" width="{PW}" height="{H}"/></clipPath>')


# --- pictures (drawn around 0,0 inside a 444 x 300 panel) ---
def daily():
    o = R(-160, -112, 320, 224, 20, "#1a272b", 'stroke="#2f4147" stroke-width="2"')
    for i, (n, c, f) in enumerate((("Food", LIME, .72), ("Bills", SKY, .5), ("Savings", TEAL, .86))):
        y = -78 + i * 62
        o += tx(n, -136, y + 14, 23, "#fff") + R(-136, y + 26, 272, 13, 6.5, "#2b3b40") + f'<g transform="translate(-136 0)"><rect class="b b{i}" y="{y+26}" width="{272*f:.0f}" height="13" rx="6.5" fill="{c}"/></g>'
    return o


def kaji():
    o = R(-176, -108, 176, 216, 16, "#eef4f2") + R(-154, -84, 96, 13, 6, INK)
    for i, w in enumerate((128, 112, 132, 90, 124, 76)):
        o += (f'<rect class="h" x="-158" y="{-52+i*24-7}" width="{w+8}" height="22" rx="5" fill="{LIME}"/>' if i == 2 else "") + R(-154, -52 + i * 24, w, 8, 4, "#9db0ad")
    o += f'<g class="m1">{R(20, -84, 158, 62, 18, SKY)}{tx("Explain?", 99, -44, 25, INK, 700, "middle")}</g>'
    return o + f'<g class="m2">{R(20, 2, 158, 84, 18, "#22343a")}{R(38, 24, 118, 9, 4.5, "#fff")}{R(38, 42, 96, 9, 4.5, "#9fb0b3")}{R(38, 60, 108, 9, 4.5, "#9fb0b3")}</g>'


def barrow():
    sp = "".join(f"M0 0L{27*math.cos(a):.1f} {27*math.sin(a):.1f}" for a in [i * math.pi / 3 for i in range(6)])
    o = f'<g clip-path="url(#p)"><path class="road" d="M-300 98H300" stroke="#46585d" stroke-width="5" stroke-dasharray="34 22" stroke-linecap="round"/></g><g class="j">'
    o += P("M-96 -52H92L58 26H-44z", CORAL, 5, "#5a2f2a") + P("M-100 -52H98", CORAL, 9) + P("M58 26L168 -30M58 26L-78 58", "#e9f0f1", 8) + P("M52 28L74 86M66 86H84", "#e9f0f1", 8)
    o += R(-34, -36, 62, 34, 7, INK, f'stroke="{LIME}" stroke-width="3"') + P("M4 -31L-10 -17H2L-5 -6L12 -21H0z", LIME, 1.5, LIME) + "</g>"
    return o + f'<g transform="translate(-86 58)"><circle r="38" fill="#10191c" stroke="#e9f0f1" stroke-width="10"/><g class="w">{P(sp, "#9fb0b3", 4)}</g><circle r="7" fill="{LIME}"/></g>'


def signal():
    random.seed(7); n = 40; v = [random.gauss(0, 24) for _ in range(n)]          # decorative load history, not test data
    for i in (9, 23, 33): v[i] = 74 * (-1) ** i
    pts = [(i * 11.1, -v[i % n]) for i in range(2 * n + 1)]
    d = "M" + "L".join(f"{x - 222:.1f} {y:.1f}" for x, y in pts)
    g = P("".join(f"M-222 {y}H222" for y in (-90, -45, 45, 90)), "#1f2d31", 2) + P("M-222 0H222", "#3a4b50", 2)
    return f'<g clip-path="url(#p)">{g}<g class="s">{P(d, SKY, 3.5)}</g></g>' + R(-190, -124, 120, 40, 20, "#22343a") + tx("Strain", -130, -96, 22, "#fff", 600, "middle")


def pole():
    bend = lambda t: 150 * (1.5 * t * t - .5 * t ** 3)                    # shape of a bent cantilever
    pts = [(-110 + bend(i / 24), 104 - 206 * i / 24) for i in range(25)]
    col = lambda t: "#e2302c" if t < .2 else "#f37a30" if t < .45 else "#f7c95c" if t < .7 else "#bac9d0"
    o = P("M-110 104V-102", "#56686d", 2).replace("/>", ' stroke-dasharray="7 8"/>') + P("M-200 108H200", "#46585d", 5)
    o += "".join(f'<path class="g g{i % 3}" d="M-196 {y}h{w}" stroke="#9cc4e8" stroke-width="3" stroke-linecap="round"/>' for i, (y, w) in enumerate(((-76, 46), (-34, 62), (8, 40), (50, 54))))
    o += "".join(P(f"M{a[0]:.1f} {a[1]:.1f}L{b[0]:.1f} {b[1]:.1f}", col(i / 24), 11) for i, (a, b) in enumerate(zip(pts, pts[1:])))
    x, y = pts[-1]
    o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="44" fill="#ffe296" opacity=".16"/>' + P(f"M{x-26:.0f} {y:.0f}h52", "#fff1c4", 8)
    return o + tx("7.76 m", 36, 34, 34, "#fff", 700) + tx("in 33.5 m/s wind", 36, 62, 19, FOG)


CARDS = [
    ("card-galvapole", "Galvapole FEA", "Live demo", ["Bend a 50 m lamp pole in your browser.", "Solved live with finite elements."], ["Python,", "JavaScript,", "FEA"], LIME, pole(),
     "@keyframes g{from{transform:translateX(-26px);opacity:0}50%{opacity:1}to{transform:translateX(40px);opacity:0}}.g{animation:g 1.8s linear infinite}.g1{animation-delay:.6s}.g2{animation-delay:1.2s}"),
    ("card-daily-life", "Daily Life App", "Web app", ["One place for my budget, bills,", "classes and tasks."], ["Supabase,", "Vercel"], "#ffd35c", daily(),
     "@keyframes g{from{transform:scaleX(0)}}.b{animation:g 1.2s cubic-bezier(.2,.8,.2,1) .3s backwards}.b1{animation-delay:.5s}.b2{animation-delay:.7s}"),
    ("card-kajinota", "KajiNota", "Study tool", ["Upload your notes. Get a clear summary", "and an AI tutor that explains."], ["Web app,", "AI"], TEAL, kaji(),
     "@keyframes g{from{transform:scaleX(0)}}@keyframes u{from{opacity:0;transform:translateY(14px)}}.h{transform-box:fill-box;animation:g .8s ease-out .5s backwards}.m1{animation:u .5s ease-out 1.2s backwards}.m2{animation:u .5s ease-out 1.9s backwards}"),
    ("card-wheelbarrow", "Smart Wheelbarrow", "Silver Award, team project", ["A motor-driven wheelbarrow. I did the CAD,", "welding, and wheel and motor system."], ["CAD,", "Welding,", "Mechanism"], CORAL, barrow(),
     "@keyframes w{to{transform:rotate(-360deg)}}@keyframes r{to{stroke-dashoffset:-56}}@keyframes j{to{transform:translateY(-3px)}}.w{animation:w 4.4s linear infinite}.road{animation:r 1.05s linear infinite}.j{animation:j .5s ease-in-out infinite alternate}"),
    ("card-fatigue", "Fatigue Study", "Final year project, in progress", ["How road loads slowly damage", "a car suspension arm."], ["Python,", "Signal analysis"], SKY, signal(),
     f"@keyframes s{{to{{transform:translateX(-{40*11.1:.0f}px)}}}}.s{{animation:s 14s linear infinite}}"),
]

TOOLS = [("Code", LIME, ["Python", "JavaScript", "HTML"]), ("Data", TEAL, ["Excel", "Power BI"]), ("Cloud", SKY, ["Supabase", "Vercel"]),
         ("Design", CORAL, ["CATIA", "Ansys", "Shirt design"]), ("Making", "#ffd35c", ["Welding", "Fabrication"])]


def toolkit():
    rh = 96; h = rh * len(TOOLS) + 24; b = R(0, 0, W, h, 0, INK) + blob(1000, h / 2, 640, 380, "a")
    for i, (n, c, items) in enumerate(TOOLS):
        y = 12 + i * rh; x = 330
        b += (P(f"M56 {y}H{W-56}", "#223036", 2) if i else "") + f'<circle cx="68" cy="{y+rh/2}" r="9" fill="{c}"/>' + tx(n, 94, y + rh / 2 + 12, 34, "#fff", 700)
        for t in items:
            w = width(t, 30) + 52
            b += R(x, y + 18, w, 60, 16, "#1a272b", f'stroke="{c}" stroke-opacity=".45" stroke-width="2"') + tx(t, x + 26, y + 59, 30, "#fff"); x += w + 18
        assert x < W - 40
    save("toolkit", h, b, "Toolkit. " + " ".join(f"{n}: {', '.join(t)}." for n, _, t in TOOLS), "", grad("a", "#2c6fd1", .3))


def button(slug, label, icon):
    w = width(label, 24) + 92
    save(slug, 60, R(1.5, 1.5, w - 3, 57, 28.5, "#162024", 'stroke="#3a4d53" stroke-width="2"') + f'<g transform="translate(38 30)">{icon}</g>' + tx(label, 62, 39, 24, "#fff"), label, w=round(w), r=30)


def footer():
    h = 220; t = "Thanks for dropping by."; w = width(t, 58, 800); x0 = (W - w) / 2; x1 = x0 + w
    b = R(0, 0, W, h, 0, INK) + blob(420, 200, 520, 240, "a", "d") + blob(900, 30, 520, 240, "b", "d") + tx(t, x0, 108, 58, "#fff", 800)
    b += f'<path class="u" pathLength="1" d="M{x0+4:.0f} 134Q{W/2} 118 {x1:.0f} 130" fill="none" stroke="{LIME}" stroke-width="7" stroke-linecap="round"/>' + tx("Always building the next idea.", W / 2, 184, 28, "#b4c4c6", 400, "middle")
    save("footer", h, b, t + " Always building the next idea.", "@keyframes u{from{stroke-dashoffset:1}}@keyframes d{to{transform:translate(60px,14px)}}.u{stroke-dasharray:1;animation:u 1.4s ease-in-out .6s backwards}.d{animation:d 9s ease-in-out infinite alternate}", grad("a", "#13a389", .5) + grad("b", "#2c6fd1", .45))


for c in CARDS: card(*c)
toolkit()
button("link-linkedin", "LinkedIn", '<circle cy="-7" r="6" fill="none" stroke="#c8f33c" stroke-width="3"/>' + P("M-11 12C-11 0 11 0 11 12", LIME))
button("link-email", "Email", P("M-12 -8H12V9H-12zM-12 -8L0 2L12 -8", LIME))
footer()
