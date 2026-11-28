# Hackathon

# 🎄 Make a Character Game (Santa's Doll Workshop)

A festive, fast-paced Christmas puzzle game built with **Python** and **Pygame**, playable directly in the browser via **Pygbag** on itch.io.

## 📖 About the Game
It is almost Christmas Eve, and you are an elf running Santa's doll-making department! With the clock ticking toward midnight (`24:00`), you must read incoming letters from children, decode their clues, and assemble matching dolls before time runs out.

* **256 Doll Combinations:** Mix and match 4 heads, 4 torsos, 4 arms, and 4 legs.
* **Dynamic Clue Letters:** Each child describes their dream doll through playful hints rather than a plain checklist.
* **75% Match Rule:** Match at least **3 out of 4** requested parts to complete an order and score!

## 🕹️ How to Play
1. **Read the Letter:** Check the child's wish in the top-left corner as it writes out in real time.
2. **Assemble the Doll:** Drag one **Head**, **Torso**, **Arms**, and **Legs** onto the central assembly station.
3. **Combine:** Click the **Combine** button to check your doll against the child's wish.
4. **Beat the Clock:** Complete as many dolls as possible before the clock strikes `24:00`!

## 📂 Project Structure
```text
├── main.py          # Entry point, async main loop, and screen state manager
├── settings.py      # Screen resolution (640x360 scaled) and color constants
├── ui.py            # Reusable buttons, hover highlights, and multiline text wrapping
├── letter.py        # Child wish generator, clue dictionary, and typewriter reveal
├── clock.py         # In-game countdown timer leading up to midnight (24:00)
├── gameplay.py      # Core gameplay loop coordinating letters, station, and scoring
├── station.py       # Drag-and-drop doll parts and assembly workbench logic
└── assets/
    ├── fonts/       # Pixel fonts (VCR_OSD_MONO.ttf)
    └── images/      # Pixel art sprites and backgrounds
```

## 🚀 Running Locally

### Prerequisites
* Python 3.10+
* `pygame-ce` (or `pygame`)
* `pygbag` (for browser builds)

### Play on Desktop
```bash
pip install pygame
python main.py
```

### Build & Test for Web (itch.io)
```bash
pip install pygbag
pygbag .
```
Then open `http://localhost:8000` in your browser to test the web build, or upload the generated `build/web.zip` file to itch.io as an HTML5 project.

## 👥 Credits
* **Lead Programmer / Architecture & UI:** Mykhaylo Voroshylov
* **Gameplay & Assembly Station Programming:** [Teammate 1 Name]
* **Pixel Art & Visual Assets:** [Teammate 2 Name]
