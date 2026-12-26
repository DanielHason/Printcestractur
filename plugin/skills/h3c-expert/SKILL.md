---
name: "h3c-expert"
description: "Bambu Lab H3C specialist - the large heated nine-tool changer with the Swaptek rack and AMS 3H. Covers tool planning, mixed nozzle sizes in one print, soft TPU on the 2.85 mm tool, engineering plastic, feeding rules, prime tower and time, limits, slicing, maintenance and known issues. Use for any question or job on an H3C, for planning many colours or materials on it, for Bambu Studio settings on it, for comparing it with the P3C or H2C, or when a design must fit the H3C."
---

# H3C expert

A large enclosed CoreXY tool changer: nine PrintTools, each with its own heater, cutter and filament path, in an actively heated chamber. Best at: many colours or materials, rigid and very soft parts in one print, mixed nozzle sizes, and engineering plastic.

It was released in November 2026, so this skill rests on published specifications and early reviews. Replace its advice with the user's own results.

## Limits

| Item | Value |
|---|---|
| Build volume | 330 × 320 × 325 mm, for every tool |
| Tools | 9: eight for 1.75 mm filament, one for 2.85 mm soft filament (slot 8 from the factory) |
| Nozzle / bed / chamber | 350 / 120 / 65 °C |
| Speed | 1,400 mm/s, 25,000 mm/s² |
| Peak flow | 40 mm³/s in Bambu's ABS test |
| Material change | From 6 s (Bambu), 6–7 s measured |
| Priming per change | 0.038 g (Bambu), about 0.05 g measured |
| Size with AMS 3H | 493 × 571 × 1016 mm, 36.3 kg |
| Space to work | 593 × 1056 × 1306 mm |
| Room | 10–30 °C |

Safe design size: 315 × 305 × 310 mm, less with a prime tower and brim. Bed size for the mesh check in `design-qc`: 330 × 320 × 325 mm.

## Plan the tools

1. List materials, then colours. Give each its own tool while tools last.
2. Reserve one tool for support interface.
3. **Mix nozzle sizes on purpose.** This is supported here: 0.2 for fine text, 0.4 for visible walls, 0.6 or 0.8 for infill and thick areas. All tools come with 0.4 mm, so ask what the user has fitted.
4. Nine rigid colours need a ninth 1.75 mm tool, because one slot holds the 2.85 mm tool.
5. More colours come from up to four extra AMS units through **tool 1**, with a buffer sold separately: 24 at most. That tool purges between colours, so give it the rarest ones.
6. Keep one favourite layout. Moving tools means routing tubes again.

Combine only materials that bond, or lock them together with undercuts. When materials need different chamber temperatures, the one that softens first sets the limit.

## Which way each filament goes in

| Filament | Path |
|---|---|
| PLA, PETG, ABS, ASA, PC, unfilled nylon, support material | AMS 3H, automatic loading |
| Fibre-filled and glow filament | External spool advised: high friction in the feeder |
| PPA-CF | **External spool only**: it breaks in the feeder |
| TPU 95A and softer | Bypass feed, straight to the tool |
| 2.85 mm TPU, down to 75A | Bypass to the 2.85 mm tool. That tool takes soft filament only |

- **Only TPU goes through the bypass.** Bambu warns that other filament is likely to slip out of the hotend there. For fibre, use the external spool feed.
- For multi-colour TPU, avoid slot 6 where possible.
- Changing a spool is manual: unload on the screen, then pull the filament out by hand. There is no rewind.
- Two of the nine slots (6 and 8) dry, together, up to 85 °C. Both spools must accept the same temperature. Keep the dry box covers closed while drying. For more wet materials, dry outside first.

## Chamber and cooling

Bambu's own profiles use a 60 °C chamber for ABS, ASA, PC and fibre-filled nylon, and 65 °C for PPS-CF. Heating the large chamber takes time. For large parts let it soak for 15–30 minutes after reaching temperature. Let the closed chamber cool below 50 °C before opening the door.

- PLA, PETG and TPU: no chamber heat, and let warm air out. One review had soft TPU jam next to ASA in a heated chamber, so test that pair first.
- PLA may stay loaded in idle tools during a hot print. Do not start PLA right after one: wait until the chamber has cooled, or it clogs.
- An open door pauses the print by default.

## TPU

The best printer here for it. The 2.85 mm tool prints 75A reliably, and reviewers went softer. For 1.75 mm TPU use the bypass, 95A or 90A, and check that the spool turns freely: tension can pull filament out of a parked tool.

## Slicing

General goals, walls and first layer are in the `x2d-expert` slicing reference. The differences:

- **Keep the prime tower.** It rebuilds pressure in each tool. Waste is small per change but adds up: about 200 g over 4,000 changes in one test.
- Group colours by height where the design allows: changes per layer cost more time than anything else.
- Set each tool's nozzle size in Bambu Studio to match what is fitted. Layer heights follow a fixed ratio between sizes.
- After any hotend or tool change, run nozzle offset calibration and a small alignment test.
- With one colour, expect about the speed of an H2 printer: flow is the limit, not travel speed.

Every nozzle and upgrade option: [references/nozzles-and-upgrades.md](references/nozzles-and-upgrades.md). Maintenance and known issues: [references/upkeep.md](references/upkeep.md).

## H3C or something else?

| Need | Better |
|---|---|
| Many colours in PLA and PETG up to 256 mm | P3C |
| Two materials with engineering heat | H2D, or X2D for smaller parts |
| One material, largest part | H2S |
| Automatic unloading and drying in every slot | H2C with AMS 2 Pro |

## Sources

- [Bambu H3C FAQ](https://wiki.bambulab.com/en/h3c/manual/faq), [mixed nozzle sizes](https://wiki.bambulab.com/en/h3c/manual/mixed-nozzle-size-printing)
- [Bambu H3C specification](https://bambulab.com/en-us/h3c/specs), [buying guide](https://bambulab.com/en/support/buying-guide/bambu-lab-h3c), [feeding rules in the user guide](https://manuals.plus/bambu-lab/h3c-3d-printer-manual)
- [Specs and limits](https://bambuhub.net/printers/h3c), [independent long test](https://www.cnckitchen.com/blog/bambu-lab-h3c-review), [review](https://www.tomshardware.com/3d-printing/bambu-lab-h3c-3d-printer-review)
- Last checked 26 December 2026. Soak times and safe design sizes are practice, not specification.
