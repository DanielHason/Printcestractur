#!/usr/bin/env python3
"""Quick linear stress and sag estimate for one STL part.

Usage:
  python3 fem_check.py shelf.stl --fix x0 y0 z0 x1 y1 z1 --load x0 y0 z0 x1 y1 z1 \
      --force 0 0 -20 --modulus 1000 --strength 23 [--voxel 2]

--fix and --load are boxes in the file's own coordinates (mm). Every part of the model inside a
--fix box is held still; the --force (newtons, x y z) is spread over the model inside the --load box.
Repeat --fix for more supports. 1 kg is about 9.81 N.

It assumes solid, uniform, small-deflection material, so use a reduced modulus for infill parts.
Needs numpy and scipy, and design-qc/scripts/mesh_check.py from the same package.
"""
import argparse
import pathlib
import sys

import numpy as np
import scipy.sparse as sp
import scipy.sparse.linalg as sl

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "design-qc" / "scripts"))
try:
    from mesh_check import load_mesh, voxelize
except ImportError:
    sys.exit("fem_check.py needs design-qc/scripts/mesh_check.py next to the strength-check skill")

CORNER = np.array([[0, 0, 0], [1, 0, 0], [1, 1, 0], [0, 1, 0], [0, 0, 1], [1, 0, 1], [1, 1, 1], [0, 1, 1]])


def _strain(q, inc):
    """Strain matrix (6x24) of a unit cube element, plus 9 bubble modes that remove bending lock."""
    p = CORNER * 2 - 1.
    grad = [[p[a, i] * np.prod([1 + p[a, j] * q[j] for j in range(3) if j != i]) / 4 for i in range(3)] for a in range(8)]
    if inc:
        grad = [[-4 * q[i] if i == m else 0. for i in range(3)] for m in range(3)]
    b = np.zeros((6, 3 * len(grad)))
    for a, (x, y, z) in enumerate(grad):
        b[:, 3 * a:3 * a + 3] = [[x, 0, 0], [0, y, 0], [0, 0, z], [y, x, 0], [0, z, y], [z, 0, x]]
    return b


def element(nu=.38):
    c = np.zeros((6, 6))
    c[:3, :3] = nu / ((1 + nu) * (1 - 2 * nu))
    c[range(3), range(3)] += 1 / (1 + nu)
    c[range(3, 6), range(3, 6)] = 1 / (2 * (1 + nu))
    g = 1 / np.sqrt(3)
    kuu, kua, kaa = np.zeros((24, 24)), np.zeros((24, 9)), np.zeros((9, 9))
    for q in ((x, y, z) for x in (-g, g) for y in (-g, g) for z in (-g, g)):
        b, w = _strain(q, False), _strain(q, True)
        kuu += b.T @ c @ b / 8
        kua += b.T @ c @ w / 8
        kaa += w.T @ c @ w / 8
    return kuu - kua @ np.linalg.solve(kaa, kua.T), c @ _strain((0, 0, 0), False)


