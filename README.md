# Python ICT Lab

Classroom-ready Python tools for ICT trainers and computer-lab assistants.

Built for the kind of work I do in Nairobi schools and VTCs: keep a lab usable, and check that learners actually understood **Python** and **basic networking**.

No third-party packages. Python 3.10+.

---

## What is in this repo

| Tool | Purpose |
| --- | --- |
| `src/lab_tracker.py` | Track workstations: working, faulty, or in maintenance |
| `src/networking_quiz.py` | 10-question quiz on IP, DNS, switches, cables and troubleshooting |
| `data/sample_inventory.csv` | Example lab of 12 PCs |
| `docs/classroom-use.md` | How to run this in a lesson |

---

## Lab tracker

```bash
cd python-ict-lab

python src/lab_tracker.py list
python src/lab_tracker.py list --file data/sample_inventory.csv

python src/lab_tracker.py add PC-13 --location "Lab A" --status working
python src/lab_tracker.py update PC-04 --status faulty --note "No display signal"
python src/lab_tracker.py update PC-04 --status working --note "Replaced VGA cable"

python src/lab_tracker.py report
python src/lab_tracker.py report --file data/sample_inventory.csv
```

Statuses: `working` · `faulty` · `maintenance`

The tracker writes a CSV you can open in Excel or Google Sheets. That is deliberate — school labs already use spreadsheets.

---

## Networking quiz

```bash
python src/networking_quiz.py
```

Students answer in the terminal. Each question shows the correct answer and a short explanation after they respond. A score report prints at the end.

To use it as a demo in front of a class, run it on the projector and talk through the explanations.

---

## Why this exists

At Dandora Greenlight VTC I taught Diploma Craft students **Python, computer maintenance and basic networking**, and I supported lab setup and repairs.

These scripts are small on purpose:

- Learners can read every line
- Teachers can run them without installing pip packages
- The lab tracker solves a real admin job (which machines are down)

---

## Skills demonstrated

Python 3 · `argparse` · CSV · pathlib · functions · validation · CLI design · ICT classroom practice

---

## Licence

MIT. Use it with your own learners.
