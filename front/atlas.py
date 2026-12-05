"""Locator map: Natural Earth 1:110m land, equirectangular, with numbered pins."""
import json
import os
from pathlib import Path


def _land():
    here = Path(os.environ.get("NE_DIR", Path(__file__).resolve().parents[2]))
    return json.loads((here / "ne_110m_land.geojson").read_text(encoding="utf-8"))


def _xy(lon, lat, w, h):
    # crop to latitudes 75N..-50S, where the stories are
    return (lon + 180) / 360 * w, (75 - lat) / 125 * h


def world(pins, w=300, h=150):
    paths = []
    for feat in _land()["features"]:
        geom = feat["geometry"]
        polys = geom["coordinates"] if geom["type"] == "MultiPolygon" else [geom["coordinates"]]
        for poly in polys:
            ring = poly[0]
            if len(ring) < 8:
                continue
            pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in (_xy(lo, la, w, h) for lo, la in ring))
            paths.append(f'<polygon points="{pts}"/>')
    dots = []
    placed = []
    for n, (lon, lat), lead in pins:
        x, y = _xy(lon, lat, w, h)
        # nudge pins that would sit on top of one another
        for px, py in placed:
            if abs(px - x) < 11 and abs(py - y) < 11:
                y += 11
        placed.append((x, y))
        r = 7.5 if lead else 6.2
        fill = "#c8102e" if lead else "#14213d"
        dots.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{fill}" stroke="#fff" stroke-width="1.2"/>'
                    f'<text x="{x:.1f}" y="{y + 3.3:.1f}" text-anchor="middle" font-size="{8.6 if lead else 7.6}" '
                    f'font-family="Segoe UI" font-weight="700" fill="#fff">{n}</text>')
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg">'
            f'<rect width="{w}" height="{h}" fill="#dbe8f2"/>'
            f'<g fill="#b9cfa9" stroke="#93ad82" stroke-width="0.4">{"".join(paths)}</g>{"".join(dots)}</svg>')
