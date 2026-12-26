# Optional check tools

Two small programs that measure your exported files. The plugin works without them. With them, results are faster and the same every time.

- `mesh_check.py`: watertightness, bed fit, bed contact, overhangs, thin walls and unsupported spans
- `fem_check.py`: sag and stress of one part under a load. It needs `mesh_check.py` in the same folder

They need Python 3 with numpy and scipy. They only read the files you name, and send nothing anywhere.

**Use them with Claude:** download this folder, connect it to your chat, and ask Claude to use it for the check.

**Use them yourself:**

```
python3 mesh_check.py part.stl --bed 256 256 260
python3 fem_check.py shelf.stl --fix 0 0 0 0 100 40 --load 180 0 0 200 100 40 --force 0 0 -20 --modulus 1000 --strength 23
```

Add `--help` to see every option.
