# Nitrado ARK Server — a Claude skill

A skill for Claude that helps you set up an **ARK: Survival Evolved** or **ARK: Survival Ascended** server on [Nitrado](https://server.nitrado.net). Once the server exists, you tell Claude what you want in plain English, like *"make taming 5x faster and turn on PvE"*, and it changes the settings for you.

## What it does

- **Picks the right server.** Claude asks which ARK you play and where everyone plays (Steam, Microsoft Store, Xbox, PlayStation), then tells you which Nitrado server to rent and where to buy it.
- **Walks you through renting.** Claude stops at checkout. You always pay and sign in yourself.
- **Changes settings when you ask.** Claude turns your request into real ARK settings (`XPMultiplier`, `TamingSpeedMultiplier`, `serverPVE`, …). Then it opens your server's Nitrado web interface, stops the server, edits the General settings or the `GameUserSettings.ini` / `Game.ini` files, saves, restarts, and checks that the change stuck.
- **Asks before anything risky.** Wiping saves, changing maps, restoring backups, and anything that costs money all need your OK first.

## Install

### Claude app (claude.ai, desktop, mobile)
1. Download `nitrado-ark-server.skill` from this repo (open the file, then click **Download raw file**).
2. In Claude, go to **Settings → Capabilities → Skills** and upload the file. The exact menu can vary by app version and plan. Some organizations turn off skill uploads.

### Claude Code
Copy the `nitrado-ark-server` folder into your skills folder:

```bash
git clone https://github.com/Lu1sLF/nitrado-ark-server-skill.git
mkdir -p ~/.claude/skills
cp -r nitrado-ark-server-skill/nitrado-ark-server ~/.claude/skills/
```

## Requirements for automatic changes

To let Claude change settings itself, you need:
- **Claude in Chrome** (the browser extension), installed and signed in
- Your computer on, with Chrome open
- You already signed in to nitrado.net in that Chrome

Without those, the skill still works: Claude gives you the exact settings and where to put them, and you type them in yourself.

## How to use it

Just talk to Claude:

- *"I want to make an ARK server for me and 5 friends."*
- *"Make XP 3x, taming 5x, and turn on PvE."*
- *"Make babies grow up faster and lower the cuddle timer."*
- *"Change the server name to Dino Dads and add a password."*
- *"Make the game easier."* Claude suggests specific numbers first and waits for your yes.

When Claude's done, it tells you what changed (old → new) and confirms the server restarted.


## Desktop app (optional)

`app/index.html` is **ARK Server Control**, a desktop app that runs as a Claude artifact. You type what you want in plain English, preview the exact setting changes, then apply them and restart the server in one click. It also has Start/Stop/Restart buttons, a searchable list of every setting, and a **Game.ini** editor for advanced options like engram unlocks, stack sizes, supply drops and imprinting. Game.ini changes show a line-by-line diff first, and the old file is backed up to `~/.ark-server-control/backups/` before every save. Turn on **Expert mode** in Nitrado's panel so your Game.ini edits are kept.

- Install it from the Claude desktop app (**Install as app**). It needs "full access" so it can reach Nitrado from your computer.
- Connect it with a Nitrado **long-life token** (create one with the *service* scope in the Developer Portal on nitrado.net). The token stays on your computer in `~/.ark-server-control/`.
- It uses Nitrado's official API (`api.nitrado.net`), so Chrome doesn't need to be open.

## Notes

- **Microsoft Store / Xbox (Evolved):** these servers are rented in the **Nitrado app** from the Microsoft Store, not on the website. Credits bought on Nitrado's website can't be used for Xbox servers.
- **Steam and Microsoft Store players can't share one Evolved server.** If your group is split, use Ascended, which has crossplay.
- Prices and slot rules change, so Claude checks Nitrado's current pages before quoting.
- Claude never types your passwords or payment details.

## Files

```
nitrado-ark-server/
  SKILL.md                 # the skill instructions Claude follows
nitrado-ark-server.skill   # packaged version for uploading to Claude
app/index.html             # ARK Server Control desktop app
```

Not affiliated with Nitrado or Studio Wildcard.
