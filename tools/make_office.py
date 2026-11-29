#!/usr/bin/env python3
"""신사우·마리마리 AI 비서실 — 아이소메트릭 오피스 SVG 생성기.

  python3 tools/make_office.py            # office-room.svg (미리보기용 단독 파일) 생성
  python3 tools/make_office.py --png      # resvg로 PNG 미리보기까지
"""
import math
import os
import sys

W, H = 900, 700
CX, TOP, S, SZ = 450, 280, 30, 15          # 화면 = (CX + (x-y)*S, TOP + (x+y)*SZ - z)
WALL_H = 232
ROOM = 12


def P(x, y, z=0):
    return (CX + (x - y) * S, TOP + (x + y) * SZ - z)


def fp(p):
    return f"{p[0]:.1f} {p[1]:.1f}"


def pts(ps):
    return " ".join(fp(p) for p in ps)


def poly(ps, fill, extra=""):
    return f'<polygon points="{pts(ps)}" fill="{fill}" {extra}/>'


def path(d, fill, extra=""):
    return f'<path d="{d}" fill="{fill}" {extra}/>'


def box(x, y, w, d, h, z0=0, top="#EBC08A", left="#D59C63", right="#C0864F", extra=""):
    """아이소메트릭 상자: 윗면 + 앞-왼(y+d)면 + 앞-오른(x+w)면."""
    o = []
    o.append(poly([P(x, y, z0 + h), P(x + w, y, z0 + h), P(x + w, y + d, z0 + h), P(x, y + d, z0 + h)], top, extra))
    o.append(poly([P(x, y + d, z0 + h), P(x + w, y + d, z0 + h), P(x + w, y + d, z0), P(x, y + d, z0)], left, extra))
    o.append(poly([P(x + w, y, z0 + h), P(x + w, y + d, z0 + h), P(x + w, y + d, z0), P(x + w, y, z0)], right, extra))
    return "".join(o)


def floor_ellipse(cx, cy, rx, ry, fill, extra="", n=48):
    ps = [P(cx + rx * math.cos(2 * math.pi * i / n), cy + ry * math.sin(2 * math.pi * i / n)) for i in range(n)]
    return poly(ps, fill, extra)


def wall_pt(side, t, z):
    """side='left' (x=0 벽, t는 y) / 'right' (y=0 벽, t는 x)"""
    return P(0, t, z) if side == "left" else P(t, 0, z)


def wall_rect(side, t0, t1, z0, z1, fill, extra=""):
    return poly([wall_pt(side, t0, z0), wall_pt(side, t1, z0), wall_pt(side, t1, z1), wall_pt(side, t0, z1)], fill, extra)


def wall_ellipse(side, t, z, rt, rz, fill, extra="", n=40):
    ps = []
    for i in range(n):
        a = 2 * math.pi * i / n
        ps.append(wall_pt(side, t + rt * math.cos(a), z + rz * math.sin(a)))
    return poly(ps, fill, extra)


def wall_path(side, coords, fill, extra=""):
    d = "M " + " L ".join(fp(wall_pt(side, t, z)) for t, z in coords) + " Z"
    return path(d, fill, extra)


# ───────────────────────────────────────── 캐릭터
def character(cx, sy, key, body_b, belly, cheek, accent, accessory):
    """cx, sy = 발 위치(화면 좌표). 키 ~88px."""
    g = [f'<g class="ch ch-{key}" data-char="{key}">']
    g.append(f'<ellipse class="spot" cx="{cx}" cy="{sy + 2}" rx="40" ry="14" fill="url(#spotGrad)"/>')
    g.append(f'<ellipse cx="{cx}" cy="{sy + 3}" rx="27" ry="9" fill="#B07B4E" opacity=".18"/>')

    # 몸통
    d = (f"M {cx - 30:.1f} {sy - 6:.1f} "
         f"C {cx - 34:.1f} {sy - 44:.1f} {cx - 26:.1f} {sy - 78:.1f} {cx:.1f} {sy - 80:.1f} "
         f"C {cx + 26:.1f} {sy - 78:.1f} {cx + 34:.1f} {sy - 44:.1f} {cx + 30:.1f} {sy - 6:.1f} "
         f"Q {cx:.1f} {sy + 6:.1f} {cx - 30:.1f} {sy - 6:.1f} Z")
    g.append(f'<path d="{d}" fill="url(#grad-{key})" stroke="#FFFFFF" stroke-opacity=".55" stroke-width="1.4"/>')
    # 배
    g.append(f'<ellipse cx="{cx}" cy="{sy - 20}" rx="17" ry="12" fill="{belly}" opacity=".95"/>')
    # 팔
    g.append(f'<ellipse cx="{cx - 30}" cy="{sy - 30}" rx="7" ry="9" fill="{body_b}" transform="rotate(-18 {cx - 30} {sy - 30})"/>')
    g.append(f'<ellipse cx="{cx + 30}" cy="{sy - 30}" rx="7" ry="9" fill="{body_b}" transform="rotate(18 {cx + 30} {sy - 30})"/>')
    # 볼
    g.append(f'<ellipse cx="{cx - 18}" cy="{sy - 46}" rx="6" ry="4" fill="{cheek}" opacity=".85"/>')
    g.append(f'<ellipse cx="{cx + 18}" cy="{sy - 46}" rx="6" ry="4" fill="{cheek}" opacity=".85"/>')
    # 눈
    g.append(f'<g class="blink b-{key}">')
    for dx in (-11, 11):
        g.append(f'<ellipse cx="{cx + dx}" cy="{sy - 57}" rx="4.4" ry="5.6" fill="#3B2E2A"/>')
        g.append(f'<circle cx="{cx + dx + 1.4}" cy="{sy - 59}" r="1.6" fill="#FFFFFF"/>')
    g.append("</g>")
    # 입
    g.append(f'<path d="M {cx - 5:.1f} {sy - 44:.1f} Q {cx:.1f} {sy - 38:.1f} {cx + 5:.1f} {sy - 44:.1f}" '
             f'fill="none" stroke="#3B2E2A" stroke-width="2" stroke-linecap="round" opacity=".75"/>')
    g.append(accessory(cx, sy, accent, body_b))
    g.append("</g>")
    return "".join(g)


