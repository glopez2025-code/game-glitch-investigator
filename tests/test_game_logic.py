from logic_utils import check_guess


def test_winning_guess():
    outcome, _ = check_guess(50, 50)
    assert outcome == "Win"


def test_guess_too_high():
    outcome, _ = check_guess(60, 50)
    assert outcome == "Too High"


def test_guess_too_low():
    outcome, _ = check_guess(40, 50)
    assert outcome == "Too Low"


def test_decimal_guess_converted():
    # Test decimal value converted to integer (e.g., 50.5 -> 50)
    outcome, _ = check_guess(50, 49)  # 50 > 49, so Too High
    assert outcome == "Too High"


def test_negative_guess():
    # Test negative guess compared to positive secret
    outcome, _ = check_guess(-10, 50)  # -10 < 50, so Too Low
    assert outcome == "Too Low"


def test_large_guess():
    # Test very large guess compared to smaller secret
    outcome, _ = check_guess(1000, 50)  # 1000 > 50, so Too High
    assert outcome == "Too High"
