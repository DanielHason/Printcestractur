# Quick start

From nothing to your first design in about ten minutes.

## 1. Install

### Claude app (web or desktop)

1. Open the **Plugins** page and choose **Add**.
2. Pick **Add marketplace** and enter `DanielHason/Printcestractur`, or pick **Upload plugin** and choose the plugin ZIP.
3. Install **printcestractur**.

What you see depends on your plan and on your organisation's settings. If the repository is private, use the ZIP.

### Claude Code

```
claude plugin marketplace add DanielHason/Printcestractur
claude plugin install printcestractur@printcestractur
```

## 2. Set up, once

Open a **new chat** and type:

> /3d-setup

Claude does the rest with you:

1. **It asks you to add a folder.** Click **+**, then **Add folder**, make a new folder called `3D Print Brain`, and choose it.
2. **It asks about your printer:** model, nozzles, AMS and filaments. "I don't know" is fine.
3. **It creates your second brain** in that folder and tells you what it saved.

The second brain is Claude's notebook for your prints. It remembers your setup, your measurements and what worked, so the next project starts smarter. It stays on your computer.

No folder option? Adding one needs the Claude desktop app and a paid plan. Without it everything else still works, but Claude does not remember between projects.

## 3. Connect Fusion (optional)

Turn on the Autodesk Fusion connector in Claude and keep Fusion open. Claude then builds the model in front of you.

## 4. Make something

Start small:

> /3d-full A wall holder for my digital calipers. PETG on my X2D. They are 236 mm long, 78 mm wide at the jaws and 16 mm thick.

In Claude Code, commands start with the plugin name: `/printcestractur:3d-setup`, `/printcestractur:3d-full`.

Claude asks for anything missing, shows a concept, builds it, checks it and gives you the test pieces first. Print those, then report back:

> /3d-feedback The holder grips too tightly. The slot measures 15.8 mm.

## More things to try

- "Which filament for a bracket in a hot car, printed on a P3C?"
- "QC these STL files before I print them." Attach the files.
- "What went wrong here?" Attach a photo of the failed print.
- "List Bambu PETG Basic colours with SKUs."

## If something does not work

| Problem | Try |
|---|---|
| A command is not found | Start a new chat, and check that the plugin is turned on |
| Claude cannot see Fusion | Open Fusion, check the connector, then ask again |
| Lessons are not remembered | Add the `3D Print Brain` folder to this chat |
| You bought a new printer or nozzle | Run `/3d-setup` again. It updates your notes and keeps the rest |
| Mesh check does not run | Ask Claude to review the files by hand and list what was not checked |
