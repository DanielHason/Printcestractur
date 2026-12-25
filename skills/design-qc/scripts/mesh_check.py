#!/usr/bin/env python3
"""Printability check for STL and 3MF files, in the orientation they are saved in.

Usage:  python3 mesh_check.py part.stl [more.stl folder/ ...] [--bed 256 256 260] [--min-wall 1.2]

Reports size, bed fit, watertightness, bed contact, steep overhang area, thin material and
flat unsupported spans. Needs numpy and scipy. Lengths are in mm, areas in cm2.
"""
import argparse
import pathlib
import sys
import xml.etree.ElementTree as ET
import zipfile

import numpy as np
from scipy import ndimage as nd


def load_mesh(path):
    """Return triangles as an (n, 3, 3) float array."""
    path = pathlib.Path(path)
    if path.suffix.lower() == ".3mf":
        return _load_3mf(path)
    raw = path.read_bytes()
    count = int.from_bytes(raw[80:84], "little") if len(raw) >= 84 else -1
    if len(raw) == 84 + 50 * count:
        kind = np.dtype([("n", "<f4", 3), ("v", "<f4", (3, 3)), ("a", "<u2")])
        return np.frombuffer(raw, kind, count, 84)["v"].astype(float)
    rows = [line.split()[1:4] for line in raw.decode("ascii", "ignore").splitlines()
            if line.strip().startswith("vertex")]
    if not rows or len(rows) % 3:
        raise ValueError("not a readable STL")
    return np.array(rows, float).reshape(-1, 3, 3)


def _load_3mf(path):
    parts = []
    with zipfile.ZipFile(path) as z:
        for name in z.namelist():
            if not name.endswith(".model"):
                continue
            for mesh in ET.fromstring(z.read(name)).iter("{*}mesh"):
                v = np.array([[float(p.get(a)) for a in "xyz"] for p in mesh.iter("{*}vertex")])
                t = np.array([[int(p.get(a)) for a in ("v1", "v2", "v3")] for p in mesh.iter("{*}triangle")])
                if len(t):
                    parts.append(v[t])
    if not parts:
        raise ValueError("no mesh found in the 3MF")
    if len(parts) > 1:
        print(f"note: {path.name} holds {len(parts)} meshes; plate positions are ignored, "
              "so export one part per file for reliable results", file=sys.stderr)
    return np.concatenate(parts)


