from pathlib import Path
import math

ASSETS = Path(__file__).resolve().parents[2] / "assets"
EDGE_R = 0.055


def norm(v):
    l = math.sqrt(sum(x * x for x in v))
    return tuple(x / l for x in v)


def sub(a, b):
    return tuple(x - y for x, y in zip(a, b))


def cross(a, b):
    return (
        a[1] * b[2] - a[2] * b[1],
        a[2] * b[0] - a[0] * b[2],
        a[0] * b[1] - a[1] * b[0],
    )


def add(a, b):
    return tuple(x + y for x, y in zip(a, b))


def mul(v, s):
    return tuple(x * s for x in v)


def beam(p, q, r=EDGE_R):
    """Треольная призма (8 треугольников) вдоль ребра p->q."""
    d = norm(sub(q, p))
    axis = min(range(3), key=lambda i: abs(d[i]))
    ref = [0.0, 0.0, 0.0]
    ref[axis] = 1.0
    n1 = norm(cross(d, ref))
    n2 = norm(cross(d, n1))
    ring_p, ring_q = [], []
    for k in range(3):
        ang = math.radians(90 + 120 * k)
        off = add(mul(n1, r * math.cos(ang)), mul(n2, r * math.sin(ang)))
        ring_p.append(add(p, off))
        ring_q.append(add(q, off))
    tris = []
    for i in range(3):
        j = (i + 1) % 3
        tris.append((ring_p[i], ring_p[j], ring_q[j]))
        tris.append((ring_p[i], ring_q[j], ring_q[i]))
    tris.append((ring_p[2], ring_p[1], ring_p[0]))
    tris.append((ring_q[0], ring_q[1], ring_q[2]))
    out = []
    mid = mul(add(p, q), 0.5)
    for t in tris:
        c = mul(add(add(t[0], t[1]), t[2]), 1 / 3)
        n = norm(cross(sub(t[1], t[0]), sub(t[2], t[0])))
        away = sub(c, mid)
        if abs(c[0] - p[0]) + abs(c[1] - p[1]) + abs(c[2] - p[2]) < 1e-9:
            away = d
        outward = away if abs(away[0]) + abs(away[1]) + abs(away[2]) > 1e-9 else d
        if sum(a * b for a, b in zip(n, outward)) < 0:
            t = (t[0], t[2], t[1])
            n = mul(n, -1)
        out.append((t, n))
    return out


def edges():
    s = 1.0
    corners = [(x, y, z) for x in (-s, s) for y in (-s, s) for z in (-s, s)]
    cube_edges = []
    for i in range(len(corners)):
        for j in range(i + 1, len(corners)):
            diff = sum(1 for a, b in zip(corners[i], corners[j]) if a != b)
            if diff == 1:
                cube_edges.append((corners[i], corners[j]))
    octa = [(s, 0, 0), (-s, 0, 0), (0, s, 0), (0, -s, 0), (0, 0, s), (0, 0, -s)]
    octa_edges = [
        (a, b)
        for i, a in enumerate(octa)
        for b in octa[i + 1:]
        if sum(x * y for x, y in zip(a, b)) == 0
    ]
    return cube_edges, octa_edges


def model():
    cube_edges, octa_edges = edges()
    tris = []
    for p, q in cube_edges + octa_edges:
        tris.extend(beam(p, q))
    return tris


def spin_svg(frames=16, dur=4.8, size=320):
    """SMIL-flipbook:16 кадров ортографической проекции, крутится в <img>."""
    import math
    cube, octa = edges()
    cx = cy = size / 2
    scale = size / 3.4
    tilt = math.radians(18)
    cos_p, sin_p = math.cos(tilt), math.sin(tilt)

    def proj(v, th):
        x, y, z = v
        x1 = x * math.cos(th) + z * math.sin(th)
        z1 = -x * math.sin(th) + z * math.cos(th)
        y2 = y * cos_p - z1 * sin_p
        return cx + x1 * scale, cy - y2 * scale

    def path(es, th, color, w):
        d = []
        for p, q in es:
            (x1, y1), (x2, y2) = proj(p, th), proj(q, th)
            d.append(f"M{x1:.1f},{y1:.1f}L{x2:.1f},{y2:.1f}")
        return (f'<path d="{" ".join(d)}" fill="none" stroke="{color}" '
                f'stroke-width="{w}" stroke-linecap="round"/>')

    groups = []
    for k in range(frames):
        th = k * math.tau / frames
        body = path(cube, th, "#61419A", 2.4) + path(octa, th, "#EF6747", 2.4)
        t1 = (k + 1) / frames
        if k == 0:
            anim = (f'<animate attributeName="opacity" calcMode="discrete" '
                    f'values="1;1;0" keyTimes="0;{t1:.4f};1" dur="{dur}s" '
                    f'repeatCount="indefinite"/>')
        else:
            t0 = k / frames
            anim = (f'<animate attributeName="opacity" calcMode="discrete" '
                    f'values="0;1;0" keyTimes="0;{t0:.4f};{t1:.4f}" dur="{dur}s" '
                    f'repeatCount="indefinite"/>')
        groups.append(f'<g opacity="0">{anim}{body}</g>')
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
        f'viewBox="0 0 {size} {size}" role="img">\n'
        f'<title>Каркас куба и октаэдра вращается:16 кадров проекции, SMIL-анимация в превью.</title>\n'
        f'<rect width="{size}" height="{size}" rx="16" fill="#FFF1D9"/>\n'
        + "\n".join(groups) + "\n</svg>\n"
    )


def fmt(x):
    v = round(x, 3)
    return "0.000" if v == 0 else f"{v:.3f}"


def main():
    tris = model()
    lines = ["solid frame_poly"]
    for (a, b, c), n in tris:
        lines.append(f"  facet normal {fmt(n[0])} {fmt(n[1])} {fmt(n[2])}")
        lines.append("    outer loop")
        for v in (a, b, c):
            lines.append(f"      vertex {fmt(v[0])} {fmt(v[1])} {fmt(v[2])}")
        lines.append("    endloop")
        lines.append("  endfacet")
    lines.append("endsolid frame_poly")
    out = ASSETS / "poly-frame.stl"
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"written {out} {out.stat().st_size} bytes, {len(tris)} facets")
    spin = ASSETS / "poly-frame-spin.svg"
    spin.write_text(spin_svg(), encoding="utf-8")
    print(f"written {spin} {spin.stat().st_size} bytes")


if __name__ == "__main__":
    main()
