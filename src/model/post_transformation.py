from pyformlang.fst import FST
import src.util.words as w
import src.model.post_validator as pv


def build_offensive_word_fst():
    """
    Build FST to replace offensive/hate words with ###
    """
    fst = FST()
    
    all_offensive = w.HATE_SPEECH_WORDS.union(w.OFFENSIVE_WORDS)
    
    transitions = []
    
    for word in all_offensive:
        transitions.append(('start', word, 'replaced', ['###']))
    
    fst.add_transitions(transitions)
    fst.add_start_state('start')
    fst.add_final_state('replaced')
    
    return fst


def get_offensive_words_set():
    """Get all offensive words for direct lookup"""
    return w.HATE_SPEECH_WORDS.union(w.OFFENSIVE_WORDS)


def apply_fst_to_text(text, fst):
    """
    Apply FST logic to transform text by replacing offensive words
    Returns transformed text and list of replacements made
    """
    if not text:
        return text, []
    
    offensive_words = get_offensive_words_set()
    
    words = text.split()
    transformed_words = []
    replacements = []
    
    for word in words:
        original_word = word
        
        word_clean = word.lower()
        for punct in '.,!?";:()¡¿*-':
            word_clean = word_clean.replace(punct, '')
        
        if word_clean in offensive_words:
            transformed_words.append('***')
            replacements.append(word_clean)
        else:
            transformed_words.append(original_word)
    
    return ' '.join(transformed_words), replacements


def transform_post_text(text):
    """
    Transform post by replacing offensive words using FST and converting emoticons to emojis
    Returns censored text and list of replaced words
    """
    if not text:
        return text, []
    
    text_with_emojis = pv.convert_emoticons_to_emoji(text)
    
    fst = build_offensive_word_fst()
    censored_text, replacements = apply_fst_to_text(text_with_emojis, fst)
    
    return censored_text, replacements


def generate_moderation_actions(category, violations):
    """
    Generate list of suggested actions based on moderation result
    """
    actions = []
    
    if category == 'safe':
        actions.append({
            'type': 'approve',
            'description': 'Approve and publish post',
            'automatic': True
        })
    
    elif category == 'needs_review':
        actions.extend([
            {
                'type': 'flag_review',
                'description': 'Flag post for manual review',
                'automatic': True
            },
            {
                'type': 'notify_user',
                'description': 'Send warning to user',
                'automatic': False
            }
        ])
    
    elif category == 'violation':
        actions.extend([
            {
                'type': 'block',
                'description': 'Block post from publication',
                'automatic': True
            },
            {
                'type': 'blur_content',
                'description': 'Hide behind content warning',
                'automatic': False
            }
        ])
        
        has_hate = any('hate_speech' in v for v in violations)
        if has_hate:
            actions.append({
                'type': 'account_warning',
                'description': 'Issue warning to account',
                'automatic': True
            })
    
    return actions


def generate_warning_message(category, violations):
    """
    Generate warning message based on violation type
    """
    if category == 'safe':
        return None
    
    elif category == 'needs_review':
        return 'This post contains potentially offensive content and will be reviewed.'
    
    elif category == 'violation':
        violation_types = set()
        for v in violations:
            if ':' in v:
                vtype = v.split(':')[0]
                violation_types.add(vtype)
        
        if 'hate_speech' in violation_types:
            return 'This post has been blocked due to hate speech violations.'
        elif 'spam' in violation_types:
            return 'This post has been blocked due to spam detection.'
        else:
            return 'This post violates community guidelines and has been blocked.'
    
    return 'Content moderation required.'