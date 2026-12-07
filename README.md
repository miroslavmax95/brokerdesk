# BrokerDesk: you are the new junior automation QA

## Ticket BD-1: set up and put the project under Git
Run these in the PyCharm terminal, inside this folder (Windows):

    python -m venv .venv
    .venv\Scripts\activate
    pip install -r requirements.txt
    playwright install chromium
    python app.py          (open http://127.0.0.1:5000, stop with Ctrl+C)
    pytest -v

Some tests are meant to fail. Don't fix anything yet.
Then follow GIT_GUIDE.md.

Done when: the app opens, tests run, the code is on GitHub.
Send me: the pytest summary and the output of `git log --oneline`.
