# Deployment Instructions

## Quick demo using Gradio's share
In `app.py` change `iface.launch()` to `iface.launch(share=True)` — Gradio will create a temporary public URL useful for demo.

## Deploy to Streamlit or Railway (recommended)
- Push repository to GitHub.
- For Railway:
  - Create a project, link GitHub repo.
  - Create a `start` command (Procfile): `web: python app.py`
  - Ensure requirements.txt is present.
- For Heroku:
  - Add `Procfile`: `web: python app.py`
  - Push to Heroku remote.
- For production, consider wrapping in a small Flask server or using `gradio` in `server_name='0.0.0.0'` mode and run behind a WSGI server.

## Notes
- Keep `models/` either in repo (small) or in cloud storage and download at startup.
- Environment: Python 3.8+, install dependencies from requirements.txt.
