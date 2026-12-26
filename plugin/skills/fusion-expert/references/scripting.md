# Scripting Fusion

Lessons from long scripted builds, in the order they tend to bite.

## Sessions and long builds

- Connector calls time out long before a big build ends. Start the build, return at once, write progress to a log kept in memory, and poll it with short read-only calls.
- Split checks into small calls. One huge check can time out and leave no result.
- An open command dialog, such as Move/Copy, blocks scripts that change the model. Read-only scripts still work. Ask the user to close it.
- Keep the build source in one place and patch it, so every version can be rebuilt from scratch.
- Save before heavy rebuilds. If the connector stops answering, do not repeat a change blindly: first read the document to see whether it happened.

## Units and parameters

- The API works in centimetres and radians. User-facing expressions can say `mm`.
- Unit names cannot be parameter names. `W` (watt) and `H` (henry) fail; use `body_w` and `body_h`.
- Build in dependency order: create a parameter before any expression that uses it.

## Sketches

- Lines drawn exactly horizontal, vertical or collinear can pick up automatic constraints, and later dimensions then fail with `VCS_SKETCH_OVER_CONSTRAINTS`. Draw points slightly off position with irregular offsets, remove automatic constraints, then dimension to the origin and verify the final positions.
- After dimensioning, read back every point. A sketch can solve to a mirrored shape without raising an error.
- On XZ planes, compute the sketch normal (`xDirection` × `yDirection`) before choosing an extrude direction. The sign often surprises.
- Set `isComputeDeferred = True` while adding many curves, then turn it off.
- For large hole grids, pattern one feature or cut with one combined tool body. Hundreds of separate cuts are slow.

## Fillets and booleans

- Fillet inner edges before outer ones.
- If a square cavity corner pokes through a rounded outer corner, the fillet fails. Round the cavity tool body first, then subtract it.
- When a large radius fails on a tangent chain, step down (16, 14, 12 mm) and report the value used. Never skip a fillet silently.
- Two bodies that touch at only one edge or point give bad geometry. Overlap them by 0.01 mm or more before joining.

## Checking by script

- `TemporaryBRepManager` can copy bodies, move them and intersect them without changing the design. Use it for clash checks at several positions along a movement.
- Test pairs whose bounding boxes overlap, and report the intersection volume. Under about 0.01 mm³ is contact, not a clash.
- Count bodies and lumps per component: a part split in two by a cut is easy to miss.
- Take screenshots from the front, back and underneath. Undersides hide most mistakes.
