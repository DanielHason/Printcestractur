---
name: "3d-qc-cycle"
description: "Runs QC on an existing 3D design, fixes what it finds, re-checks and saves the lessons. Use when someone already has a model or print files and wants them checked, improved, revised or made ready to print, or types /3d-qc-cycle."
---

# QC cycle

1. **Recall** past reports, lessons and the printer setup with `second-brain`. Confirm the nozzle and printer the files are meant for.
2. **Check** with `design-qc`, plus `strength-check` for loaded parts that have no result yet.
3. **Show** the report. Fix critical and major findings that have one clear answer. Ask about any fix that changes looks, cost, material or function.
4. **Revise** in Fusion with `fusion-expert`, or in the slicer settings. Keep the previous version.
5. **Re-check** changed parts and everything that touches them. Three rounds at most.
6. **Save** with `second-brain`: the final report, plus a lesson for each finding that could happen again.

End with the verdict, a before-and-after list of changes, and anything still not checked.

If the user wants only the review, stop after step 3.
