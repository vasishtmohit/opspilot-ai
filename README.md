# OpsPilot

Stateful incident triage and resolution workflow. AI-assisted portfolio starter prototype using fictional enterprise data.

## Architecture

`Incident → rule-based triage → synthetic diagnostics → optional LLM → SQLite record → review status`

## Run locally

```bash
python -m pip install -r requirements.txt
python test_core.py
uvicorn app:app --reload
```

Open http://localhost:8000/docs and POST to `/ask` with `{"question": "database timeout"}`. Without an API key the application returns evidence in offline mode. Set OPENAI_API_KEY in your environment to enable optional paid LLM calls; never commit credentials.

## Limitations

Sequential workflow, not autonomous multi-agent orchestration. No real monitoring integration or approval execution. The LLM path is not verified against a live API. No production security or deployment claims.
