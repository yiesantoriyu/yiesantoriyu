"""General hero banner: scattered ideas get tidied up around the name by a cursor, which then signs it.
Plays once, then floats gently. The base state is the finished picture (used for reduced motion)."""
import math
from kit import *

H = 480
panel = lambda w, h: R(-w/2+4, -h/2+8, w, h, 18, "#000", 'opacity=".28"') + R(-w/2, -h/2, w, h, 18, "#162024", 'stroke="#2b3a3f" stroke-width="1.5"')


def week():
    o = panel(200, 112) + tx("This week", -82, -24, 18, "#fff")
    for i, c in enumerate("MTWTFSS"):
        x = -76 + i * 25.3
        o += tx(c, x, 6, 13, FOG, 600, "middle") + (f'<circle cx="{x:.1f}" cy="28" r="9" fill="{LIME}"/>' + P(f"M{x-4:.1f} 28l3 3 5-6", INK, 2.4) if i < 4 else f'<circle cx="{x:.1f}" cy="28" r="8" fill="none" stroke="#3d5056" stroke-width="2"/>')
    return o


def chart():
    pts = [(-80, 34), (-52, 20), (-24, 26), (6, 4), (34, 10), (76, -16)]
    d = "M" + "L".join(f"{x} {y}" for x, y in pts)
    return (panel(200, 112) + tx("Getting better", -82, -26, 18, "#fff") + f'<path d="{d}L76 42H-80z" fill="{TEAL}" opacity=".16"/>'
            + P(d, TEAL, 3.5) + f'<circle cx="76" cy="-16" r="6" fill="{INK}" stroke="{TEAL}" stroke-width="3.5"/>')


def app():
    o = panel(200, 118) + "".join(f'<circle cx="{-82+i*14}" cy="-41" r="4" fill="{c}"/>' for i, c in enumerate((CORAL, "#ffd35c", TEAL)))
    o += R(-86, -26, 50, 70, 9, "#22343a") + R(-78, -17, 34, 6, 3, SKY) + R(-78, -4, 26, 6, 3, "#4a6067") + R(-78, 9, 30, 6, 3, "#4a6067")
    o += R(-28, -26, 114, 32, 9, SKY) + R(-18, -14, 52, 8, 4, "#0b2a42") + R(-28, 13, 53, 31, 9, "#22343a") + R(33, 13, 53, 31, 9, "#22343a")
    return o + R(42, 22, 34, 14, 7, LIME) + f'<circle cx="69" cy="29" r="5" fill="{INK}"/>' + R(-18, 24, 32, 7, 3.5, "#4a6067")


def note():
    o = R(-89, -48, 184, 112, 6, "#000", 'opacity=".28"') + f'<path d="M-92 -56H92V34L68 56H-92z" fill="{LIME}"/><path d="M92 34H68V56z" fill="#93b61f"/>'
    return o + tx("Today I", -74, -20, 22, INK, 700) + tx("learned", -74, 8, 22, INK, 700) + P("M-74 28h96", "#5c7315", 4) + P("M-74 41h62", "#5c7315", 4)


tile = lambda c, body: R(-31, -26, 66, 66, 18, "#000", 'opacity=".28"') + R(-33, -33, 66, 66, 18, c) + body
code = lambda: tile("#22343a", P("M-10 -10L-19 0L-10 10M10 -10L19 0L10 10M4 -14L-4 14", "#fff", 4))
bulb = lambda: tile(CORAL, P("M-7 10C-7 4 -14 1 -14 -7A14 14 0 0 1 14 -7C14 1 7 4 7 10zM-5 17H5", "#fff", 3.6))
sun = lambda: tile(SKY, '<circle r="8" fill="#fff"/>' + P("".join(f"M{14*math.cos(a):.1f} {14*math.sin(a):.1f}L{19*math.cos(a):.1f} {19*math.sin(a):.1f}" for a in [i*math.pi/4 for i in range(8)]), "#fff", 3.6))

# body, tidy place, scatter offset + angle, delay of the tidy move
ITEMS = [(week, 140, 92, 150, 96, 17, 1.5), (chart, 1140, 92, -120, 62, -16, 2.55), (app, 140, 384, 120, -78, -21, 2.65),
         (note, 1144, 402, -150, -40, 19, 2.75), (code, 352, 66, 118, 26, 28, 2.85), (bulb, 936, 72, -140, -12, -30, 2.95), (sun, 948, 410, -190, 10, 24, 3.05)]

NX, NY, NS = W / 2, 250, 90
name = "Muhammad Nasrin"
adv = [width(c, NS, 800) for c in name]; x0 = NX - sum(adv) / 2
ux, ue, uy = x0 + sum(adv[:9]) + 4, x0 + sum(adv) - 2, NY + 24          # underline sits under "Nasrin"
mid = (ux + ue) / 2