def acc_mari(cx, sy, accent, body_b):
    """마리마리 — 하늘색 + 노란 목도리 + 더듬이 별"""
    o = [f'<path d="M {cx - 22:.1f} {sy - 22:.1f} Q {cx:.1f} {sy - 12:.1f} {cx + 22:.1f} {sy - 22:.1f} '
         f'Q {cx:.1f} {sy - 16:.1f} {cx - 22:.1f} {sy - 22:.1f} Z" fill="{accent}"/>',
         f'<path d="M {cx:.1f} {sy - 80:.1f} q -2 -12 6 -16" fill="none" stroke="{body_b}" stroke-width="2.4" stroke-linecap="round"/>',
         f'<path d="M {cx + 7:.1f} {sy - 98:.1f} l 3.2 6.4 6.6 1 -4.8 4.6 1.2 6.6 -6-3.2 -6 3.2 1.2 -6.6 -4.8 -4.6 6.6 -1 Z" fill="{accent}"/>']
    return "".join(o)


def acc_marini(cx, sy, accent, body_b):
    """마린이 — 분홍 + 리본"""
    o = [f'<path d="M {cx - 12:.1f} {sy - 76:.1f} q -12 -8 -14 2 q 3 9 14 3 Z" fill="{accent}"/>',
         f'<path d="M {cx - 11:.1f} {sy - 76:.1f} q 12 -8 14 2 q -3 9 -14 3 Z" fill="{accent}"/>',
         f'<circle cx="{cx - 11:.1f}" cy="{sy - 74:.1f}" r="2.6" fill="#FFFFFF" opacity=".85"/>',
         f'<path d="M {cx + 16:.1f} {sy - 30:.1f} q 10 4 12 -4" fill="none" stroke="{body_b}" stroke-width="2" stroke-linecap="round" opacity=".7"/>']
    return "".join(o)


def acc_mari2(cx, sy, accent, body_b):
    """마리마리2 — 민트 + 작은 모자"""
    o = [f'<path d="M {cx - 17:.1f} {sy - 74:.1f} q 17 -14 34 0 Z" fill="{accent}"/>',
         f'<path d="M {cx - 20:.1f} {sy - 73:.1f} q 20 -5 40 0" fill="none" stroke="{accent}" stroke-width="4" stroke-linecap="round"/>',
         f'<path d="M {cx - 2:.1f} {sy - 40:.1f} h 10 v 8 h -10 Z" fill="#FFFFFF" opacity=".8" rx="2"/>',
         f'<path d="M {cx - 1:.1f} {sy - 36:.1f} h 8" stroke="{body_b}" stroke-width="1.2" opacity=".6"/>']
    return "".join(o)


