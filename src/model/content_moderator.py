from pyformlang.finite_automaton import DeterministicFiniteAutomaton, State, Symbol
import src.util.words as w

# Spam words are common on their own ("here", "now", "time"),
# so text alone counts as spam only when at least this many distinct spam words appear.
SPAM_TEXT_MIN_MATCHES = 2


def build_hate_speech_dfa():
    """Build DFA to detect hate speech words"""
    dfa = DeterministicFiniteAutomaton()
    
    q0 = State("q0")
    q1 = State("q1")
    
    dfa.add_start_state(q0)
    dfa.add_final_state(q1)
    
    for word in w.HATE_SPEECH_WORDS:
        dfa.add_transition(q0, Symbol(word), q1)
    
    for word in w.HATE_SPEECH_WORDS:
        dfa.add_transition(q1, Symbol(word), q1)
    
    return dfa


def build_offensive_language_dfa():
    """Build DFA to detect offensive language"""
    dfa = DeterministicFiniteAutomaton()
    
    q0 = State("q0")
    q1 = State("q1")
    
    dfa.add_start_state(q0)
    dfa.add_final_state(q1)
    
    for word in w.OFFENSIVE_WORDS:
        dfa.add_transition(q0, Symbol(word), q1)
    
    for word in w.OFFENSIVE_WORDS:
        dfa.add_transition(q1, Symbol(word), q1)
    
    return dfa


def build_spam_detection_dfa():
    """Build DFA to detect spam phrases"""
    dfa = DeterministicFiniteAutomaton()
    
    q0 = State("q0")
    q1 = State("q1")
    
    dfa.add_start_state(q0)
    dfa.add_final_state(q1)
    
    for phrase in w.SPAM_PHRASES:
        dfa.add_transition(q0, Symbol(phrase), q1)
    
    for phrase in w.SPAM_PHRASES:
        dfa.add_transition(q1, Symbol(phrase), q1)
    
    return dfa


def check_words_against_dfa(words, dfa):
    """
    Check if any word in the list matches the DFA
    Returns: (has_match, list_of_matches)
    """
    if not words:
        return False, []
    
    matches = []
    
    for word in words:
        word_lower = word.lower()
        sequence = [Symbol(word_lower)]
        
        if dfa.accepts(sequence):
            matches.append(word_lower)
    
    unique_matches = []
    seen = set()
    for match in matches:
        if match not in seen:
            seen.add(match)
            unique_matches.append(match)
    
    return len(unique_matches) > 0, unique_matches


def classify_post(words, tokenized_data):
    """
    Classify post into: safe, needs_review, or violation
    Based on DFA analysis of hate speech, offensive language, and spam
    
    Args:
        words: List of cleaned words from normalized text
        tokenized_data: Dictionary with mentions, hashtags, urls, etc.
    
    Returns:
        tuple: (category, violations_list)
            category: 'safe' | 'needs_review' | 'violation'
            violations: List of violation strings like "hate_speech: word"
    """
    from src.util.helpers import check_spam_patterns
    
    hate_dfa = build_hate_speech_dfa()
    offensive_dfa = build_offensive_language_dfa()
    spam_dfa = build_spam_detection_dfa()
    
    has_hate, hate_sequences = check_words_against_dfa(words, hate_dfa)
    has_offensive, offensive_sequences = check_words_against_dfa(words, offensive_dfa)
    _, spam_sequences = check_words_against_dfa(words, spam_dfa)
    has_spam_text = len(spam_sequences) >= SPAM_TEXT_MIN_MATCHES
    
    has_spam_patterns = check_spam_patterns(tokenized_data)
    has_spam = has_spam_text or has_spam_patterns
    
    violations = []
    category = 'safe'
    
    if has_hate:
        violations.extend([f"hate_speech: {seq}" for seq in hate_sequences])
        category = 'violation'
    
    if has_offensive:
        violations.extend([f"offensive: {seq}" for seq in offensive_sequences])
        if category != 'violation':
            category = 'needs_review'
    
    if has_spam:
        if has_spam_text:
            violations.extend([f"spam: {seq}" for seq in spam_sequences])
        if has_spam_patterns:
            violations.append("spam: excessive_links_or_hashtags")
        category = 'violation'
    
    return category, violations