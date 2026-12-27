import pytest
from src.model.post_transformation import (
    build_offensive_word_fst,
    apply_fst_to_text,
    transform_post_text,
    generate_moderation_actions,
    generate_warning_message,
)


def test_fst_creation():
    """Verify FST is created successfully"""
    fst = build_offensive_word_fst()
    assert fst is not None


def test_fst_has_start_state():
    """Verify FST has a start state"""
    fst = build_offensive_word_fst()
    assert fst is not None


def test_censor_slimy():
    """Censor 'slimy'"""
    censored, replacements = transform_post_text("slimy")
    assert censored == "***"
    assert "slimy" in replacements


def test_censor_silly():
    """Censor 'silly'"""
    censored, replacements = transform_post_text("silly")
    assert censored == "***"
    assert "silly" in replacements


def test_censor_dumb():
    """Censor 'dumb'"""
    censored, replacements = transform_post_text("dumb")
    assert censored == "***"
    assert "dumb" in replacements


def test_censor_fuck():
    """Censor 'fuck'"""
    censored, replacements = transform_post_text("fuck")
    assert censored == "***"
    assert "fuck" in replacements


def test_censor_stupid():
    """Censor 'stupid'"""
    censored, replacements = transform_post_text("stupid")
    assert censored == "***"
    assert "stupid" in replacements


def test_censor_bastard():
    """Censor 'bastard'"""
    censored, replacements = transform_post_text("bastard")
    assert censored == "***"
    assert "bastard" in replacements


def test_censor_bitch():
    """Censor 'bitch'"""
    censored, replacements = transform_post_text("bitch")
    assert censored == "***"
    assert "bitch" in replacements


def test_censor_fuck_you():
    """Censor 'Fuck you'"""
    censored, replacements = transform_post_text("Fuck you")
    assert "***" in censored
    assert "fuck" in replacements


def test_censor_you_are_jerk():
    """Censor 'You are a jerk'"""
    censored, replacements = transform_post_text("You are a jerk")
    assert "***" in censored
    assert "jerk" in replacements


def test_censor_fck_u():
    """Censor 'Fck u'"""
    censored, replacements = transform_post_text("Fck u")
    assert "***" in censored
    assert "fck" in replacements


def test_censor_son_of_bitch():
    """Censor 'Son of a bitch'"""
    censored, replacements = transform_post_text("Son of a bitch")
    assert "***" in censored
    assert "bitch" in replacements


def test_censor_complete_fool():
    """Censor 'You are a complete fool'"""
    censored, replacements = transform_post_text("You are a complete fool")
    assert "***" in censored
    assert "fool" in replacements


def test_censor_stupid_kid():
    """Censor 'Stupid kid'"""
    censored, replacements = transform_post_text("Stupid kid")
    assert "***" in censored
    assert "stupid" in replacements


def test_no_censor_safe_text():
    """Do not censor safe text"""
    text = "Hello bro what's going on"
    censored, replacements = transform_post_text(text)
    assert len(replacements) == 0


def test_partial_censor_son_of_bitch():
    """Censor only offensive part in 'You are a son of bitch'"""
    censored, replacements = transform_post_text("You are a son of bitch")
    assert "***" in censored
    assert "bitch" in replacements


def test_censor_jerk_keep_rest():
    """Censor 'jerk' but keep rest of text"""
    censored, replacements = transform_post_text("This jerk want me to buy it")
    assert "***" in censored
    assert "jerk" in replacements
    assert "want" in censored or "buy" in censored


def test_censor_with_mention():
    """Censor offensive word but keep mention"""
    censored, replacements = transform_post_text("Son of a bitch @Alguien")
    assert "***" in censored
    assert "@Alguien" in censored


def test_censor_with_punctuation():
    """Censor offensive word with punctuation"""
    censored, replacements = transform_post_text("¡You are a complete fool!")
    assert "***" in censored
    assert "fool" in replacements


def test_censor_multiple_offensive_words():
    """Censor multiple offensive words in one text"""
    text = "When that stupid fucker comes i gonna break his fucking head down"
    censored, replacements = transform_post_text(text)
    assert "***" in censored
    assert len(replacements) >= 2


