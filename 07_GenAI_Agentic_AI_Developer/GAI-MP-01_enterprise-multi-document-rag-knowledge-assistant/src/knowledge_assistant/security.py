from datetime import date
from knowledge_assistant.models import UserContext

LEVELS = {"public": 0, "internal": 1, "confidential": 2, "restricted": 3}

def can_read(metadata: dict, user: UserContext, today: date | None = None) -> bool:
    """Check clearance, department/group access and effective dates."""
    today = today or date.today()
    classification = metadata.get("classification", "restricted")
    if LEVELS.get(user.clearance, -1) < LEVELS.get(classification, 99):
        return False
    department = metadata.get("department", "")
    groups = set(metadata.get("groups") or [])
    if department not in {"all", user.department} and not groups.intersection(user.groups):
        return False
    start, end = metadata.get("effective_from"), metadata.get("effective_to")
    if isinstance(start, str):
        start = date.fromisoformat(start)
    if isinstance(end, str) and end:
        end = date.fromisoformat(end)
    return not (start and start > today or end and end < today)
