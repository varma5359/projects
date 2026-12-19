from datetime import date
from knowledge_assistant.models import UserContext
from knowledge_assistant.security import can_read

def test_user_cannot_read_restricted_department_document():
    user = UserContext(user_id="sam", department="sales", groups=["sales"], clearance="internal")
    metadata = {"department":"maintenance","classification":"confidential","groups":["maintenance"],"effective_from":date(2025,1,1)}
    assert can_read(metadata, user, date(2026,1,1)) is False

def test_group_access_and_clearance_are_both_required():
    user = UserContext(user_id="lee", department="sales", groups=["maintenance"], clearance="internal")
    metadata = {"department":"maintenance","classification":"internal","groups":["maintenance"],"effective_from":date(2025,1,1)}
    assert can_read(metadata, user, date(2026,1,1)) is True

def test_expired_document_is_not_visible():
    user = UserContext(user_id="lee", department="all", groups=[], clearance="public")
    metadata = {"department":"all","classification":"public","effective_from":"2024-01-01","effective_to":"2025-01-01"}
    assert can_read(metadata, user, date(2026,1,1)) is False
