from models import VALID_PRIORITIES,VALID_STATUSES

def valid_priority(priority):
    if priority not in VALID_PRIORITIES:
            raise ValueError(f"Priority should be in {VALID_PRIORITIES}")

def valid_status(status):
        if status not in VALID_STATUSES:
              raise ValueError(f"Status should be in {VALID_STATUSES}")