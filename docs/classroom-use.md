# Using this lab in a lesson

## Lab tracker (40 minutes)

1. Open `data/sample_inventory.csv` in a spreadsheet. Show that it is ordinary tabular data.
2. Run `python src/lab_tracker.py report --file data/sample_inventory.csv`.
3. Walk the class to a real machine. Change its status with `update`.
4. Run `report` again. Ask: how many machines can a class of 30 actually use today?
5. Stretch: learners add a machine themselves and read the CSV that Python wrote.

Talking points: why unique asset tags matter, why “the internet is down” is not a useful fault note, why maintenance is different from faulty.

## Networking quiz (30 minutes)

1. Run `python src/networking_quiz.py` on the projector, or give learners a copy.
2. After each explanation, point at the real object in the room (switch, patch cable, wall socket).
3. Learners who score under 7 revise IP, DNS and the default gateway, then retake.

## Requirements

- Python 3.10 or later
- No `pip install`
- A terminal (Windows Command Prompt, PowerShell, or the lab’s Linux image)
