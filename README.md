# 🐾 Lucky Life of Pets

An interactive, choice-based adventure game built with Python's built-in `turtle` graphics module. Choose your favorite animated animal companion and play through a chained, Mad Libs-style story across three rounds—where every choice carries into the next scene!

## ✨ Features

* **5 Playable Characters:** Play as **Abu**, **Donkey**, **Sebastian**, **Stitch**, or **Timon**, each with their own custom storyline loaded from `.txt` files.
* **Chained Mad Libs Storytelling:** Choices from each question dynamically fill into the next sentence to build a continuous mini-story for every round.
* **3 Villain Rounds:** Face off against **Mushu**, **Rajah**, and **Puss in Boots** across three rounds of randomized luck-based choices.
* **Custom Turtle Animations:** Includes character victory-hop animations during gameplay and an animated gold star on the win screen.
* **Full Interactive UI:** Features a start menu, character select, instructions and info screens, and a persistent Home button.

## 🚀 How to Run

No external libraries are required—`turtle` and `random` come pre-installed with Python 3.

1. Clone or download this repository so that `main.py` and all `.txt` and `.gif` files are in the **same folder**.
2. Open a terminal in that folder and run:

```bash
python main.py
``` 

(On macOS/Linux, you may need to use python3 main.py.)

## 🎮 How to Play
1. Click **PLAY** on the home screen and pick your character.

2. Read the story prompt and click one of the three choices to fill in the blank.

3. Each round tests your luck against a villain, win enough questions to advance through all 3 rounds and earn the victory star!

4. Click the Home icon at any time to return to the main menu.

## 📁 Project Structure
* main.py — Main game loop, UI rendering, event handling, and animations

* abu3.txt, donkey.txt, sebastian.txt, stitch.txt, timon.txt — Character-specific chained storylines

* instructions.txt & info.txt — In-game instructions and project info

* *.gif — Character, villain, and UI sprites
