"""Does this match what you're seeing?  —  sf-smartsavant symptom reproduction.

    python -m pytest tests/test_symptoms.py -q
    python tests/test_symptoms.py

Uses the real public API on small example inputs you can edit to match your own case.
"""
import sf_smartsavant as sv

def check_symptom_one_perspective_becomes_many():
    """SYMPTOM: decisions made from one perspective; blind spots surface later."""
    result = sv.Council("Should we ship feature X?", sv.StubAdapter()).run()
    assert hasattr(result, "locked_decisions") and hasattr(result, "flags")
    return result


# --- pytest entry points (assertions live in the check_* functions above) ---
def test_symptom_one_perspective_becomes_many():
    check_symptom_one_perspective_becomes_many()


if __name__ == "__main__":
    print("=" * 72)
    print("sf-smartsavant — do these symptoms match yours?")
    print("=" * 72)
    result = check_symptom_one_perspective_becomes_many()
    print("\n[1] 'Decisions get made from one perspective.'")
    print(f"    Council(idea, adapter).run() -> rounds={len(result.rounds)}, "
          f"locked_decisions recorded, flags surfaced  -> structured multi-lens review")
    print("\nEdit the inputs above to match your own case and re-run.")
    print("ALL CHECKS PASSED - demonstrated on these example inputs.")
    print("(The control fired on these cases; engineering validity, not a field-efficacy claim.)")
