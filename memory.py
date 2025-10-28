# memory.py
import json
from pathlib import Path
from datetime import datetime

MEMORY_FILE = Path("memory_store.json")

def load_memory():
    if MEMORY_FILE.exists():
        return json.loads(MEMORY_FILE.read_text(encoding="utf-8"))
    return {"sessions": {}}

def save_memory(mem):
    MEMORY_FILE.write_text(json.dumps(mem, indent=2, ensure_ascii=False), encoding="utf-8")

def create_session(user_id, prefs):
    mem = load_memory()
    mem["sessions"][user_id] = {
        "user_prefs": prefs,
        "created_at": datetime.utcnow().isoformat(),
        "history": []
    }
    save_memory(mem)

def update_session(user_id, record):
    mem = load_memory()
    mem["sessions"][user_id]["history"].append(record)
    save_memory(mem)
