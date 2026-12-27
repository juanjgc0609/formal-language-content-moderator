import pytest
from pyformlang.finite_automaton import DeterministicFiniteAutomaton, Symbol
from src.model.content_moderator import (
    build_hate_speech_dfa,
    build_offensive_language_dfa,
    build_spam_detection_dfa,
    check_words_against_dfa,
    classify_post
)
from src.util.words import (
    HATE_SPEECH_WORDS,
    OFFENSIVE_WORDS,
    SPAM_PHRASES
)


def test_build_hate_speech_dfa_returns_dfa():
    dfa = build_hate_speech_dfa()
    assert isinstance(dfa, DeterministicFiniteAutomaton)


def test_build_offensive_language_dfa_returns_dfa():
    dfa = build_offensive_language_dfa()
    assert isinstance(dfa, DeterministicFiniteAutomaton)


def test_build_spam_detection_dfa_returns_dfa():
    dfa = build_spam_detection_dfa()
    assert isinstance(dfa, DeterministicFiniteAutomaton)


def test_hate_speech_dfa_has_states():
    dfa = build_hate_speech_dfa()
    assert len(dfa.states) > 0


def test_offensive_dfa_has_states():
    dfa = build_offensive_language_dfa()
    assert len(dfa.states) > 0


def test_spam_dfa_has_states():
    dfa = build_spam_detection_dfa()
    assert len(dfa.states) > 0


