# QC checklist

C = critical, M = major, m = minor. Skip lines that do not apply and say so.

## Fit
- C Every critical size has a source; estimates have a test or an adjustable interface
- C No clash between parts in place, or along every movement
- C Glass, screens and painted parts are never touched by hard plastic under load
- M Clearances match the fit type and material
- M Lead-ins on sliding parts; bed-side joint edges chamfered 0.5 mm

## Setup
- C Printer, nozzle size and type match what the user really has, on every side or tool used
- C Filled filament only with hardened parts and a nozzle approved for it
- M Walls and text suit the nozzle size; clearances were tested with this nozzle

## Printability
- C Every file is watertight, one body, in millimetres and fits the bed with margin
- C Parts sit flat in the agreed orientation with enough bed contact
- C No unsupported ceiling beyond the material's bridge limit
- M Overhangs at 45° or better, or supports planned with a partner material
- M No wall under the working wall for the nozzle (1.2 mm for 0.4 mm) unless meant to flex or decorate
- M Tall thin parts have a brim or are turned
- m Seams fall on corners or hidden faces

## Strength and heat
- C Loaded parts meet the pass limits in `strength-check`
- C Material is safe at the real temperature, including on top of a heated chamber or in a car
- M Loads run along the layers; no sharp inner corners at loaded points
- M Constant loads allow for creep

## Use
- C Doors, lids, screens, buttons, handles, vents, cables and cameras still work
- C Nothing can tip, fall or trap fingers in normal use
- M One hand can do the everyday action; grips have finger space
- M Parts that wear can be replaced alone
- m It looks intentional: one radius family, aligned seams, even mesh

## Assembly
- C It can be assembled in the planned order, with tools that reach
- M No way to put parts in wrong, or they are marked
- M Screws, magnets and inserts are listed with exact sizes and quantity
- M It comes apart without damage

## Safety
- C No blocked cooling, exposed mains wiring or hot surface against plastic that softens
- C Magnets are locked in if children or pets are around
- C No claim of food, medical, electrical or fire safety without a certificate
- M Sharp edges and stringing removed where hands go

## Files and hand-off
- C The files are the latest version, and old versions are out of the folder
- M Names, numbers and quantities match the assembly
- M Test parts are printed first
- M Print plan states material, nozzle, layer height, walls, infill, supports and drying
