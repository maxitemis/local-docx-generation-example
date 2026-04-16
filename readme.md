# docx-generation PoC

Generates a `.docx` file by merging a Word template with values from a JSON file using [docxtpl](https://docxtpl.readthedocs.io/).

## Requirements

- Python 3.11+
- [uv](https://github.com/astral-sh/uv)

## Usage

1. Edit `data.json` with the placeholder values you want to inject:
   ```json
   {
     "placeholder": "Your value here"
   }
   ```

2. Run:
   ```bash
   uv run python main.py
   ```

3. Output is written to `output.docx` in the same directory.

## Adding placeholders

1. Open `template.docx` in Word and add `{{your_key}}` tags where needed.
2. Add the corresponding key/value to `data.json`.
3. Re-run `uv run python main.py`.
