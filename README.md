# PCL player stats

A stats site for the POLYGON Competitive League: every ranked match, every pro scoreboard, and a Wrapped for each player.

![Home page](docs/preview-home.png)
![Player page](docs/preview-player.png)

## Features

- **Player pages:** record, PCL rank and MMR history, map stats, teammates, rivals, worst matchups and similar players
- **Pro league:** results, season tables, head to head, MVPs and a K/D leaderboard read from 153 scoreboards
- **Wrapped:** a year in review per player, with a share card to save
- **Kill records:** searchable by player, map or gun
- **Our own skill rating:** an Elo-style rating on one scale for every season, used to find players of equal standard

## How it's built

One HTML page in plain JavaScript, HTML and CSS, reading JSON files. No framework or build step.

| Folder | What's in it |
|---|---|
| `docs/` | The site and its data |
| `data/` | Pro scoreboards and results, transcribed from the league's match history |
| `scripts/` | Python that turns ranked history into the site's data and checks scoreboard totals |

Run it with `python3 -m http.server` inside `docs/`, then open http://localhost:8000.

Players are matched by account, not by name. Account IDs are never published: each player gets a short salted hash instead.

## Use

Copyright (c) 2026 John-v2. All rights reserved. You're welcome to read the code; please don't copy, change or reuse it without asking.

Fan-made and unofficial, not affiliated with POLYGON or the league. Want your page removed? Message V2<3 on Discord.
