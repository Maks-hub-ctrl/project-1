# Dungeon Gauntlet CLI

A turn-based text RPG written in Python. Choose a hero, fight a sequence of monsters, and try to beat the saved high score.

## Features

- Turn-based combat using `Character` and `Hero` classes
- Random damage with a 20% chance of a critical hit (double damage)
- Three actions during combat:
  - `1` — Attack
  - `2` — Drink a healing potion (+30 HP; two potions per run)
  - `3` — Defend (+50 HP)
- Three monsters fought in order: Goblin, Orc, and Dragon
- High score saved between runs in `record.json`

## Requirements

- Python 3.x
- No third-party packages required

## Usage

Run the game from the repository directory:

```bash
python Dungeon_Gauntlet_CLI.py
```

The game asks for the hero's name, then starts the first fight. For example:

```text
Текущий рекорд: 0
Имя героя: Alex

Появился Гоблин!
Действие: 1 - атака, 2 - зелье, 3 - защита: 1
Alex бьёт Гоблин на 12. У Гоблин осталось 28 HP
Гоблин бьёт Alex на 5. У Alex осталось 95 HP
```

The repository also includes `main.py`, a separate task manager CLI. Run it with `python main.py`.
