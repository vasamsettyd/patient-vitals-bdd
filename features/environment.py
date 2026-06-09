import subprocess
import time
import requests
import signal
import os

_server_process = None


def before_all(context):
    global _server_process
    _server_process = subprocess.Popen(
        ["python3", "-m", "uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"],
        cwd=os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    # Wait for server to be ready
    for _ in range(20):
        try:
            r = requests.get("http://localhost:8000/health", timeout=1)
            if r.status_code == 200:
                return
        except Exception:
            pass
        time.sleep(0.5)
    raise RuntimeError("API server did not start in time")


def after_all(context):
    if _server_process:
        _server_process.send_signal(signal.SIGTERM)
        _server_process.wait()
