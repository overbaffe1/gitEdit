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


def model():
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
    tris = []
    for p, q in cube_edges + octa_edges:
        tris.extend(beam(p, q))
    return tris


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


if __name__ == "__main__":
    main()