# ───────────────────────────────────────── 소품
def plant(x, y, s=1.0, leaf="#6FBE79", leaf2="#4E9E5C"):
    o = []
    sx, sy = P(x, y)
    o.append(f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{16 * s:.1f}" ry="{7 * s:.1f}" fill="#B07B4E" opacity=".16"/>')
    # 잎
    for ang, ln in ((-58, 26), (-30, 32), (0, 36), (32, 31), (58, 25)):
        rad = math.radians(ang - 90)
        ex, ey = sx + math.cos(rad) * ln * s, sy - 26 * s + math.sin(rad) * ln * s
        o.append(f'<path d="M {sx:.1f} {sy - 18 * s:.1f} Q {(sx + ex) / 2 + 6:.1f} {(sy - 18 * s + ey) / 2:.1f} {ex:.1f} {ey:.1f} '
                 f'Q {(sx + ex) / 2 - 6:.1f} {(sy - 18 * s + ey) / 2 + 4:.1f} {sx:.1f} {sy - 18 * s:.1f} Z" fill="{leaf if ang % 60 else leaf2}"/>')
    # 화분
    o.append(f'<path d="M {sx - 12 * s:.1f} {sy - 18 * s:.1f} L {sx + 12 * s:.1f} {sy - 18 * s:.1f} '
             f'L {sx + 8 * s:.1f} {sy:.1f} L {sx - 8 * s:.1f} {sy:.1f} Z" fill="#E8875F"/>')
    o.append(f'<rect x="{sx - 13 * s:.1f}" y="{sy - 20 * s:.1f}" width="{26 * s:.1f}" height="{5 * s:.1f}" rx="2" fill="#F19B74"/>')
    return "".join(o)


def desk(x, y, w=3.0, d=1.5, h=62, top="#F2C68E", left="#DDA76C", right="#CB9159"):
    o = []
    sx, sy = P(x + w / 2, y + d / 2)
    o.append(f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="{w * 26:.1f}" ry="{w * 13:.1f}" fill="#B07B4E" opacity=".14"/>')
    # 다리
    for lx, ly in ((x + .12, y + .1), (x + w - .12, y + .1), (x + .12, y + d - .1), (x + w - .12, y + d - .1)):
        lx0, ly0 = P(lx, ly, h - 10)
        lx1, ly1 = P(lx, ly, 0)
        o.append(f'<line x1="{lx0:.1f}" y1="{ly0:.1f}" x2="{lx1:.1f}" y2="{ly1:.1f}" stroke="{right}" stroke-width="5" stroke-linecap="round"/>')
    # 상판
    o.append(box(x, y, w, d, 10, h - 10, top, left, right, extra='stroke="#FFFFFF" stroke-opacity=".25"'))
    # 서랍장
    o.append(box(x + w - 1.05, y + .16, .9, d - .32, h - 20, 0, "#E6B37A", "#C98F58", "#B57C48"))
    for k in range(2):
        zz = 22 + k * 18
        c00 = P(x + w - .95, y + d - .2, zz + 10)
        c01 = P(x + w - .22, y + d - .2, zz + 10)
        o.append(f'<line x1="{c00[0]:.1f}" y1="{c00[1]:.1f}" x2="{c01[0]:.1f}" y2="{c01[1]:.1f}" stroke="#8F5F36" stroke-width="2" opacity=".5"/>')
    return "".join(o)


def laptop(x, y, z, s=1.0, screen="#8FD3F4"):
    o = []
    base = [P(x, y, z), P(x + 1.05 * s, y, z), P(x + 1.05 * s, y + .8 * s, z), P(x, y + .8 * s, z)]
    o.append(poly(base, "#4A4356"))
    o.append(poly([P(x + .06 * s, y + .07 * s, z + 1.5), P(x + .99 * s, y + .07 * s, z + 1.5),
                   P(x + .99 * s, y + .73 * s, z + 1.5), P(x + .06 * s, y + .73 * s, z + 1.5)], "#3A3444"))
    scr = [P(x + .1 * s, y + .1 * s, z + 1.5), P(x + 1.0 * s, y + .1 * s, z + 1.5),
           P(x + 1.0 * s, y + .1 * s, z + 26), P(x + .1 * s, y + .1 * s, z + 26)]
    o.append(poly(scr, "#2C3A4A"))
    o.append(poly([P(x + .16 * s, y + .11 * s, z + 6), P(x + .94 * s, y + .11 * s, z + 6),
                   P(x + .94 * s, y + .11 * s, z + 8), P(x + .16 * s, y + .11 * s, z + 8)], screen, 'opacity=".85"'))
    o.append(poly([P(x + .16 * s, y + .11 * s, z + 12), P(x + .74 * s, y + .11 * s, z + 12),
                   P(x + .74 * s, y + .11 * s, z + 14), P(x + .16 * s, y + .11 * s, z + 14)], "#FFD166", 'opacity=".8"'))
    o.append(poly([P(x + .16 * s, y + .11 * s, z + 18), P(x + .58 * s, y + .11 * s, z + 18),
                   P(x + .58 * s, y + .11 * s, z + 20), P(x + .16 * s, y + .11 * s, z + 20)], "#9EE6C4", 'opacity=".8"'))
    return "".join(o)


def mug(x, y, z, c="#F2735A"):
    sx, sy = P(x, y, z)
    return (f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="7" ry="4" fill="{c}"/>'
            f'<path d="M {sx - 7:.1f} {sy:.1f} v 9 a 7 4 0 0 0 14 0 v -9" fill="{c}"/>'
            f'<ellipse cx="{sx:.1f}" cy="{sy + 9:.1f}" rx="7" ry="3.4" fill="#FFFFFF" opacity=".35"/>')


def papers(x, y, z, c="#FFFFFF"):
    return poly([P(x, y, z), P(x + .85, y, z), P(x + .85, y + .6, z), P(x, y + .6, z)], c, 'opacity=".92" stroke="#E8DCCF"') + \
           poly([P(x + .05, y + .05, z + .4), P(x + .5, y + .05, z + .4), P(x + .5, y + .05, z + .5), P(x + .05, y + .05, z + .5)], "#C9BFB4")


def round_table(x, y, r=1.6, h=46, top="#F4CE9B", side="#D59C63", leg="#B57C48"):
    o = []
    sx, sy = P(x, y)
    o.append(floor_ellipse(x, y, r, r, "#B07B4E", 'opacity=".16"'))
    # 다리
    o.append(f'<path d="M {sx - 6:.1f} {sy - h + 6:.1f} L {sx + 6:.1f} {sy - h + 6:.1f} L {sx + 4:.1f} {sy + 2:.1f} L {sx - 4:.1f} {sy + 2:.1f} Z" fill="{leg}"/>')
    o.append(f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="22" ry="10" fill="{leg}" opacity=".75"/>')
    # 상판
    o.append(f'<path d="M {sx - r * 30:.1f} {sy - h:.1f} a {r * 30:.1f} {r * 15:.1f} 0 0 0 {r * 60:.1f} 0 '
             f'v 7 a {r * 30:.1f} {r * 15:.1f} 0 0 1 {-r * 60:.1f} 0 Z" fill="{side}"/>')
    o.append(f'<ellipse cx="{sx:.1f}" cy="{sy - h:.1f}" rx="{r * 30:.1f}" ry="{r * 15:.1f}" fill="{top}"/>')
    o.append(f'<ellipse cx="{sx:.1f}" cy="{sy - h - 1:.1f}" rx="{r * 22:.1f}" ry="{r * 11:.1f}" fill="#FFFFFF" opacity=".16"/>')
    return "".join(o)


def stool(x, y, c="#F2A3B6", c2="#DC8B9F"):
    sx, sy = P(x, y)
    return (f'<ellipse cx="{sx:.1f}" cy="{sy + 2:.1f}" rx="14" ry="6" fill="#B07B4E" opacity=".14"/>'
            f'<path d="M {sx - 12:.1f} {sy - 26:.1f} L {sx + 12:.1f} {sy - 26:.1f} L {sx + 16:.1f} {sy - 2:.1f} L {sx - 16:.1f} {sy - 2:.1f} Z" fill="{c2}"/>'
            f'<ellipse cx="{sx:.1f}" cy="{sy - 26:.1f}" rx="12" ry="6" fill="{c}"/>')


def sofa(x, y, w=1.5, d=3.0, c="#F6B7C6", c2="#E89CAF", c3="#FFD3DE"):
    o = [box(x, y, w, d, 34, 0, c3, c, c2)]
    o.append(box(x, y, .55, d, 62, 0, c, c2, "#D6859A"))                 # 등받이(벽 쪽)
    o.append(box(x, y, w, .34, 46, 0, c, c2, "#D6859A"))                 # 팔걸이
    o.append(box(x, y + d - .34, w, .34, 46, 0, c, c2, "#D6859A"))
    for k in range(2):
        yy = y + .45 + k * 1.15
        o.append(box(x + .6, yy, w - .7, 1.0, 12, 34, c3, c3, c))
    return "".join(o)


def shelf_on_wall(side, t0, t1, z, depth=0.42, c="#E8B782"):
    """짧은 벽 선반 + 위에 소품"""
    o = []
    o.append(wall_rect(side, t0, t1, z, z + 8, c))
    o.append(wall_rect(side, t0, t1, z - 4, z, "#C98F58"))
    return "".join(o)


def books_on_shelf(x0, x1, z, colors):
    o = []
    w = (x1 - x0) / len(colors)
    for i, c in enumerate(colors):
        hh = 22 + (i * 7) % 14
        o.append(box(x0 + i * w + .02, .08, w - .06, .34, hh, z, c, c, "#00000022" if False else c))
    return "".join(o)


def cat(x, y, c="#FFD166", c2="#F0B93D"):
    sx, sy = P(x, y)
    return (f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="26" ry="10" fill="#B07B4E" opacity=".14"/>'
            f'<ellipse cx="{sx:.1f}" cy="{sy - 10:.1f}" rx="24" ry="13" fill="{c}"/>'
            f'<ellipse cx="{sx - 14:.1f}" cy="{sy - 16:.1f}" rx="13" ry="11" fill="{c}"/>'
            f'<path d="M {sx - 24:.1f} {sy - 24:.1f} l 5 -9 4 8 Z" fill="{c2}"/>'
            f'<path d="M {sx - 9:.1f} {sy - 25:.1f} l 5 -9 4 8 Z" fill="{c2}"/>'
            f'<path d="M {sx - 19:.1f} {sy - 16:.1f} q 3 3 6 0" fill="none" stroke="#7A5A2A" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M {sx - 11:.1f} {sy - 16:.1f} q 3 3 6 0" fill="none" stroke="#7A5A2A" stroke-width="1.6" stroke-linecap="round"/>'
            f'<path d="M {sx + 16:.1f} {sy - 8:.1f} q 14 2 12 -10" fill="none" stroke="{c2}" stroke-width="6" stroke-linecap="round"/>')


def floor_lamp(x, y, c="#F4CE9B"):
    sx, sy = P(x, y)
    return (f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="16" ry="7" fill="#B07B4E" opacity=".14"/>'
            f'<ellipse cx="{sx:.1f}" cy="{sy:.1f}" rx="13" ry="6" fill="#C98F58"/>'
            f'<line x1="{sx:.1f}" y1="{sy - 4:.1f}" x2="{sx:.1f}" y2="{sy - 96:.1f}" stroke="#B57C48" stroke-width="4"/>'
            f'<path d="M {sx - 26:.1f} {sy - 96:.1f} L {sx + 26:.1f} {sy - 96:.1f} L {sx + 19:.1f} {sy - 132:.1f} L {sx - 19:.1f} {sy - 132:.1f} Z" fill="{c}"/>'
            f'<ellipse cx="{sx:.1f}" cy="{sy - 132:.1f}" rx="19" ry="7" fill="#FFE7BE"/>'
            f'<ellipse cx="{sx:.1f}" cy="{sy - 96:.1f}" rx="26" ry="8" fill="#FFE7BE" opacity=".95"/>')


def defs():
    return f'''<defs>
  <linearGradient id="grad-mari" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#A9E2F8"/><stop offset="1" stop-color="#6FBEE0"/></linearGradient>
  <linearGradient id="grad-marini" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#FFC7D6"/><stop offset="1" stop-color="#FA9CB6"/></linearGradient>
  <linearGradient id="grad-mari2" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#B6EED3"/><stop offset="1" stop-color="#77D3A7"/></linearGradient>
  <radialGradient id="spotGrad" cx="50%" cy="50%" r="50%">
    <stop offset="0" stop-color="#FFF3C4" stop-opacity=".95"/><stop offset="1" stop-color="#FFF3C4" stop-opacity="0"/></radialGradient>
  <linearGradient id="sky" x1="0" y1="0" x2="0" y2="1">
    <stop offset="0" stop-color="#BFE6FA"/><stop offset="1" stop-color="#EAF7FF"/></linearGradient>
  <linearGradient id="beam" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFF2C4" stop-opacity=".55"/><stop offset="1" stop-color="#FFF2C4" stop-opacity="0"/></linearGradient>
  <linearGradient id="wallL" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FFF9F1"/><stop offset="1" stop-color="#FDEFE0"/></linearGradient>
  <linearGradient id="wallR" x1="0" y1="0" x2="1" y2="1">
    <stop offset="0" stop-color="#FBEEE0"/><stop offset="1" stop-color="#F3E0CE"/></linearGradient>
  <filter id="soft" x="-30%" y="-30%" width="160%" height="160%">
    <feDropShadow dx="0" dy="6" stdDeviation="9" flood-color="#8B5E3C" flood-opacity=".16"/></filter>
  <clipPath id="winClip">{"".join([])}</clipPath>
</defs>'''


def build():
    o = [f'<svg class="office-svg" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" role="img" '
         f'aria-label="세 명의 AI 비서가 일하는 아이소메트릭 오피스">']
    o.append(defs())

    # 바닥 그림자 (다이오라마 아래)
    o.append(f'<ellipse cx="450" cy="560" rx="360" ry="120" fill="#C79A6B" opacity=".13" filter="url(#soft)"/>')

    # ── 바닥 판자
    o.append(poly([P(0, 0), P(ROOM, 0), P(ROOM, ROOM), P(0, ROOM)], "#E7B884"))
    for i in range(ROOM):
        c = "#E7B884" if i % 2 == 0 else "#DFAE79"
        o.append(poly([P(i, 0), P(i + 1, 0), P(i + 1, ROOM), P(i, ROOM)], c))
    for i in range(ROOM):
        start = (i * 7) % 5
        for j in range(start, ROOM, 4):
            a, b = P(i, j), P(i + 1, j)
            o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#C79A6B" stroke-width="1.2" opacity=".45"/>')
    for i in range(ROOM + 1):
        a, b = P(i, 0), P(i, ROOM)
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#C1895B" stroke-width="1.4" opacity=".35"/>')

    # 바닥 두께(다이오라마 단면)
    t = 16
    o.append(poly([P(0, ROOM), P(ROOM, ROOM), (P(ROOM, ROOM)[0], P(ROOM, ROOM)[1] + t), (P(0, ROOM)[0], P(0, ROOM)[1] + t)], "#B98455"))
    o.append(poly([P(ROOM, 0), P(ROOM, ROOM), (P(ROOM, ROOM)[0], P(ROOM, ROOM)[1] + t), (P(ROOM, 0)[0], P(ROOM, 0)[1] + t)], "#A67143"))

    # ── 벽
    o.append(poly([P(0, 0), P(0, ROOM), P(0, ROOM, WALL_H), P(0, 0, WALL_H)], "url(#wallL)"))
    o.append(poly([P(0, 0), P(ROOM, 0), P(ROOM, 0, WALL_H), P(0, 0, WALL_H)], "url(#wallR)"))
    # 벽 상단 몰딩
    o.append(poly([P(0, 0, WALL_H), P(0, ROOM, WALL_H), P(0, ROOM, WALL_H - 7), P(0, 0, WALL_H - 7)], "#F6E4D2"))
    o.append(poly([P(0, 0, WALL_H), P(ROOM, 0, WALL_H), P(ROOM, 0, WALL_H - 7), P(0, 0, WALL_H - 7)], "#EFDAC5"))
    # 걸레받이
    o.append(poly([P(0, 0), P(0, ROOM), P(0, ROOM, 14), P(0, 0, 14)], "#F3E1CE"))
    o.append(poly([P(0, 0), P(ROOM, 0), P(ROOM, 0, 14), P(0, 0, 14)], "#EBD5BE"))

    # ── 왼쪽 벽: 창문
    wy0, wy1, wz0, wz1 = 2.3, 7.1, 92, 208
    glass = [wall_pt("left", wy0, wz0), wall_pt("left", wy1, wz0), wall_pt("left", wy1, wz1), wall_pt("left", wy0, wz1)]
    o.append(wall_rect("left", wy0 - .22, wy1 + .22, wz0 - .22, wz1 + .22, "#FFFFFF"))
    o.append(f'<clipPath id="winClipP"><polygon points="{pts(glass)}"/></clipPath>')
    o.append(poly(glass, "url(#sky)"))
    gx0 = min(p[0] for p in glass) - 40
    gy0 = min(p[1] for p in glass) - 40
    o.append(f'<g clip-path="url(#winClipP)">')
    o.append(f'<rect x="{gx0:.1f}" y="{gy0:.1f}" width="260" height="220" fill="url(#sky)"/>')
    o.append(f'<circle cx="{gx0 + 40:.1f}" cy="{gy0 + 34:.1f}" r="17" fill="#FFE9A8"/>')
    o.append(f'<ellipse cx="{gx0 + 96:.1f}" cy="{gy0 + 40:.1f}" rx="26" ry="12" fill="#FFFFFF" opacity=".9"/>')
    o.append(f'<ellipse cx="{gx0 + 120:.1f}" cy="{gy0 + 30:.1f}" rx="18" ry="10" fill="#FFFFFF" opacity=".8"/>')
    o.append(f'<ellipse cx="{gx0 + 130:.1f}" cy="{gy0 + 130:.1f}" rx="34" ry="26" fill="#8FCF9A"/>')
    o.append(f'<ellipse cx="{gx0 + 178:.1f}" cy="{gy0 + 142:.1f}" rx="26" ry="20" fill="#7BC489"/>')
    o.append(f'<rect x="{gx0:.1f}" y="{gy0 + 150:.1f}" width="260" height="60" fill="#9AD3A4"/>')
    o.append(f'<rect x="{gx0:.1f}" y="{gy0 + 168:.1f}" width="260" height="42" fill="#7BBD88" opacity=".8"/>')
    o.append("</g>")
    # 창틀 살
    for frac in (1 / 3, 2 / 3):
        ty = wy0 + (wy1 - wy0) * frac
        a, b = wall_pt("left", ty, wz0), wall_pt("left", ty, wz1)
        o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#FFFFFF" stroke-width="4"/>')
    a, b = wall_pt("left", wy0, (wz0 + wz1) / 2), wall_pt("left", wy1, (wz0 + wz1) / 2)
    o.append(f'<line x1="{a[0]:.1f}" y1="{a[1]:.1f}" x2="{b[0]:.1f}" y2="{b[1]:.1f}" stroke="#FFFFFF" stroke-width="4"/>')
    # 창턱 + 커튼
    o.append(wall_rect("left", wy0 - .3, wy1 + .3, wz0 - 12, wz0, "#F0DCC6"))
    o.append(wall_path("left", [(wy0 - .5, wz1 + 14), (wy0 + .3, wz1 + 6), (wy0 + .5, wz0 - 4), (wy0 - .4, wz0 + 2)], "#F8C1CE"))
    o.append(wall_path("left", [(wy1 + .5, wz1 + 14), (wy1 - .3, wz1 + 6), (wy1 - .5, wz0 - 4), (wy1 + .4, wz0 + 2)], "#F8C1CE"))

    # 빛줄기
    o.append(poly([P(0, wy0, wz0), P(0, wy1, wz0), P(3.2, wy1 + 1.6, 0), P(2.4, wy0 - 1.2, 0)], "url(#beam)"))

    # ── 왼쪽 벽 소품: 메모판
    o.append(wall_rect("left", .8, 2.0, 150, 196, "#FFFFFF", 'opacity=".9"'))
    for k, c in enumerate(("#FFD166", "#9EE6C4", "#FFB3C7")):
        o.append(wall_rect("left", .92 + k * .36, 1.22 + k * .36, 158 + (k % 2) * 8, 176 + (k % 2) * 8, c, 'opacity=".95"'))
    # 선반 + 화분
    o.append(shelf_on_wall("left", 8.5, 10.7, 152))
    o.append(wall_ellipse("left", 9.0, 160, .16, 8, "#E8875F"))
    o.append(wall_ellipse("left", 9.0, 172, .13, 12, "#7BC489"))
    o.append(wall_ellipse("left", 10.1, 160, .16, 8, "#F19B74"))
    o.append(wall_ellipse("left", 10.1, 170, .12, 10, "#6FBE79"))

    # ── 오른쪽 벽: 책장 (x 1.05~3.75)
    bx0, bx1 = 1.05, 3.75
    o.append(box(bx0, 0, bx1 - bx0, .5, 152, 0, "#F0C48E", "#D9A468", "#C68F55"))
    for row in range(3):
        z = 8 + row * 48
        o.append(wall_rect("right", bx0 + .1, bx1 - .1, z + 34, z + 41, "#E3B37C"))
        cols = [("#F2735A", "#FFD166", "#8FD3F4"), ("#9EE6C4", "#FFB3C7", "#FFD166", "#C9B6FF"),
                ("#8FD3F4", "#FFD166", "#F2735A", "#9EE6C4", "#FFB3C7")][row]
        o.append(books_on_shelf(bx0 + .18, bx1 - .18, z + 41, cols))
    # 화분 하나 책장 위
    o.append(wall_ellipse("right", 3.3, 162, .2, 9, "#E8875F"))
    o.append(wall_ellipse("right", 3.3, 174, .16, 12, "#7BC489"))

    # 시계
    o.append(wall_ellipse("right", 5.6, 172, .9, 26, "#FFFFFF", 'filter="url(#soft)"'))
    o.append(wall_ellipse("right", 5.6, 172, .74, 21, "#FFF6E7"))
    c0 = wall_pt("right", 5.6, 172)
    o.append(f'<circle cx="{c0[0]:.1f}" cy="{c0[1]:.1f}" r="2.6" fill="#3B2E2A"/>')
    o.append(f'<line x1="{c0[0]:.1f}" y1="{c0[1]:.1f}" x2="{c0[0] + 7:.1f}" y2="{c0[1] - 4:.1f}" stroke="#7A6A63" stroke-width="2" stroke-linecap="round"/>')
    o.append(f'<line x1="{c0[0]:.1f}" y1="{c0[1]:.1f}" x2="{c0[0] - 2:.1f}" y2="{c0[1] - 10:.1f}" stroke="#3B2E2A" stroke-width="2.4" stroke-linecap="round"/>')

    # 액자 (오른쪽 벽 오른편)
    o.append(wall_rect("right", 9.8, 11.5, 118, 176, "#FFFFFF", 'filter="url(#soft)"'))
    o.append(wall_rect("right", 9.95, 11.35, 128, 166, "#FDE6D3"))
    o.append(wall_ellipse("right", 10.65, 152, .42, 12, "#F2735A", 'opacity=".55"'))
    o.append(wall_ellipse("right", 10.65, 142, .26, 8, "#FFD166", 'opacity=".8"'))
    o.append(wall_rect("right", 9.95, 11.35, 128, 133, "#9EE6C4", 'opacity=".55"'))

    # ══ 장면 조립 (뒤 → 앞 순서)
    # 1) 뒤쪽 벽가 소품
    o.append(plant(.95, 1.15, .95))
    o.append(plant(11.3, 1.4, .85))

    # 2) 마린이 (뒤 가운데)
    c2 = (5.5, .55, 78)                      # 캐릭터 발 좌표 + 화면 보정
    d2 = (5.45, 1.75)
    o.append(character(P(*c2[:2])[0], P(*c2[:2])[1] - 42,
                       "marini", "#FA9CB6", "#FFF0F4", "#FF8FAE", "#FF7FA0", acc_marini))
    o.append(desk(*d2))
    o.append(laptop(d2[0] + .52, d2[1] + .3, 62, .9, "#FFB3C7"))
    o.append(mug(d2[0] + 1.72, d2[1] + .55, 72, "#8FD3F4"))
    o.append(papers(d2[0] + .32, d2[1] + 1.02, 72))

    # 3) 마리마리 (왼쪽)
    d1 = (1.85, 4.35)
    cpx, cpy = P(d1[0] + 1.25, d1[1] - 1.0)
    o.append(character(cpx, cpy - 42,
                       "mari", "#6FBEE0", "#EAF8FF", "#FFA9C0", "#FFC94A", acc_mari))
    o.append(desk(*d1))
    o.append(laptop(d1[0] + .42, d1[1] + .28, 62, .9, "#8FD3F4"))
    o.append(mug(d1[0] + 1.6, d1[1] + .5, 72))
    o.append(papers(d1[0] + .28, d1[1] + 1.0, 72))

    # 4) 마리마리2 (오른쪽)
    d3 = (8.5, 4.15)
    c3x, c3y = P(d3[0] + 1.25, d3[1] - 1.0)
    o.append(character(c3x, c3y - 42,
                       "mari2", "#77D3A7", "#EAFBF2", "#FFB3C7", "#F2735A", acc_mari2))
    o.append(desk(*d3))
    o.append(laptop(d3[0] + .42, d3[1] + .3, 62, .9, "#9EE6C4"))
    o.append(mug(d3[0] + 1.76, d3[1] + .5, 72, "#FFD166"))
    o.append(papers(d3[0] + .28, d3[1] + 1.02, 72))

    # 5) 소파 (왼쪽 앞)
    o.append(sofa(.75, 7.9, 1.5, 3.0))

    # 6) 러그 + 원탁
    o.append(floor_ellipse(5.85, 7.0, 2.55, 1.28, "#EFC4A6", 'opacity=".95"'))
    o.append(floor_ellipse(5.85, 7.0, 2.3, 1.15, "#FBE6D5"))
    o.append(floor_ellipse(5.85, 7.0, 1.62, .81, "#F5D2B9", 'opacity=".9"'))
    o.append(floor_ellipse(5.85, 7.0, 1.05, .52, "#FBE6D5", 'opacity=".85"'))
    o.append(round_table(5.85, 7.0, 1.45, 46))
    o.append(plant(5.3, 6.95, .5))
    o.append(mug(6.3, 6.85, 46, "#9EE6C4"))
    o.append(stool(4.75, 7.95))
    o.append(stool(6.95, 6.1))

    # 7) 스탠드 · 협탁
    o.append(floor_lamp(2.35, 9.55))
    o.append(box(.85, 11.1, 1.15, .95, 32, 0, "#F4CE9B", "#D59C63", "#C0864F"))
    o.append(plant(1.4, 11.55, .45))

    # 8) 앞쪽 소품
    o.append(cat(7.3, 9.55))
    o.append(plant(11.35, 6.1, 1.0))
    o.append(box(9.6, 10.15, 1.05, .85, 38, 0, "#F2C68E", "#DDA76C", "#CB9159"))
    o.append(box(9.74, 10.24, .78, .66, 20, 38, "#FFD166", "#F0B93D", "#DCA42F"))
    for k, col in enumerate(("#FFB3C7", "#9EE6C4")):
        o.append(f'<rect x="{0:.1f}" y="{0:.1f}" width="0" height="0" fill="{col}"/>')

    o.append("</svg>")
    return "".join(o)


if __name__ == "__main__":
    here = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    svg = build()
    out = os.path.join(here, "office-room.svg")
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(svg)
    print("wrote", out, len(svg), "bytes")
    if "--png" in sys.argv:
        try:
            import resvg_py
            png = os.path.join(here, "..", "..", "tmp", "office-preview.png")
            os.makedirs(os.path.dirname(png), exist_ok=True)
            data = resvg_py.svg_to_bytes(svg_string=svg, width=900, height=700, background="#FDF7F0")
            with open(png, "wb") as fh2:
                fh2.write(bytes(data))
            print("png", os.path.abspath(png))
        except Exception as exc:  # noqa
            print("png failed:", exc)
