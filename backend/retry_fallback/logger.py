"""Structured logging: satu objek JSON per baris."""

import json
from datetime import datetime
from pathlib import Path

LOG_FILE = Path(__file__).resolve().parents[2] / "logs" / "application.json"


def tulis_log(service, attempt, status, fallback):
    data = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "service": service,
        "attempt": attempt,
        "status": status,
        "fallback": fallback,
    }
    LOG_FILE.parent.mkdir(exist_ok=True)
    with open(LOG_FILE, "a", encoding="utf-8") as berkas:
        berkas.write(json.dumps(data) + "\n")
