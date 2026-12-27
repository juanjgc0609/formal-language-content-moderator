import pytest

import src.util.helpers as h


def test_valid_text_input():
    """Test that valid text passes validation"""
    is_valid, error = h.validate_text_input("Hello world")
    
    assert is_valid is True
    assert error is None

def test_empty_string_input():
    """Test that empty string fails validation"""
    is_valid, error = h.validate_text_input("")
    
    assert is_valid is False
    assert error is not None
    assert "non-empty string" in error

def test_none_input():
    """Test that None input fails validation"""
    is_valid, error = h.validate_text_input(None)
    
    assert is_valid is False
    assert error is not None

def test_non_string_input():
    """Test that non-string input fails validation"""
    is_valid, error = h.validate_text_input(123)
    
    assert is_valid is False
    assert error is not None

def test_list_input():
    """Test that list input fails validation"""
    is_valid, error = h.validate_text_input(["hello"])
    
    assert is_valid is False
    assert error is not None

def test_valid_list_input():
    """Test that valid list passes validation"""
    is_valid, error = h.validate_list_input(["item1", "item2"])
    
    assert is_valid is True
    assert error is None

def test_empty_list_input():
    """Test that empty list fails validation"""
    is_valid, error = h.validate_list_input([])
    
    assert is_valid is False
    assert error is not None
    assert "non-empty list" in error

def test_none_list_input():
    """Test that None input fails validation"""
    is_valid, error = h.validate_list_input(None)
    
    assert is_valid is False
    assert error is not None

def test_non_list_input():
    """Test that non-list input fails validation"""
    is_valid, error = h.validate_list_input("not a list")
    
    assert is_valid is False
    assert error is not None

def test_valid_post_content():
    """Test that valid post content passes validation"""
    is_valid, error = h.validate_post_content("Hello world")
    
    assert is_valid is True
    assert error is None

def test_empty_post_content():
    """Test that empty post fails validation"""
    is_valid, error = h.validate_post_content("")
    
    assert is_valid is False
    assert "cannot be empty" in error

def test_whitespace_only_content():
    """Test that whitespace-only post fails validation"""
    is_valid, error = h.validate_post_content("   ")
    
    assert is_valid is False
    assert "whitespace" in error

def test_non_string_content():
    """Test that non-string content fails validation"""
    is_valid, error = h.validate_post_content(123)
    
    assert is_valid is False
    assert "must be a string" in error

def test_too_long_content():
    """Test that content exceeding max length fails validation"""
    long_text = "a" * (h.MAX_POST_LENGTH + 1)
    is_valid, error = h.validate_post_content(long_text)
    
    assert is_valid is False
    assert "too long" in error

def test_max_length_boundary():
    """Test content at exactly max length"""
    text = "a" * h.MAX_POST_LENGTH
    is_valid, error = h.validate_post_content(text)
    
    assert is_valid is True
    assert error is None

def test_no_spam_patterns():
    """Test that normal post has no spam patterns"""
    tokenized = {
        'hashtags': ['#python', '#coding'],
        'urls': ['https://example.com']
    }
    
    assert h.check_spam_patterns(tokenized) is False

def test_excessive_hashtags():
    """Test detection of excessive hashtags"""
    tokenized = {
        'hashtags': [f'#tag{i}' for i in range(h.MAX_HASHTAGS + 1)],
        'urls': []
    }
    
    assert h.check_spam_patterns(tokenized) is True

def test_excessive_urls():
    """Test detection of excessive URLs"""
    tokenized = {
        'hashtags': [],
        'urls': [f'https://site{i}.com' for i in range(h.MAX_URLS + 1)]
    }
    
    assert h.check_spam_patterns(tokenized) is True

def test_hashtag_boundary():
    """Test exactly at hashtag limit"""
    tokenized = {
        'hashtags': [f'#tag{i}' for i in range(h.MAX_HASHTAGS)],
        'urls': []
    }
    
    assert h.check_spam_patterns(tokenized) is False

def test_url_boundary():
    """Test exactly at URL limit"""
    tokenized = {
        'hashtags': [],
        'urls': [f'https://site{i}.com' for i in range(h.MAX_URLS)]
    }
    
    assert h.check_spam_patterns(tokenized) is False

def test_timestamp_format():
    """Test that timestamp is in ISO format"""
    timestamp = h.get_timestamp()
    
    assert isinstance(timestamp, str)
    assert 'T' in timestamp

def test_timestamp_uniqueness():
    """Test that consecutive timestamps are different"""
    import time
    
    ts1 = h.get_timestamp()
    time.sleep(0.01)
    ts2 = h.get_timestamp()
    
    assert ts1 != ts2

