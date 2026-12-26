---
name: "3d-feedback"
description: "Turns real print results into fixes and lessons, from photos, measurements and comments. Use when someone reports how a print came out, shares photos or caliper readings of a printed part, says it is loose, tight, warped or perfect, or types /3d-feedback."
---

# Feedback

1. **Collect** photos, measurements, material, settings and what worked. Good results matter too: they confirm values.
2. **Match** each result to the project, version and expected value, using `second-brain`.
3. **Diagnose:** print faults with `print-doctor`; wrong fit with `measure-and-fit`; broken or sagging parts with `strength-check`.
4. **Decide** the smallest fix: slicer setting, clearance parameter, geometry or material. List it as `finding → cause → change`.
5. **Apply** the change in Fusion once the user agrees, and re-check affected parts with `design-qc`.
6. **Save** at once: relabel sizes as measured, update lesson status, add a line to the print log.
7. **Next:** say which parts must be reprinted, which can stay, and what to print next.

A measurement on one part is one data point. Before changing a shared clearance, check that the slicer's flow is calibrated and measure in two places.