def test_detect_single_hate_word():
    dfa = build_hate_speech_dfa()
    words = ["you", "are", "stupid"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "stupid" in matches


def test_no_hate_speech_detected():
    dfa = build_hate_speech_dfa()
    words = ["hello", "world"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_empty_word_list():
    dfa = build_hate_speech_dfa()
    words = []
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_multiple_hate_words():
    dfa = build_hate_speech_dfa()
    words = ["hate", "you", "idiot"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "hate" in matches
    assert "idiot" in matches


def test_case_insensitive_hate_detection():
    dfa = build_hate_speech_dfa()
    words = ["STUPID", "Moron"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "stupid" in matches
    assert "moron" in matches


def test_only_safe_words():
    dfa = build_hate_speech_dfa()
    words = ["nice", "good", "great"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_detect_offensive_word():
    dfa = build_offensive_language_dfa()
    words = ["this", "sucks", "badly"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "sucks" in matches


def test_no_offensive_detected():
    dfa = build_offensive_language_dfa()
    words = ["great", "awesome"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_multiple_offensive_words():
    dfa = build_offensive_language_dfa()
    words = ["damn", "hell"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "damn" in matches
    assert "hell" in matches


def test_offensive_empty_list():
    dfa = build_offensive_language_dfa()
    words = []
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_offensive_case_variations():
    dfa = build_offensive_language_dfa()
    words = ["freaking", "jerk"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "freaking" in matches
    assert "jerk" in matches


def test_offensive_clean_words():
    dfa = build_offensive_language_dfa()
    words = ["wonderful", "amazing"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_detect_spam_words():
    dfa = build_spam_detection_dfa()
    words = ["buy", "now"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "buy" in matches or "now" in matches


def test_no_spam_detected():
    dfa = build_spam_detection_dfa()
    words = ["hello", "friends"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_spam_free_money():
    dfa = build_spam_detection_dfa()
    words = ["free", "money"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "free" in matches or "money" in matches


def test_spam_empty_list():
    dfa = build_spam_detection_dfa()
    words = []
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_spam_crypto_terms():
    dfa = build_spam_detection_dfa()
    words = ["bitcoin", "crypto"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "bitcoin" in matches or "crypto" in matches


def test_spam_normal_conversation():
    dfa = build_spam_detection_dfa()
    words = ["normal", "conversation"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_hate_speech_words_is_set():
    assert isinstance(HATE_SPEECH_WORDS, set)


def test_offensive_words_is_set():
    assert isinstance(OFFENSIVE_WORDS, set)


def test_spam_phrases_is_set():
    assert isinstance(SPAM_PHRASES, set)


def test_hate_speech_words_not_empty():
    assert len(HATE_SPEECH_WORDS) > 0


def test_offensive_words_not_empty():
    assert len(OFFENSIVE_WORDS) > 0


def test_spam_phrases_not_empty():
    assert len(SPAM_PHRASES) > 0


def test_hate_speech_words_lowercase():
    for word in HATE_SPEECH_WORDS:
        assert word == word.lower()


def test_offensive_words_lowercase():
    for word in OFFENSIVE_WORDS:
        assert word == word.lower()


def test_spam_phrases_lowercase():
    for phrase in SPAM_PHRASES:
        assert phrase == phrase.lower()


def test_hate_speech_contains_expected_words():
    expected = ['hate', 'stupid', 'idiot', 'moron']
    for word in expected:
        assert word in HATE_SPEECH_WORDS


def test_offensive_contains_expected_words():
    expected = ['damn', 'hell', 'sucks']
    for word in expected:
        assert word in OFFENSIVE_WORDS


def test_spam_contains_expected_phrases():
    expected = ['buy', 'free', 'money']
    for phrase in expected:
        assert phrase in SPAM_PHRASES


def test_check_hate_word_positive():
    dfa = build_hate_speech_dfa()
    detected, _ = check_words_against_dfa(["stupid"], dfa)
    assert detected == True


def test_check_hate_word_negative():
    dfa = build_hate_speech_dfa()
    detected, _ = check_words_against_dfa(["hello"], dfa)
    assert detected == False


def test_check_offensive_word_positive():
    dfa = build_offensive_language_dfa()
    detected, _ = check_words_against_dfa(["sucks"], dfa)
    assert detected == True


def test_check_offensive_word_negative():
    dfa = build_offensive_language_dfa()
    detected, _ = check_words_against_dfa(["great"], dfa)
    assert detected == False


def test_check_empty_string():
    dfa = build_hate_speech_dfa()
    detected, _ = check_words_against_dfa([""], dfa)
    assert detected == False


def test_check_case_insensitive():
    dfa = build_hate_speech_dfa()
    detected, matches = check_words_against_dfa(["STUPID"], dfa)
    assert detected == True
    assert "stupid" in matches


def test_dfa_with_empty_list():
    hate_dfa = build_hate_speech_dfa()
    offensive_dfa = build_offensive_language_dfa()
    spam_dfa = build_spam_detection_dfa()
    
    detected, matches = check_words_against_dfa([], hate_dfa)
    assert detected == False
    assert matches == []
    
    detected, matches = check_words_against_dfa([], offensive_dfa)
    assert detected == False
    assert matches == []
    
    detected, matches = check_words_against_dfa([], spam_dfa)
    assert detected == False
    assert matches == []


def test_dfa_with_single_character():
    dfa = build_hate_speech_dfa()
    words = ["a", "b"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_dfa_with_repeated_words():
    dfa = build_hate_speech_dfa()
    words = ["stupid", "stupid", "stupid"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert matches.count("stupid") == 1


def test_dfa_with_special_characters():
    dfa = build_hate_speech_dfa()
    words = ["@#$%"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False


def test_dfa_with_mixed_case():
    dfa = build_hate_speech_dfa()
    words = ["Stupid", "STUPID", "stupid"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == True
    assert "stupid" in matches


def test_dfa_with_unicode():
    dfa = build_hate_speech_dfa()
    words = ["café", "naïve"]
    detected, matches = check_words_against_dfa(words, dfa)
    assert detected == False
    assert matches == []


def test_dfa_accepts_proper_symbols():
    dfa = build_hate_speech_dfa()
    sequence = [Symbol("stupid")]
    assert dfa.accepts(sequence) == True


def test_dfa_rejects_safe_symbols():
    dfa = build_hate_speech_dfa()
    sequence = [Symbol("hello")]
    assert dfa.accepts(sequence) == False


def test_multiple_dfas_independent():
    hate_dfa = build_hate_speech_dfa()
    offensive_dfa = build_offensive_language_dfa()
    
    hate_detected, _ = check_words_against_dfa(["stupid"], hate_dfa)
    offensive_detected, _ = check_words_against_dfa(["stupid"], offensive_dfa)
    
    assert hate_detected == True
    assert offensive_detected == False


def test_word_not_in_any_set():
    hate_dfa = build_hate_speech_dfa()
    offensive_dfa = build_offensive_language_dfa()
    spam_dfa = build_spam_detection_dfa()
    
    words = ["randomword"]
    
    detected1, _ = check_words_against_dfa(words, hate_dfa)
    detected2, _ = check_words_against_dfa(words, offensive_dfa)
    detected3, _ = check_words_against_dfa(words, spam_dfa)
    
    assert detected1 == False
    assert detected2 == False
    assert detected3 == False


def test_hate_speech_word_count():
    assert len(HATE_SPEECH_WORDS) > 10


def test_offensive_word_count():
    assert len(OFFENSIVE_WORDS) > 10


def test_spam_phrases_count():
    assert len(SPAM_PHRASES) > 10


def test_total_patterns_count():
    total = len(HATE_SPEECH_WORDS) + len(OFFENSIVE_WORDS) + len(SPAM_PHRASES)
    assert total > 30


def test_no_word_overlap_hate_offensive():
    overlap = HATE_SPEECH_WORDS & OFFENSIVE_WORDS
    assert len(overlap) == 0


def test_word_sets_are_distinct():
    assert HATE_SPEECH_WORDS != OFFENSIVE_WORDS
    assert HATE_SPEECH_WORDS != SPAM_PHRASES
    assert OFFENSIVE_WORDS != SPAM_PHRASES

def test_classify_post_safe_content():
    """Test classification of safe, clean content"""
    words = ["hello", "world", "nice", "day"]
    tokenized_data = {
        'hashtags': ['#hello'],
        'urls': ['https://example.com'],
        'mentions': ['@user']
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'safe'
    assert violations == []


def test_classify_post_hate_speech_violation():
    """Test classification of hate speech content"""
    words = ["you", "are", "stupid", "idiot"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert len(violations) > 0
    assert any('hate_speech' in v for v in violations)
    assert any('stupid' in v for v in violations)


def test_classify_post_offensive_needs_review():
    """Test classification of offensive content that needs review"""
    words = ["this", "sucks", "really", "badly"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'needs_review'
    assert len(violations) > 0
    assert any('offensive' in v for v in violations)


def test_classify_post_spam_text_violation():
    """Test classification of spam text content"""
    words = ["buy", "now", "free", "money"]
    tokenized_data = {
        'hashtags': ['#sale'],
        'urls': ['https://spam.com'],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert len(violations) > 0
    assert any('spam' in v for v in violations)


def test_classify_post_spam_pattern_violation():
    """Test classification of spam based on excessive hashtags/urls"""
    words = ["check", "out", "my", "page"]
    tokenized_data = {
        'hashtags': ['#tag1', '#tag2', '#tag3', '#tag4', '#tag5', 
                     '#tag6', '#tag7', '#tag8', '#tag9', '#tag10', '#tag11'],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert len(violations) > 0
    assert any('spam' in v for v in violations)


def test_classify_post_excessive_urls():
    """Test classification with excessive URLs"""
    words = ["visit", "these", "sites"]
    tokenized_data = {
        'hashtags': [],
        'urls': ['https://site1.com', 'https://site2.com', 
                 'https://site3.com', 'https://site4.com'],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert any('spam' in v for v in violations)


def test_classify_post_empty_words():
    """Test classification with empty word list"""
    words = []
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'safe'
    assert violations == []


def test_classify_post_mixed_violations():
    """Test that hate speech takes precedence over other violations"""
    words = ["you", "stupid", "buy", "now"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert any('hate_speech' in v for v in violations)


def test_classify_post_case_insensitive():
    """Test classification is case insensitive"""
    words = ["STUPID", "IDIOT"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert len(violations) > 0


def test_classify_post_returns_correct_violation_format():
    """Test that violations are formatted correctly"""
    words = ["stupid"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert len(violations) > 0
    assert ':' in violations[0]
    assert 'hate_speech' in violations[0]
    assert 'stupid' in violations[0]


def test_classify_post_multiple_hate_words():
    """Test classification with multiple hate speech words"""
    words = ["you", "stupid", "moron", "idiot"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert len(violations) >= 3
    assert all('hate_speech' in v for v in violations)


def test_classify_post_multiple_offensive_words():
    """Test classification with multiple offensive words"""
    words = ["damn", "hell", "sucks"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'needs_review'
    assert len(violations) >= 3
    assert all('offensive' in v for v in violations)


def test_classify_post_spam_with_both_text_and_pattern():
    """Test spam detection with both text spam and pattern spam"""
    words = ["buy", "now", "free"]
    tokenized_data = {
        'hashtags': ['#tag1', '#tag2', '#tag3', '#tag4', '#tag5',
                     '#tag6', '#tag7', '#tag8', '#tag9', '#tag10', '#tag11'],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'violation'
    assert len(violations) > 0
    assert any('spam' in v for v in violations)


def test_classify_post_only_safe_tokens():
    """Test with only safe special tokens"""
    words = ["hello", "friends"]
    tokenized_data = {
        'hashtags': ['#hello', '#world'],
        'urls': ['https://example.com'],
        'mentions': ['@friend1', '@friend2']
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'safe'
    assert violations == []


def test_classify_post_boundary_hashtags():
    """Test classification at hashtag limit boundary"""
    words = ["check", "this", "out"]
    tokenized_data = {
        'hashtags': ['#tag' + str(i) for i in range(10)],  # Exactly 10
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'safe'
    assert violations == []


def test_classify_post_boundary_urls():
    """Test classification at URL limit boundary"""
    words = ["visit", "these"]
    tokenized_data = {
        'hashtags': [],
        'urls': ['https://site' + str(i) + '.com' for i in range(3)],  # Exactly 3
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'safe'
    assert violations == []


def test_classify_post_offensive_without_hate():
    """Test that offensive alone doesn't cause violation"""
    words = ["damn", "this", "is", "bad"]
    tokenized_data = {
        'hashtags': [],
        'urls': [],
        'mentions': []
    }
    
    category, violations = classify_post(words, tokenized_data)
    
    assert category == 'needs_review'
    assert not any('hate_speech' in v for v in violations)
    assert any('offensive' in v for v in violations)


def test_classify_post_returns_tuple():
    """Test that classify_post returns a tuple"""
    words = ["hello"]
    tokenized_data = {'hashtags': [], 'urls': [], 'mentions': []}
    
    result = classify_post(words, tokenized_data)
    
    assert isinstance(result, tuple)
    assert len(result) == 2


def test_classify_post_returns_string_category():
    """Test that category is a string"""
    words = ["hello"]
    tokenized_data = {'hashtags': [], 'urls': [], 'mentions': []}
    
    category, violations = classify_post(words, tokenized_data)
    
    assert isinstance(category, str)
    assert category in ['safe', 'needs_review', 'violation']


def test_classify_post_returns_list_violations():
    """Test that violations is a list"""
    words = ["stupid"]
    tokenized_data = {'hashtags': [], 'urls': [], 'mentions': []}
    
    category, violations = classify_post(words, tokenized_data)
    
    assert isinstance(violations, list)

def test_classify_post_single_common_spam_word_is_safe():
    """A single everyday word from the spam list must not block a post"""
    words = ["see", "you", "here", "tomorrow"]
    tokenized_data = {'hashtags': [], 'urls': [], 'mentions': []}

    category, violations = classify_post(words, tokenized_data)

    assert category == 'safe'
    assert violations == []


def test_classify_post_two_spam_words_is_violation():
    words = ["click", "here"]
    tokenized_data = {'hashtags': [], 'urls': [], 'mentions': []}

    category, violations = classify_post(words, tokenized_data)

    assert category == 'violation'
    assert any(v.startswith('spam:') for v in violations)
