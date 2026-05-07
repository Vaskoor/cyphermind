# CypherMind

An agentic offensive-security workspace: recon, SAST, exploit and
post-exploit agents coordinate through an orchestrator, with bug-bounty
reconnaissance, a findings store, fine-tuning pipelines and a learning loop.
FastAPI backend with a WebSocket event stream.

## Reporting (this release)

- **Report exporters** (`backend/app/reporting/exporters.py`) — assessment
  reports in markdown and JSON with severity-ordered findings, executive
  summary counts and remediation notes
- Tests pin the severity ordering and report structure
- Public roadmap in `docs/ROADMAP.md`

## Running

```bash
cd backend
pip install -r requirements.txt
uvicorn app.main:app --reload
```

## Tests

```bash
cd backend && pytest tests -q
```

## License

MIT — see [LICENSE](LICENSE).
