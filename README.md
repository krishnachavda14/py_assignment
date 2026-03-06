# Assignment: Generate `output.out` from `data.json` using `main.csv`

This project generates a new pipe-delimited file `output.out` from:
- `data.json` (source data)
- `main.csv` (reference rates)

The script is `create_output.py`.

## How to run

1. Open Terminal and go to the folder:

```bash
cd /Users/avnishkumar/Desktop/assignment
```

2. Confirm these files exist in the folder:
- `create_output.py`
- `data.json`
- `main.csv`

3. Run:

```bash
python3 create_output.py
```

4. View output:

```bash
cat output.out
```

## Requirements / Installation

- **Python 3** only (no extra packages).

Check Python:

```bash
python3 --version
```

If `python3` is not found:
- Install via Homebrew

