---
name: nitrado-ark-server
description: Set up an ARK (Survival Evolved or Ascended) server on Nitrado, then change its settings in the Nitrado web interface whenever the user describes what they want on the server.
---

# Nitrado ARK server: setup and on-request changes

Use this when someone wants to make an ARK server on Nitrado, or describes something they want changed on their server ("make taming faster", "turn on PvE", "add a password").

## 1. Find out what server they have (ask only what's unknown)

In one short message, ask:
- **Which ARK?** Survival Evolved (ASE) or Survival Ascended (ASA). They are not compatible.
- **Where everyone plays:** PC on Steam/Epic, PC on the Microsoft Store / Xbox app / Game Pass, Xbox, or PlayStation.
- If they don't have a server yet: roughly how many players, which map, and how long they want it.

Map their answers to a server type:

| Game | Players on | Server type | Where to buy |
|---|---|---|---|
| ASE | Steam / Epic PC | ARK: Survival Evolved (PC) | Nitrado website |
| ASE | Microsoft Store PC and/or Xbox | ARK: Survival Evolved (Xbox / Win10 crossplay) | Nitrado app from the Microsoft Store |
| ASE | PlayStation | ARK: Survival Evolved (PS4) | Nitrado website |
| ASA | Any mix of PC, Xbox, PS5 | ARK: Survival Ascended (crossplay) | Nitrado website (or the Nitrado Xbox app) |

If an ASE group is split between Steam and the Microsoft Store, warn them that one ASE server can't hold both. ASA is the way to get everyone together.

## 2. Renting the server (the user pays)

Prices, slot minimums, and map requirements change. Before quoting any of them, web search Nitrado's current offer page for that server type.

**Website route:** If a browser tool is available, open server.nitrado.net in a new tab. Choose the offer, slots, runtime, and the closest location. Stop at checkout and show the user the item, slots, runtime, location, and total. They sign in and pay themselves. Never enter payment details or passwords.

**Nitrado app route (Microsoft Store / Xbox ASE):**
1. Install the Nitrado app from the Microsoft Store and sign in.
2. Search for ARK: Survival Evolved (Xbox), then choose slots, runtime, and location.
3. Pay once or subscribe. Suggest a short one-time rental to start.

Warn them that Nitrado website credits can't be used for Xbox servers. Renewals and changes go through the Microsoft/Xbox app.

## 3. Changing settings when the user asks

### Translate the request into settings
Turn plain language into exact ARK settings and values. Common ones:
- **Rates:** XPMultiplier, TamingSpeedMultiplier, HarvestAmountMultiplier, MatingIntervalMultiplier, EggHatchSpeedMultiplier, BabyMatureSpeedMultiplier, BabyCuddleIntervalMultiplier
- **Game mode:** serverPVE, AllowFlyerCarryPvE, DisableStructureDecayPvE
- **Difficulty / level cap:** DifficultyOffset, OverrideOfficialDifficulty
- **Day/night:** DayCycleSpeedScale, DayTimeSpeedScale, NightTimeSpeedScale
- **Quality of life:** ShowMapPlayerLocation, AllowThirdPersonPlayer, ServerCrosshair, ShowFloatingDamageText
- **Access:** SessionName (server name), ServerPassword, ServerAdminPassword
- **Map and DLC:** set in the web interface's map/game selector

If a request is vague ("make it easier"), suggest concrete values in a short list and get a yes before applying them.

### Open the server panel
- If a browser tool is available (such as Claude in Chrome), open a new tab and go to server.nitrado.net, then the user's name, then My Services, then the ARK server's Web interface.
- The user should already be signed in. If not, ask them to sign in. Never type their Nitrado password.
- If no browser is available, give the exact settings and clicks so the user can make the change in the Nitrado app or website.

### Apply the change
1. Stop the server.
2. Use **Settings → General** for anything listed there.
3. For anything else, use **Config Files / Expert mode** and edit:
   - GameUserSettings.ini, under `[ServerSettings]`
   - Game.ini, under `[/script/shootergame.shootergamemode]`

   If the key already exists, edit that line. Don't add a duplicate.
4. Click **Save changes**.
5. Start or restart the server.
6. Read the page or take a screenshot to confirm the new values were saved.

### Report back
In one or two lines, say what changed (old → new) and that the server was restarted.

## Ask before doing any of these
- Anything that wipes or resets data: wiping the save, reinstalling, switching map or game type (progress can be lost), or restoring a backup.
- Anything that costs money, such as renting, extending, or upgrading slots. The user does these.
- Passwords: ask the user what they want, or let them type it in. Don't make up passwords or repeat them in chat.

## Joining
Players find the server by name in ARK's server browser (the unofficial/session list, with "show password protected" on). Then they favorite it.

## Style
Keep replies short and practical.
