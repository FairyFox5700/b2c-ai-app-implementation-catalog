#!/usr/bin/env python
import json
import subprocess
import time
import urllib.error
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
PROFILE = ROOT / "apps" / "001-personal-shopping-assistant" / "app.json"
BASE = "http://127.0.0.1:5099"
command = [
    "dotnet", "run", "--project", str(ROOT / "src" / "B2CAppHost" / "B2CAppHost.csproj"),
    "--", "--profile", str(PROFILE), "--urls", BASE,
]
process = subprocess.Popen(command, cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.STDOUT, text=True)
try:
    deadline = time.time() + 40
    while time.time() < deadline:
        if process.poll() is not None:
            output = process.stdout.read() if process.stdout else ""
            raise RuntimeError(f"Host exited early:\n{output}")
        try:
            with urllib.request.urlopen(BASE + "/health", timeout=1) as response:
                if response.status == 200:
                    break
        except (urllib.error.URLError, TimeoutError):
            time.sleep(0.25)
    else:
        raise RuntimeError("Host did not become ready")

    with urllib.request.urlopen(BASE + "/api/profile") as response:
        profile = json.load(response)
    assert profile["id"] == 1
    assert profile["name"] == "Personal shopping assistant"

    body = json.dumps({"message": "Find a waterproof coat", "approved": True}).encode()
    request = urllib.request.Request(BASE + "/api/run", data=body, headers={"Content-Type": "application/json"})
    with urllib.request.urlopen(request) as response:
        result = json.load(response)
    assert result["status"] == "Completed"
    assert len(result["trace"]) == 8

    with urllib.request.urlopen(BASE + "/diagram.svg") as response:
        diagram = response.read()
    assert b"<svg" in diagram[:500]
    print("PASS host health, profile, workflow and diagram endpoints")
finally:
    process.terminate()
    try:
        process.wait(timeout=10)
    except subprocess.TimeoutExpired:
        process.kill()