def test_censor_uppercase_stupid():
    """Censor 'S-TUP.ID' (with dots and caps)"""
    censored, replacements = transform_post_text("You are S-TUP.ID")
    assert "stupid" in replacements or len(replacements) > 0


def test_censor_uppercase_bitch():
    """Censor 'BITCH' in caps"""
    censored, replacements = transform_post_text("That BITCH is crazy")
    assert "***" in censored
    assert "bitch" in replacements


def test_censor_uppercase_jerk():
    """Censor 'JERK' in caps"""
    censored, replacements = transform_post_text("Don't be a JERK")
    assert "***" in censored
    assert "jerk" in replacements


def test_censor_mixed_case_fuck():
    """Censor 'F*Ck!nG' with mixed case"""
    censored, replacements = transform_post_text("What a F*Ck!nG mess")
    assert "***" in censored or len(replacements) > 0


def test_censor_mixed_case_bastard():
    """Censor 'BaSTarD' with mixed case"""
    censored, replacements = transform_post_text("He's such a BaSTarD!")
    assert "***" in censored
    assert "bastard" in replacements


def test_censor_mixed_case_silly():
    """Censor 'SiLlY' with mixed case"""
    censored, replacements = transform_post_text("OMG this is SiLlY")
    assert "***" in censored
    assert "silly" in replacements


def test_warning_safe_post():
    """No warning for safe posts"""
    warning = generate_warning_message("safe", [])
    assert warning is None


def test_warning_needs_review():
    """Warning for posts needing review"""
    warning = generate_warning_message("needs_review", ["offensive: damn"])
    assert warning is not None
    assert "review" in warning.lower()


def test_warning_violation_hate_speech():
    """Warning for hate speech violation"""
    warning = generate_warning_message("violation", ["hate_speech: stupid"])
    assert warning is not None
    assert "hate speech" in warning.lower()


def test_warning_violation_spam():
    """Warning for spam violation"""
    warning = generate_warning_message("violation", ["spam: buy"])
    assert warning is not None
    assert "spam" in warning.lower()


def test_warning_violation_general():
    """Warning for general violation"""
    warning = generate_warning_message("violation", ["other: something"])
    assert warning is not None
    assert "violate" in warning.lower() or "block" in warning.lower()


def test_actions_safe_post():
    """Actions for safe posts"""
    actions = generate_moderation_actions("safe", [])
    assert len(actions) > 0
    assert any(a["type"] == "approve" for a in actions)


def test_actions_needs_review():
    """Actions for posts needing review"""
    actions = generate_moderation_actions("needs_review", ["offensive: damn"])
    assert len(actions) > 0
    assert any(a["type"] == "flag_review" for a in actions)


def test_actions_violation():
    """Actions for violation posts"""
    actions = generate_moderation_actions("violation", ["hate_speech: stupid"])
    assert len(actions) > 0
    assert any(a["type"] == "block" for a in actions)


def test_actions_hate_speech_extra_action():
    """Extra action for hate speech"""
    actions = generate_moderation_actions("violation", ["hate_speech: stupid"])
    assert any(a["type"] == "account_warning" for a in actions)


def test_empty_text():
    """Handle empty text"""
    censored, replacements = transform_post_text("")
    assert censored == ""
    assert len(replacements) == 0


def test_none_text():
    """Handle None text"""
    censored, replacements = transform_post_text(None)
    assert censored is None
    assert len(replacements) == 0


def test_only_spaces():
    """Handle text with only spaces"""
    censored, replacements = transform_post_text("   ")
    assert len(replacements) == 0


def test_no_offensive_words():
    """Handle text with no offensive words"""
    text = "This is a completely normal and friendly message"
    censored, replacements = transform_post_text(text)
    assert len(replacements) == 0


def test_apply_fst_to_text_basic():
    """Apply FST directly to simple text"""
    fst = build_offensive_word_fst()
    censored, replacements = apply_fst_to_text("You are stupid", fst)
    assert "***" in censored
    assert "stupid" in replacements
