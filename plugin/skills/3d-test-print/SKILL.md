---
name: "3d-test-print"
description: "Plans small, quick test prints that prove fit and joints before large parts are printed. Use before any long or expensive print, when sizes are estimated, when a new filament or joint is used, or when someone types /3d-test-print or asks what to print first."
---

# Test print

1. List what could make the big print useless: estimated sizes, new joints, new material, visible finish.
2. With `measure-and-fit`, design the smallest piece that answers each question. Aim for under an hour each and all on one plate.
3. Cut test pieces from the real model with `fusion-expert`, so they stay true to it. Mark each with its value in raised text, at least 0.6 mm high.
4. Use the final material, nozzle, orientation and profile.
5. Check the test files with the mesh check in `design-qc`.
6. Give the user a result card to fill in:

| Piece | What to try | Good | Record |
|---|---|---|---|
| Example: corner gauge | Lay it on the corner | No light gap, no force | Gap in mm, or "fits" |

7. When the results arrive, continue with `3d-feedback`.

Do not release the big parts until the tests that guard critical sizes have passed.
