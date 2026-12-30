from app import check_password_strength, is_common_password, generate_strong_password


# --- check_password_strength ---

def test_empty_password_is_very_weak():
    result = check_password_strength("")
    assert result["score"] == 0
    assert result["label"] == "Very Weak"


def test_strong_password_all_criteria():
    result = check_password_strength("Abcdef1!")
    assert result["criteria"]["uppercase"] is True
    assert result["criteria"]["lowercase"] is True
    assert result["criteria"]["digit"] is True
    assert result["criteria"]["special"] is True


def test_exact_minimum_length_counts_as_valid():
    # Exactly 8 characters, every other criterion met -> should be score 5 / "Very Strong".
    result = check_password_strength("Abcdef1!")
    assert result["criteria"]["length"] is True, "8-char password should satisfy the length rule"
    assert result["score"] == 5
    assert result["label"] == "Very Strong"


def test_short_password_fails_length():
    result = check_password_strength("Ab1!")
    assert result["criteria"]["length"] is False


def test_space_does_not_count_as_special_character():
    # "Abcdefg 1" has a space instead of a punctuation character.
    # A space should NOT satisfy the "special character" criterion.
    result = check_password_strength("Abcdefg 1")
    assert result["criteria"]["special"] is False


# --- is_common_password ---

def test_known_weak_password_is_flagged():
    assert is_common_password("password123") is True


def test_weak_password_is_case_insensitive():
    assert is_common_password("QWERTY") is True


def test_password_containing_common_word_is_flagged():
    # Someone appending digits to a common password is still weak.
    assert is_common_password("qwerty99") is True


def test_random_strong_password_not_flagged_as_common():
    assert is_common_password("Xk9#mLp2qT!") is False


# --- generate_strong_password ---

def test_generated_password_always_scores_max():
    pwd = generate_strong_password()
    result = check_password_strength(pwd)
    assert result["score"] == 5, "Generated password must satisfy all 5 strength criteria"


def test_generated_password_respects_minimum_length():
    pwd = generate_strong_password(length=4)  # very small request
    assert len(pwd) >= 8, "Even for a tiny requested length, output should be at least 8 chars to stay strong"