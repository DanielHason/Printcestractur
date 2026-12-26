---
name: "3d-setup"
description: "First-time setup for Printcestractur - learns the user's printer, nozzles, AMS and filaments, and creates their private second brain folder for them. Use right after the plugin is installed, when someone says \"set me up\", \"set up my second brain\" or \"I have a new printer\", asks how to start, or types /3d-setup."
---

# Setup

Goal: in about three minutes the user has a private folder that remembers their printer and projects. You do the work. They connect one folder and answer one message. Use everyday words, reply in the user's language, and never send them to GitHub to copy files.

## 1. Find the folder

| What you see | Do |
|---|---|
| A connected folder with `START-HERE.md` | It is already set up. Read it, fill only what is missing, and skip to step 4 |
| A connected folder that is empty, or named `3D Print Brain` | Use it |
| A connected folder with other files in it | Offer to make a `3D Print Brain` folder inside it. Touch nothing else |
| No folder, and you can write to the user's own computer (Claude Code) | Offer to create `3D Print Brain` in their Documents |
| No folder, in the Claude desktop app | Give the three steps below, once |
| Phone or browser, or they say no | Go on without a folder: see the last section |

Say it this way:

> Let's give me a memory for your prints. It takes one folder:
> 1. Click **+** by the message box, then **Add folder**.
> 2. In the window that opens, make a new folder in Documents called **3D Print Brain**, and choose it.
> 3. Tell me "done". I'll create everything inside it.
>
> It stays on your computer. You can open, change or delete the notes at any time.

## 2. Ask about the setup

One message, five questions at most, with tappable choices where available. "I don't know" is a fine answer: use the factory setup from the printer skill and mark it "assumed". Do not ask what the chat or folder already tells you.

1. Which Bambu Lab printer, and did it come with an AMS?
2. Which nozzle is fitted: size, and standard or high flow? On printers with several nozzles, what is on each one?
3. Which filaments do you have or use most?
4. Do you have a dryer, or an AMS that dries?
5. Do you model in Autodesk Fusion, or need help with that part?

## 3. Create the files

Copy the layout of `brain-template/`, at the top of this plugin, into the folder. If it cannot be read, build the layout described in `second-brain`. Then:

- Fill "My setup" in `START-HERE.md` with the answers. Mark each guess "assumed".
- Never overwrite or delete a file that is already there.
- Read `START-HERE.md` back to confirm that it was saved.

## 4. Show that it works

Finish in a few lines:

- What you saved: printer, nozzles, AMS, filaments, and anything assumed
- One useful fact for exactly this setup, from the printer skill, such as the real size limit
- Two things to try, for example `/3d-full a cable clip for my desk` or "which filament for a hook in a hot car?"
- In a new chat, if you do not see the notes, they add the same folder again

## Without a folder

Do not push. Ask the setup questions anyway and use the answers in this chat. Then give the user one short block, "My 3D printing setup", to save and paste into a new chat. Explain once that memory between projects needs the folder, and that adding a folder needs the Claude desktop app and a paid plan.
