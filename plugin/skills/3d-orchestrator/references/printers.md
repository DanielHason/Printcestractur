# Printer index

Use this page to load the right printer skill, and to compare printers. It holds only what is needed to route a job. Limits, settings and options live in each printer skill, and material ratings live in the filament skills.

## Find the skill

| Printer | Skill | Body | Nozzles | Bed size for the mesh check, mm |
|---|---|---|---|---|
| X2D | `x2d-expert` | Enclosed, 65 °C heated chamber | 2, main and auxiliary | 256 × 256 × 260; both nozzles 235.5 × 256 × 256 |
| P3C | `p3c-expert` | Enclosed, no heater | 5–7 tools | 256 × 256 × 260 |
| P2S | `p2s-expert` | Enclosed, no heater | 1 | 256 × 256 × 256 |
| P1S | `p1s-expert` | Enclosed, no heater | 1 | 256 × 256 × 250, minus a front-left corner |
| A1 | `a1-expert` | Open, moving bed | 1 | 256 × 256 × 256 |
| A1 mini | `a1-mini-expert` | Open, moving bed | 1 | 180 × 180 × 180 |
| A2L | `a2l-expert` | Open, large moving bed | 1 | 330 × 320 × 325 |
| X1C | `x1c-expert` | Enclosed, no heater | 1 | 256 × 256 × 250, minus a front-left corner |
| H2S | `h2s-expert` | Enclosed, 65 °C heated chamber, 350 °C nozzle | 1 | 340 × 320 × 340 |
| H2C | `h2c-expert` | Enclosed, 65 °C heated chamber, 350 °C nozzle | 2: fixed left, swapping right (up to 7 hotends) | both sides 300 × 320 × 320; left only 325 × 320 × 320 |
| H2D | `h2d-expert` | Enclosed, 65 °C heated chamber, 350 °C nozzle | 2, equal | both nozzles 300 × 320 × 320; one nozzle 325 × 320 × 325 |
| H3C | `h3c-expert` | Enclosed, 65 °C heated chamber, 350 °C nozzle | 9 tools | 330 × 320 × 325 |

If the printer is not listed, say that there is no skill for it. Take its limits from the maker's page, label them "official" with the link, and use the closest printer in the table only for general advice.

## Hotend families

Hotends fit only inside a family, whatever the thread or size looks like.

| Family | Printers here |
|---|---|
| H2, P2S and X2D | X2D, P2S, H2S, H2D, H2C (left side) |
| H2C induction | H2C (right side) |
| H3 and P3 | P3C, H3C |
| P1 and X1 | P1S, X1C |
| A series | A1, A1 mini, A2L |

E3D's high-flow hotend, 0.4 and 0.6 mm, is supported on the H2D, H2S, X2D, P2S and the left side of the H2C, from Bambu Studio 2.8.2.

## Match the job to the printer

Use this when the user owns more than one printer, or asks which to buy.

| The job needs | Look for |
|---|---|
| Large ABS, ASA, PC or nylon parts | A heated chamber |
| Small ABS or ASA parts | An enclosed body |
| Clean flat undersides | Two nozzles or a tool changer |
| Three or more colours with little waste | A tool changer, or the H2C |
| Different nozzle sizes in one print | A P3C or H3C, or an H2D for two sizes |
| Many materials with chamber heat | An H3C or H2C |
| PPS, or filament that needs more than 300 °C | A 350 °C nozzle and a heated chamber |
| Parts over 256 mm | An A2L for PLA and PETG, an H series printer for the rest |
| Fibre-filled filament | Hardened hotend and gears as standard |
| Soft TPU | A short, direct feed path |
| Tall, thin parts | A printer whose bed does not move front to back |
| PLA and PETG only | Any of them |

Name the reason with the recommendation. Never tell the user to buy a printer when a split part or another filament solves the problem.
