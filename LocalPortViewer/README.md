# LocalPort Viewer

A small Flask frontend for a beginner TCP port-checking exercise.

## Safety scope
- The target is fixed to `127.0.0.1` (your own computer).
- The checked ports are a short, predefined list in `scanner.py`.
- The web server binds to `127.0.0.1`, so the dashboard is not exposed to your local network.
- This is a basic TCP connection check, not a vulnerability assessment.

Only use scanning tools on systems you own or have explicit permission to test.

## Run on Kali Linux

```bash
cd LocalPortViewer
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python app.py
```

Open this address in your browser:

`http://127.0.0.1:5000`

Stop the app with `Ctrl+C` in the terminal.

## Project structure

```text
LocalPortViewer/
├── app.py
├── scanner.py
├── requirements.txt
├── README.md
├── templates/
│   └── index.html
└── static/
    └── style.css
```
