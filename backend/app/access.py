LEVELS = {"public": 0, "internal": 1, "confidential": 2, "secret": 3}
def has_access(clearance: str, classification: str) -> bool:
    if clearance not in LEVELS or classification not in LEVELS: return False
    return LEVELS[clearance] >= LEVELS[classification]
