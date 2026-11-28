import pytest
import game.discgolf as mod

CASES = [
    ("charge_timestamp_sample", (1,)),
    ("flight_fixed_substep", (1,)),
    ("gust_snapshot_version", (1,)),
    ("foliage_collider_gate", (1,)),
    ("boundary_sweep_judge", (1,)),
    ("turn_authority_clock", (1,)),
    ("load_discgolf", (1,)),
    ("throw_disc", (1,)),
    ("resolve_lie", (1,)),
    ("present_discgolf", (1,)),
    ("validate_discgolf", (1,)),
    ("metrics_discgolf", (1,)),
    ("audit_discgolf", (1,)),
    ("fallback_discgolf", (1,)),
    ("determinism_discgolf", (1,)),
]

@pytest.mark.parametrize("fn_name,args", CASES)
def test_contract(fn_name, args):
    fn = getattr(mod, fn_name)
    assert fn(*args) is not None
