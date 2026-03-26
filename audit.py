import json, time, hashlib
from config import MAX_STATE, START_STATE, BIRTH_RATES, DEATH_RATES

def hash_config():
    return hashlib.sha256(str((MAX_STATE, START_STATE, BIRTH_RATES.tolist(), DEATH_RATES.tolist())).encode()).hexdigest()

def log(metrics, path="audit.json"):
    record = {
        "timestamp": time.time(),
        "config_hash": hash_config(),
        "metrics": metrics
    }
    with open(path,"a") as f:
        f.write(json.dumps(record)+"\n")