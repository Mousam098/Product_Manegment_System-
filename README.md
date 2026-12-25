# Product catalog with AI descriptions

Manage a small electronics inventory from a terminal or a Gradio interface. The product record supplies the facts for a draft description, including brand, category, price and stock.

[Command line](app.py) · [Gradio interface](gui.py) · [Product data](product_data.py) · [Description prompt](ai.py)

![Product catalog architecture](assets/system-architecture.png)

## Start a session

Install the dependencies inside a Python virtual environment.

```bash
python -m pip install -r requirements.txt
python gui.py
```

For the terminal menu, run `python app.py` instead. Use an existing product ID to inspect an item, update its stock and find it again by category. The catalog lives in process memory. Restarting the program restores the initial records, and separate processes have independent copies.

## Generate a description

Copy [.env.example](.env.example) to `.env` and set `GROQ_API_KEY` locally for description generation. Use sample products because the selected fields are sent to Groq. Check the generated description against the record before publishing it.

## Data flow

[System context](assets/dfd-level-0.png) shows the system boundary. [Detailed data flow](assets/dfd-level-1.png) breaks the catalog operations into individual processes.
