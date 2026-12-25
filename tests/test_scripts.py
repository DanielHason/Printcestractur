"""Self-checks for the bundled scripts. Run: python3 tests/test_scripts.py"""
import pathlib
import struct
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
MESH = ROOT / "skills/design-qc/scripts/mesh_check.py"
FEM = ROOT / "skills/strength-check/scripts/fem_check.py"
FACES = [(0, 2, 1), (0, 3, 2), (4, 5, 6), (4, 6, 7), (0, 1, 5), (0, 5, 4), (1, 2, 6), (1, 6, 5),
         (2, 3, 7), (2, 7, 6), (3, 0, 4), (3, 4, 7)]


def box(x, y, z, at=(0, 0, 0)):
    c = [(a + at[0], b + at[1], d + at[2]) for d in (0, z) for a, b in ((0, 0), (x, 0), (x, y), (0, y))]
    return [[c[i] for i in f] for f in FACES]


def write(path, tris):
    data = b"".join(struct.pack("<12fH", 0, 0, 0, *(v for p in t for v in p), 0) for t in tris)
    path.write_bytes(bytes(80) + struct.pack("<I", len(tris)) + data)


def run(*args):
    r = subprocess.run([sys.executable, *map(str, args)], capture_output=True, text=True)
    return r.returncode, r.stdout + r.stderr


with tempfile.TemporaryDirectory() as d:
    d = pathlib.Path(d)
    write(d / "cube.stl", box(20, 20, 20))
    code, out = run(MESH, d / "cube.stl")
    assert code == 0 and "PASS" in out and "bed contact 4.0" in out, out
    write(d / "open.stl", box(20, 20, 20)[:-1])
    assert run(MESH, d / "open.stl")[0] == 1
    write(d / "large.stl", box(300, 20, 20))
    code, out = run(MESH, d / "large.stl")
    assert code == 1 and "fits bed: NO" in out, out
    # table with a 40 mm span between legs: farthest point is 20 mm from support
    write(d / "table.stl", box(5, 20, 20) + box(5, 20, 20, (45, 0, 0)) + box(50, 20, 5, (0, 0, 20.01)))
    code, out = run(MESH, d / "table.stl")
    assert "flat underside" in out and "WARN" in out, out
    # overlapping solids must merge: a rib sunk into both legs and the top removes the span
    write(d / "rib.stl", box(5, 20, 20) + box(5, 20, 20, (45, 0, 0)) + box(50, 20, 5, (0, 0, 19)) + box(44, 20, 22, (3, 0, 0)))
    code, out = run(MESH, d / "rib.stl")
    assert "PASS" in out and "flat underside" not in out, out
    # cantilever 100x10x10, 10 N at the tip, 1000 MPa: beam theory gives 4.0 mm and 6 MPa at the root
    write(d / "beam.stl", box(100, 10, 10))
    code, out = run(FEM, d / "beam.stl", "--fix", 0, 0, 0, 0, 10, 10, "--load", 100, 0, 0, 100, 10, 10,
                    "--force", 0, 0, -10, "--modulus", 1000, "--strength", 23, "--voxel", 1)
    sag = float(out.split("instant sag ")[1].split()[0])
    assert code == 0 and abs(sag - 4.0) < .25, out
    print(out)
print("All script checks passed")
