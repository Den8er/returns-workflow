# Return decisions

[English](README.md) · [Русский](README.ru.md) · [Open live demo](https://den8er.github.io/returns-workflow/?lang=en)

Turn a merchant policy into an executable decision table. Trace each request to a rule and a responsible team.

[![Return decisions](docs/preview.png)](https://den8er.github.io/returns-workflow/?lang=en)

## Start the decision API

From the repository root, use Python 3.11. Create an environment with `python -m venv .venv`. Activate it using `.\.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux.

```sh
python -m pip install -r requirements.txt
python -m uvicorn app:api
python -m pytest -q
```

Open `http://127.0.0.1:8000/docs` and try `POST /decisions` with `{"days_since_delivery":30,"value_cents":19999,"condition":"sealed"}`. Expected rule: R4. [OpenAPI file](docs/openapi.json).

## How it works

Follow [the process and acceptance criteria](POLICY.md) into `app.py` and `test_policy.py`. Rule order encodes business priority. Damage takes precedence over the return window. A sealed item on day 30 changes owner at exactly $200. The browser calculator mirrors these four rules locally.

The `docs/` directory contains the static case study with sample results. Use the Python entry point above to work with your own inputs.

Denis Matskov · Data Scientist & AI Trainer · [Portfolio](https://den8er.github.io/Den8er/?lang=en)
