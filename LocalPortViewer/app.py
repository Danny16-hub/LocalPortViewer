from flask import Flask, render_template, jsonify
from scanner import scan, COMMON_PORTS

app = Flask(__name__)

@app.get("/")
def index():
    return render_template("index.html", ports=COMMON_PORTS)

@app.post("/api/scan")
def run_scan():
    # Intentionally restricted to the local computer only.
    found = scan("127.0.0.1", COMMON_PORTS)
    return jsonify({
        "target": "127.0.0.1",
        "scanned": len(COMMON_PORTS),
        "open_ports": found
    })

if __name__ == "__main__":
    # Bind only to loopback so the dashboard is not exposed to the network.
    app.run(host="127.0.0.1", port=5000, debug=False)
