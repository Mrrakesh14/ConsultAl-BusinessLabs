# ConsultAI — AI Tech Consultant
Local capstone prototype: shared knowledge API, inbox review and meeting scope studio.

Requires Python 3.11+ and Node 22+. From repository root:

```sh
python -m pip install -r requirements.txt
python run.py
```
Open http://127.0.0.1:8000. Copy `.env.example` to `.env`, add your own Anthropic key and an available Claude model. Click Sync help center to populate knowledge. Set AUTO_CRAWL=1 for daily crawling. API docs: http://127.0.0.1:8001/docs and :8003/docs. Inbox delivery is simulated. No key: knowledge escalates, inbox drafts a holding response, scope returns a clear error.

Local-only prototype, not a production deployment. See DESIGN and EVALS for limitations and remaining submission work.