def solve(solid, h, modulus, fixed, force_total, loaded):
    """fixed/loaded take node positions (n,3, mm from the grid origin) and return a mask."""
    vox = np.argwhere(solid)
    shape = np.array(solid.shape) + 1
    nodes, el = np.unique(np.ravel_multi_index((vox[:, None] + CORNER).reshape(-1, 3).T, shape), return_inverse=True)
    el = el.reshape(-1, 8)
    pos = np.stack(np.unravel_index(nodes, shape), 1)
    fix, on = fixed(pos * h), loaded(pos * h)
    if fix.sum() < 3 or not (on & ~fix).any():
        raise ValueError("the --fix or --load box does not touch the part")
    on &= ~fix
    n3 = 3 * len(pos)
    f = np.zeros((len(pos), 3))
    f[on] = np.array(force_total, float) / on.sum()
    ke, stress = element()
    dof = (3 * el[:, :, None] + np.arange(3)).reshape(-1, 24)
    a = sp.csr_matrix((n3, n3))
    for s in range(0, len(el), 40000):
        d = dof[s:s + 40000]
        a = a + sp.coo_matrix((np.tile(ke.ravel() * modulus * h, len(d)),
                               (np.repeat(d, 24, 1).ravel(), np.tile(d, (1, 24)).ravel())), (n3, n3)).tocsr()
    free = np.repeat(~fix, 3).astype(float)
    mask = sp.diags(free)
    a = (mask @ a @ mask + sp.diags((1 - free) * a.diagonal().mean())).tocsr()
    # coarse level: rigid motion of blocks of nodes, so slender parts converge
    key = np.unique(pos // 4, axis=0, return_inverse=True)[1].ravel()
    nb = key.max() + 1
    centre = np.stack([np.bincount(key, pos[:, i]) / np.bincount(key) for i in range(3)], 1)
    x = (pos - centre[key]) / 4
    n, one = np.arange(len(pos)), np.ones(len(pos))
    modes = [(0, 0, one), (1, 1, one), (2, 2, one), (3, 1, -x[:, 2]), (3, 2, x[:, 1]),
             (4, 0, x[:, 2]), (4, 2, -x[:, 0]), (5, 0, -x[:, 1]), (5, 1, x[:, 0])]
    p = mask @ sp.csr_matrix((np.concatenate([m[2] for m in modes]),
                              (np.concatenate([3 * n + m[1] for m in modes]),
                               np.concatenate([6 * key + m[0] for m in modes]))), (n3, 6 * nb))
    coarse = (p.T @ a @ p).tocsc()
    lu = sl.splu((coarse + sp.identity(6 * nb) * coarse.diagonal().max() * 1e-9).tocsc())
    inv = 1 / a.diagonal()
    b = (f.ravel() * free)
    u, info = sl.cg(a, b, rtol=1e-6, maxiter=5000,
                    M=sl.LinearOperator((n3, n3), lambda r: .7 * inv * r + p @ lu.solve(p.T @ r)))
    if info:
        raise RuntimeError("solver did not converge: do not quote a result; try a coarser --voxel")
    u = u.reshape(-1, 3)
    s = u[el].reshape(-1, 24) @ stress.T * modulus / h
    mises = np.sqrt(.5 * ((s[:, 0] - s[:, 1]) ** 2 + (s[:, 1] - s[:, 2]) ** 2 + (s[:, 2] - s[:, 0]) ** 2)
                    + 3 * (s[:, 3:] ** 2).sum(1))
    return np.linalg.norm(u, axis=1).max(), mises, (vox + .5) * h


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("stl")
    ap.add_argument("--fix", nargs=6, type=float, action="append", required=True)
    ap.add_argument("--load", nargs=6, type=float, required=True)
    ap.add_argument("--force", nargs=3, type=float, required=True)
    ap.add_argument("--modulus", type=float, default=1000, help="MPa, after allowing for infill")
    ap.add_argument("--strength", type=float, default=20, help="MPa, across layers unless you know better")
    ap.add_argument("--voxel", type=float)
    a = ap.parse_args()
    tri = load_mesh(a.stl)
    lo, hi = tri.reshape(-1, 3).min(0), tri.reshape(-1, 3).max(0)
    h = a.voxel or max(.5, float(((hi - lo).prod() / 3e5) ** (1 / 3)))
    solid, origin = voxelize(tri, h)

    def inside(box):
        b0, b1 = np.minimum(box[:3], box[3:]) - h / 2, np.maximum(box[:3], box[3:]) + h / 2
        return lambda x: ((x + origin >= b0) & (x + origin <= b1)).all(1)
    try:
        sag, mises, where = solve(solid, h, a.modulus, lambda x: np.any([inside(b)(x) for b in a.fix], 0),
                                  a.force, inside(a.load))
    except (ValueError, RuntimeError) as err:
        sys.exit(f"No result: {err}")
    peak = np.percentile(mises, 99.8)
    spot = where[np.argmax(mises)] + origin
    print(f"voxel {h:.2f} mm, {solid.sum()} elements")
    print(f"instant sag {sag:.2f} mm; allow about {3 * sag:.1f} mm over time under constant load")
    print(f"stress {peak:.1f} MPa (99.8th percentile), highest near {', '.join(f'{v:.0f}' for v in spot)}")
    print(f"safety factor {a.strength / max(peak, 1e-9):.1f} against {a.strength:g} MPa")
    if min(solid.any((1, 2)).sum(), solid.any((0, 2)).sum(), solid.any((0, 1)).sum()) < 3:
        print("note: the part is under 3 voxels thick in one direction; repeat with a smaller --voxel")


if __name__ == "__main__":
    main()
