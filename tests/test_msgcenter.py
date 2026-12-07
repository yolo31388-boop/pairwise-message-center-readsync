import pytest
import fullstack.msgcenter as mod

CASES = [
    ("msc_unread_sum", (1,)),
    ("msc_device_sync", (1,)),
    ("msc_idempotent_dec", (1,)),
    ("msc_soft_delete", (1,)),
    ("msc_time_order", (1,)),
    ("msc_push_dedup", (1,)),
    ("load_msgcenter", (1,)),
    ("build_msgcenter", (1,)),
    ("render_msgcenter", (1,)),
    ("validate_msgcenter", (1,)),
    ("metrics_msgcenter", (1,)),
    ("audit_msgcenter", (1,)),
    ("fallback_msgcenter", (1,)),
    ("determinism_msgcenter", (1,)),
    ("replay_msgcenter", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
