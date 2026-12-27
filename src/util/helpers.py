from datetime import datetime

MAX_POST_LENGTH = 5000
MAX_HASHTAGS = 10
MAX_URLS = 3


def validate_text_input(text):
    if not text or not isinstance(text, str):
        return False, 'Invalid input: text must be a non-empty string'
    return True, None


def validate_list_input(items):
    if not items or not isinstance(items, list):
        return False, 'Invalid input: posts must be a non-empty list'
    return True, None


def validate_post_content(text):
    if not text:
        return False, "Post text cannot be empty"
    
    if not isinstance(text, str):
        return False, "Post text must be a string"
    
    if len(text.strip()) == 0:
        return False, "Post text cannot be only whitespace"
    
    if len(text) > MAX_POST_LENGTH:
        return False, f"Post text too long (max {MAX_POST_LENGTH} characters)"
    
    return True, None


def prepare_text_for_moderation(text):
    import src.model.preprocessing as pp  # FIXED: Added 'src.'
    return pp.prepare_words(text)


def check_spam_patterns(tokenized_data):
    hashtag_count = len(tokenized_data.get('hashtags', []))
    url_count = len(tokenized_data.get('urls', []))
    
    return hashtag_count > MAX_HASHTAGS or url_count > MAX_URLS


def get_timestamp():
    return datetime.now().isoformat()


def calculate_stats(tokenized_result):
    return {
        'mention_count': len(tokenized_result.get('mentions', [])),
        'hashtag_count': len(tokenized_result.get('hashtags', [])),
        'url_count': len(tokenized_result.get('urls', [])),
        'emoji_count': len(tokenized_result.get('emojis', [])),
        'original_length': len(tokenized_result.get('original_text', '')),
        'normalized_length': len(tokenized_result.get('normalized_text', ''))
    }


def calculate_batch_stats(results):
    successful_results = [r['data'] for r in results if r['success'] and r['data']]
    
    if not successful_results:
        return {
            'total_mentions': 0,
            'total_hashtags': 0,
            'total_urls': 0,
            'total_emojis': 0,
            'avg_post_length': 0
        }
    
    total_mentions = sum(len(r.get('mentions', [])) for r in successful_results)
    total_hashtags = sum(len(r.get('hashtags', [])) for r in successful_results)
    total_urls = sum(len(r.get('urls', [])) for r in successful_results)
    total_emojis = sum(len(r.get('emojis', [])) for r in successful_results)
    
    total_length = sum(len(r.get('original_text', '')) for r in successful_results)
    avg_length = total_length / len(successful_results)
    
    return {
        'total_mentions': total_mentions,
        'total_hashtags': total_hashtags,
        'total_urls': total_urls,
        'total_emojis': total_emojis,
        'avg_post_length': round(avg_length, 2)
    }


def get_post_summary(text):
    import src.model.preprocessing as pp  # FIXED: Added 'src.'
    
    return {
        'has_mentions': len(pp.extract_mentions(text)) > 0,
        'has_hashtags': len(pp.extract_hashtags(text)) > 0,
        'has_urls': len(pp.extract_urls(text)) > 0,
        'has_emojis': len(pp.extract_emojis(text)) > 0,
        'char_count': len(text),
        'normalized_length': len(pp.normalize_text(text))
    }