def voxelize(tri, h):
    """Solid voxels by summing signed surface crossings along vertical rays."""
    tri = tri + np.array([1.37e-4, 2.11e-4, 0.73e-4])  # avoid rays that hit an edge exactly
    lo = tri.reshape(-1, 3).min(0)
    n = np.ceil((tri.reshape(-1, 3).max(0) - lo) / h).astype(int) + 1
    cross = np.zeros((n[0], n[1], n[2] + 1), np.int32)
    for a, b, c in tri:
        d = (b[0] - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (b[1] - a[1])
        if abs(d) < 1e-12:
            continue
        p0 = np.maximum(np.ceil((np.minimum(np.minimum(a, b), c)[:2] - lo[:2]) / h - .5), 0).astype(int)
        p1 = np.floor((np.maximum(np.maximum(a, b), c)[:2] - lo[:2]) / h - .5).astype(int)
        if (p1 < p0).any():
            continue
        x = lo[0] + (np.arange(p0[0], p1[0] + 1)[:, None] + .5) * h
        y = lo[1] + (np.arange(p0[1], p1[1] + 1)[None, :] + .5) * h
        u = ((x - a[0]) * (c[1] - a[1]) - (c[0] - a[0]) * (y - a[1])) / d
        v = ((b[0] - a[0]) * (y - a[1]) - (x - a[0]) * (b[1] - a[1])) / d
        i, j = np.nonzero((u >= 0) & (v >= 0) & (u + v <= 1))
        z = a[2] + u[i, j] * (b[2] - a[2]) + v[i, j] * (c[2] - a[2])
        k = np.clip(np.ceil((z - lo[2]) / h - .5).astype(int), 0, n[2])
        cross[i + p0[0], j + p0[1], k] += 1 if d < 0 else -1
    # non-zero winding, as slicers do, so overlapping solids merge instead of cancelling out
    return np.cumsum(cross[:, :, :-1], 2) != 0, lo


def is_watertight(tri):
    pts = np.round((tri - tri.reshape(-1, 3).min(0)) * 2000).astype(np.int64).reshape(-1, 3)
    ids = np.unique(pts, axis=0, return_inverse=True)[1].reshape(-1, 3)
    ids = ids[(ids[:, 0] != ids[:, 1]) & (ids[:, 1] != ids[:, 2]) & (ids[:, 0] != ids[:, 2])]
    edges = np.sort(np.concatenate([ids[:, [0, 1]], ids[:, [1, 2]], ids[:, [2, 0]]]), 1)
    return bool((np.unique(edges, axis=0, return_counts=True)[1] % 2 == 0).all())


def check(path, bed, min_wall):
    tri = load_mesh(path)
    tri = tri - tri.reshape(-1, 3).min(0)
    size = tri.reshape(-1, 3).max(0)
    normal = np.cross(tri[:, 1] - tri[:, 0], tri[:, 2] - tri[:, 0])
    area = np.linalg.norm(normal, axis=1) / 2
    if np.einsum("ij,ij->i", tri[:, 0], np.cross(tri[:, 1], tri[:, 2])).sum() < 0:
        normal = -normal
    nz = normal[:, 2] / np.maximum(2 * area, 1e-12)
    top = tri[:, :, 2].max(1)
    out = {
        "size": size, "watertight": is_watertight(tri),
        "fits": bool(size[2] <= bed[2] and (np.sort(size[:2]) <= np.sort(np.array(bed[:2]))).all()),
        "bed": area[(nz < -.99) & (top < .05)].sum() / 100,
        "steep": area[(nz < -.7082) & (top > .05)].sum() / 100, "spans": [],
    }
    h = max(.4, float((size.prod() / 2.5e7) ** (1 / 3)))
    solid, _ = voxelize(tri, h)
    pad = np.pad(solid, 3)
    core = nd.distance_transform_edt(pad) * h > min_wall / 2 - h * .25
    kept = pad & (nd.distance_transform_edt(~core) * h <= min_wall / 2 + h * .6)
    out["thin"] = 100 * (1 - kept.sum() / max(pad.sum(), 1))
    out["voxel"] = h
    for z in range(1, solid.shape[2]):
        new = solid[:, :, z] & ~nd.binary_dilation(solid[:, :, z - 1])
        if new.sum() * h * h < 8:
            continue
        held = solid[:, :, z] & solid[:, :, z - 1]
        dist = nd.distance_transform_edt(~held) * h if held.any() else np.full(new.shape, np.inf)
        label, count = nd.label(new)
        for i in range(1, count + 1):
            spot = label == i
            if spot.sum() * h * h > 8 and dist[spot].max() > 3:
                out["spans"].append((spot.sum() * h * h / 100, dist[spot].max(), z * h))
    out["spans"].sort(key=lambda s: -s[1])
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("paths", nargs="+")
    ap.add_argument("--bed", nargs=3, type=float, default=(256, 256, 260), metavar=("X", "Y", "Z"))
    ap.add_argument("--min-wall", type=float, default=1.2)
    args = ap.parse_args()
    files = []
    for p in map(pathlib.Path, args.paths):
        files += sorted(f for f in p.rglob("*") if f.suffix.lower() in (".stl", ".3mf")) if p.is_dir() else [p]
    bad = 0
    for f in files:
        try:
            r = check(f, args.bed, args.min_wall)
        except (OSError, ValueError, zipfile.BadZipFile, ET.ParseError) as err:
            print(f"FAIL  {f.name}: {err}")
            bad += 1
            continue
        fail = not (r["watertight"] and r["fits"])
        warn = r["thin"] > .5 or any(s[1] > 15 for s in r["spans"]) or r["bed"] < 1
        bad += fail
        print(f"{'FAIL' if fail else 'WARN' if warn else 'PASS'}  {f.name}: "
              f"{' x '.join(f'{v:.1f}' for v in r['size'])} mm, fits bed: {'yes' if r['fits'] else 'NO'}, "
              f"watertight: {'yes' if r['watertight'] else 'NO'}, bed contact {r['bed']:.1f} cm2, "
              f"overhang steeper than 45 deg {r['steep']:.1f} cm2, thinner than {args.min_wall} mm {r['thin']:.1f}% "
              f"(voxel {r['voxel']:.2f} mm)")
        for a, half, z in r["spans"][:4]:
            reach = "nothing below: needs support" if np.isinf(half) else f"reaches {half:.1f} mm from support"
            print(f"      flat underside at z={z:.1f} mm, {a:.1f} cm2, {reach}")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