DUR = 5.2
g = ITEMS[0]; grab = (g[1] + g[3] + 34, g[2] + g[4] + 20); drop = (g[1] + 34, g[2] + 20); rest = (ue + 8, uy - 4)
q = lambda p: f"transform:translate({p[0]-rest[0]:.0f}px,{p[1]-rest[1]:.0f}px)"
pc = lambda t: f"{t / DUR * 100:.1f}%"
css = f"""
@keyframes cur{{0%{{{q((470, 540))};animation-timing-function:ease-out}}{pc(1.2)},{pc(1.5)}{{{q(grab)};animation-timing-function:cubic-bezier(.5,0,.2,1)}}{pc(2.4)},{pc(2.7)}{{{q(drop)};animation-timing-function:ease-in-out}}{pc(3.7)},{pc(3.9)}{{{q((ux, uy))}}}{pc(4.4)}{{{q((mid, uy - 9))}}}{pc(4.9)},100%{{transform:none}}}}
@keyframes ul{{from{{stroke-dashoffset:1}}}}
@keyframes ring{{0%{{opacity:.9;transform:scale(.2)}}100%{{opacity:0;transform:scale(1.5)}}}}
@keyframes glow{{from{{opacity:.25}}}}@keyframes dim{{from{{opacity:.5}}}}@keyframes rise{{from{{opacity:0;transform:translateY(12px)}}}}
@keyframes fa{{to{{transform:translateY(-7px)}}}}@keyframes fb{{to{{transform:translateY(6px)}}}}
@keyframes d1{{to{{transform:translate(70px,24px)}}}}@keyframes d2{{to{{transform:translate(-80px,-20px)}}}}
.cur{{animation:cur {DUR}s linear backwards}}
.ul{{stroke-dasharray:1;animation:ul 1s linear 3.9s backwards}}
.ring{{opacity:0;transform-box:fill-box;transform-origin:center}}.r1{{animation:ring .5s ease-out 1.25s}}.r2{{animation:ring .5s ease-out 2.4s}}
.glow{{animation:glow 1.6s ease-out 2.5s backwards}}.rise{{animation:rise .7s ease-out 2.7s backwards}}.r{{animation-delay:3s}}
.d1{{animation:d1 9s ease-in-out infinite alternate}}.d2{{animation:d2 11s ease-in-out infinite alternate}}
"""
cards = ""
for i, (body, x, y, dx, dy, an, dl) in enumerate(ITEMS):
    ease = "cubic-bezier(.5,0,.2,1)" if i == 0 else "cubic-bezier(.3,1.45,.5,1)"
    css += (f"@keyframes c{i}{{from{{transform:translate({dx}px,{dy}px) rotate({an}deg)}}}}"
            f".c{i}{{animation:c{i} .9s {ease} {dl}s backwards,dim .6s linear {dl}s backwards}}.f{i}{{animation:{'fa' if i % 2 else 'fb'} {3.2 + i * .37:.2f}s ease-in-out {dl + 1:.2f}s infinite alternate}}")
    cards += f'<g transform="translate({x} {y})"><g class="c{i}"><g class="f{i}">{body()}</g></g></g>'

dots = "".join(f"M{x} {y}h.01" for x in range(20, W, 32) for y in range(16, H, 32))
title = "Hey, I'm Ayie. Muhammad Nasrin, student and builder at UKM, Malaysia. I turn ideas into useful things. Scattered cards are tidied into place around the name by a cursor, which then underlines it."
body = f'''{R(0, 0, W, H, 0, INK)}<g class="glow">{blob(420, 300, 520, 300, "a", "d1")}{blob(880, 190, 520, 290, "b", "d2")}{blob(640, 500, 420, 170, "e", "d1")}</g>
<path d="{dots}" stroke="#fff" stroke-opacity=".1" stroke-width="2" stroke-linecap="round"/>
{cards}
{tx("Hey, I'm Ayie", NX, 156, 30, LIME, 600, "middle")}{tx(name, NX, NY, NS, "#ffffff", 800, "middle")}
<path class="ul" pathLength="1" d="M{ux:.0f} {uy}Q{mid:.0f} {uy-18} {ue:.0f} {uy-4}" fill="none" stroke="{LIME}" stroke-width="8" stroke-linecap="round"/>
<g class="rise">{tx("Student and builder at UKM, Malaysia", NX, 328, 29, "#ffffff", 600, "middle")}</g><g class="rise r">{tx("I turn ideas into useful things.", NX, 370, 25, "#b4c4c6", 400, "middle")}</g>
<circle class="ring r1" cx="{grab[0]}" cy="{grab[1]}" r="26" fill="none" stroke="{LIME}" stroke-width="4"/><circle class="ring r2" cx="{drop[0]}" cy="{drop[1]}" r="26" fill="none" stroke="{LIME}" stroke-width="4"/>
<g transform="translate({rest[0]:.0f} {rest[1]:.0f})"><g class="cur"><path d="M0 0L8 29L14.500 17.500L27 13Z" fill="{LIME}" stroke="{INK}" stroke-width="2.500" stroke-linejoin="round"/>{R(20, 24, 62, 30, 10, LIME)}{tx("Ayie", 51, 45, 17, INK, 700, "middle")}</g></g>
'''
save("hero", H, body, title, css, grad("a", "#13a389", .55) + grad("b", "#2c6fd1", .5) + grad("e", LIME, .2))