def test_stats_calculation_all_elements():
    """Test stats calculation with all element types"""
    tokenized = {
        'mentions': ['@user1', '@user2'],
        'hashtags': ['#tag1', '#tag2', '#tag3'],
        'urls': ['https://example.com'],
        'emojis': ['😊', '🚀'],
        'original_text': 'Hello world',
        'normalized_text': 'hello world'
    }
    
    stats = h.calculate_stats(tokenized)
    
    assert stats['mention_count'] == 2
    assert stats['hashtag_count'] == 3
    assert stats['url_count'] == 1
    assert stats['emoji_count'] == 2
    assert stats['original_length'] == 11
    assert stats['normalized_length'] == 11

def test_stats_calculation_empty_elements():
    """Test stats calculation with no elements"""
    tokenized = {
        'mentions': [],
        'hashtags': [],
        'urls': [],
        'emojis': [],
        'original_text': '',
        'normalized_text': ''
    }
    
    stats = h.calculate_stats(tokenized)
    
    assert stats['mention_count'] == 0
    assert stats['hashtag_count'] == 0
    assert stats['url_count'] == 0
    assert stats['emoji_count'] == 0
    assert stats['original_length'] == 0
    assert stats['normalized_length'] == 0

def test_batch_stats_calculation():
    """Test batch statistics calculation"""
    results = [
        {
            'success': True,
            'data': {
                'mentions': ['@user1'],
                'hashtags': ['#tag1', '#tag2'],
                'urls': ['https://example.com'],
                'emojis': ['😊'],
                'original_text': 'Hello world'
            }
        },
        {
            'success': True,
            'data': {
                'mentions': ['@user2', '@user3'],
                'hashtags': ['#tag3'],
                'urls': [],
                'emojis': ['🚀', '💻'],
                'original_text': 'Test post'
            }
        }
    ]
    
    batch_stats = h.calculate_batch_stats(results)
    
    assert batch_stats['total_mentions'] == 3
    assert batch_stats['total_hashtags'] == 3
    assert batch_stats['total_urls'] == 1
    assert batch_stats['total_emojis'] == 3
    assert batch_stats['avg_post_length'] > 0

def test_batch_stats_empty_results():
    """Test batch stats with no successful results"""
    results = [
        {'success': False, 'data': None}
    ]
    
    batch_stats = h.calculate_batch_stats(results)
    
    assert batch_stats['total_mentions'] == 0
    assert batch_stats['total_hashtags'] == 0
    assert batch_stats['total_urls'] == 0
    assert batch_stats['total_emojis'] == 0
    assert batch_stats['avg_post_length'] == 0

def test_batch_stats_mixed_results():
    """Test batch stats with mixed success/failure"""
    results = [
        {
            'success': True,
            'data': {
                'mentions': ['@user1'],
                'hashtags': [],
                'urls': [],
                'emojis': [],
                'original_text': 'Hello'
            }
        },
        {
            'success': False,
            'data': None
        }
    ]
    
    batch_stats = h.calculate_batch_stats(results)
    
    assert batch_stats['total_mentions'] == 1
    assert batch_stats['avg_post_length'] == 5.0

def test_summary_with_all_elements():
    """Test summary with all element types present"""
    text = "Hello @user check #python at https://example.com 😊"
    summary = h.get_post_summary(text)
    
    assert summary['has_mentions'] is True
    assert summary['has_hashtags'] is True
    assert summary['has_urls'] is True
    assert summary['has_emojis'] is True
    assert summary['char_count'] > 0
    assert summary['normalized_length'] > 0

def test_summary_plain_text():
    """Test summary with plain text only"""
    text = "Just plain text"
    summary = h.get_post_summary(text)
    
    assert summary['has_mentions'] is False
    assert summary['has_hashtags'] is False
    assert summary['has_urls'] is False
    assert summary['has_emojis'] is False
    assert summary['char_count'] == 15

def test_summary_partial_elements():
    """Test summary with some elements"""
    text = "Hello @user and #tag"
    summary = h.get_post_summary(text)
    
    assert summary['has_mentions'] is True
    assert summary['has_hashtags'] is True
    assert summary['has_urls'] is False
    assert summary['has_emojis'] is False

def test_text_preparation():
    """Test that text is properly prepared for moderation"""
    text = "Hello World Test"
    words = h.prepare_text_for_moderation(text)
    
    assert isinstance(words, list)
    assert len(words) > 0

def test_empty_text_preparation():
    """Test preparation of empty text"""
    words = h.prepare_text_for_moderation("")
    
    assert isinstance(words, list)
    assert len(words) == 0