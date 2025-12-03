# Spam Message Classifier — Semester Project (Assignment 4)

This project implements the Spam Message Classification system described in the SRS (Assignment 2) and designed in Assignment 3.

## Files
- `train.py` — download dataset, train model, save artifacts in `/models`.
- `app.py` — Gradio web UI that loads model & vectorizer.
- `requirements.txt` — Python dependencies.
- `user_manual.md` — instructions to install and run.
- `deployment_instructions.md` — recommended deployment steps.
- `presentation.txt` — slide content for final demo.

## Quickstart (local)
1. Setup venv:
   ```bash
   python -m venv venv
   source venv/bin/activate   # Windows: venv\Scripts\activate
   pip install -r requirements.txt
