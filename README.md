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

`app/index.html` is **ARK Server Control**, a desktop app that runs as a Claude artifact (install it from the Claude desktop app with **Install as app**). It is built for **ARK: Survival Evolved**, including Nitrado Xbox servers.

- **Plan and preview:** load Game.ini from the server, or paste it if Nitrado's file API can't reach it. Every change goes into one draft with a full preview, a diff, validation, and a status for each setting: Confirmed, Pending, Unsupported or Manual.
- **Breeding:** incubation, grow-up time, mating cooldown and imprint per care for 120+ creatures, using Survival Evolved times from the ARK wiki, with a check that one care gives 100% imprint before the baby grows up.
- **Engrams:** per-level `EngramEntryAutoUnlocks` for every non-boss engram, with no boss Tek.
- **Supply drops:** a loot editor that writes real `ConfigOverrideSupplyCrateItems` tables for white through red crates, ringed crates, caves and deep-sea crates on the map it detects. It keeps `SupplyCrateLootQualityMultiplier` at 1.0 so quality isn't doubled.
- **Safety:** it backs up the server file and the draft before saving, re-reads the file to verify the save, and never restarts the server unless you press Restart and confirm.

Connect it with a Nitrado **long-life token** that has only the *service* scope (create one at server.nitrado.net/usa/developer/tokens). The token stays on your computer in `~/.ark-server-control/`. Turn on **Expert mode** in Nitrado so your Game.ini edits are kept.

To rebuild the app from source, run `python3 app/src/build.py`. Engram, item, crate and breeding data come from the ARK wiki (CC BY-NC-SA).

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
