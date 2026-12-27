import pytest

import src.controller.controller as ctrl


def test_valid_post_processing():
    """Test processing a valid post returns success"""
    result = ctrl.process_single_post("Hello @user check #python")
    
    assert result['success'] is True
    assert result['error'] is None
    assert result['data'] is not None
    assert 'mentions' in result['data']
    assert 'hashtags' in result['data']
    assert 'processed_at' in result['data']
    assert 'stats' in result['data']

def test_empty_text_input():
    """Test that empty text returns error"""
    result = ctrl.process_single_post("")
    
    assert result['success'] is False
    assert result['error'] is not None
    assert result['data'] is None

def test_none_input():
    """Test that None input returns error"""
    result = ctrl.process_single_post(None)
    
    assert result['success'] is False
    assert result['error'] is not None

def test_non_string_input():
    """Test that non-string input returns error"""
    result = ctrl.process_single_post(123)
    
    assert result['success'] is False
    assert result['error'] is not None

def test_post_with_all_elements():
    """Test processing post with mentions, hashtags, URLs, and emojis"""
    text = "Hey @john! Check #python at https://python.org 🚀"
    result = ctrl.process_single_post(text)
    
    assert result['success'] is True
    assert len(result['data']['mentions']) > 0
    assert len(result['data']['hashtags']) > 0
    assert len(result['data']['urls']) > 0
    assert len(result['data']['emojis']) > 0

def test_stats_calculation():
    """Test that stats are correctly calculated"""
    result = ctrl.process_single_post("Hello @user #tag")
    
    assert result['success'] is True
    stats = result['data']['stats']
    assert 'mention_count' in stats
    assert 'hashtag_count' in stats
    assert stats['mention_count'] == 1
    assert stats['hashtag_count'] == 1

def test_batch_processing_success():
    """Test processing multiple valid posts"""
    posts = [
        "Hello @user1",
        "Check #python",
        "Visit https://example.com"
    ]
    result = ctrl.process_multiple_posts(posts)
    
    assert result['success'] is True
    assert result['data']['total_posts'] == 3
    assert result['data']['successful'] == 3
    assert result['data']['failed'] == 0

def test_empty_list_input():
    """Test that empty list returns error"""
    result = ctrl.process_multiple_posts([])
    
    assert result['success'] is False
    assert result['error'] is not None

def test_none_list_input():
    """Test that None input returns error"""
    result = ctrl.process_multiple_posts(None)
    
    assert result['success'] is False
    assert result['error'] is not None

def test_mixed_valid_invalid_posts():
    """Test batch with both valid and invalid posts"""
    posts = [
        "Valid post @user",
        "",
        "Another valid #tag"
    ]
    result = ctrl.process_multiple_posts(posts)
    
    assert result['success'] is True
    assert result['data']['successful'] == 2
    assert result['data']['failed'] == 1

def test_batch_stats_calculation():
    """Test that batch statistics are correctly calculated"""
    posts = [
        "Hello @user1 #tag1",
        "Hi @user2 #tag2 https://example.com"
    ]
    result = ctrl.process_multiple_posts(posts)
    
    assert result['success'] is True
    batch_stats = result['data']['batch_stats']
    assert 'total_mentions' in batch_stats
    assert 'total_hashtags' in batch_stats
    assert batch_stats['total_mentions'] == 2
    assert batch_stats['total_hashtags'] == 2

def test_valid_post_summary():
    """Test getting summary of valid post"""
    result = ctrl.get_post_summary("Hello @user #tag https://example.com 😊")
    
    assert result['valid'] is True
    assert result['error'] is None
    assert result['summary'] is not None
    assert result['summary']['has_mentions'] is True
    assert result['summary']['has_hashtags'] is True
    assert result['summary']['has_urls'] is True
    assert result['summary']['has_emojis'] is True

def test_empty_post_summary():
    """Test that empty post returns error"""
    result = ctrl.get_post_summary("")
    
    assert result['valid'] is False
    assert result['error'] is not None

def test_plain_text_summary():
    """Test summary of plain text without special elements"""
    result = ctrl.get_post_summary("Just plain text")
    
    assert result['valid'] is True
    assert result['summary']['has_mentions'] is False
    assert result['summary']['has_hashtags'] is False
    assert result['summary']['has_urls'] is False
    assert result['summary']['has_emojis'] is False

def test_safe_post_moderation():
    """Test moderation of safe post"""
    result = ctrl.moderate_post("Hello world, nice day!")
    
    assert result['success'] is True
    assert result['data']['category'] == 'safe'
    assert len(result['data']['violations']) == 0

def test_violation_post_moderation():
    """Test moderation of post with violations"""
    result = ctrl.moderate_post("You are stupid and idiot")
    
    assert result['success'] is True
    assert result['data']['category'] == 'violation'
    assert len(result['data']['violations']) > 0

def test_needs_review_post_moderation():
    """Test moderation of post needing review"""
    result = ctrl.moderate_post("This really sucks badly")
    
    assert result['success'] is True
    assert result['data']['category'] == 'needs_review'
    assert len(result['data']['violations']) > 0

def test_empty_text_moderation():
    """Test that empty text returns error"""
    result = ctrl.moderate_post("")
    
    assert result['success'] is False
    assert result['error'] is not None

def test_batch_moderation_success():
    """Test moderating multiple posts"""
    posts = [
        "Hello world",
        "You are stupid",
        "This sucks"
    ]
    result = ctrl.moderate_multiple_posts(posts)
    
    assert result['success'] is True
    assert result['data']['total_posts'] == 3
    assert 'summary' in result['data']
    assert 'safe' in result['data']['summary']
    assert 'violation' in result['data']['summary']
    assert 'needs_review' in result['data']['summary']

def test_empty_list_moderation():
    """Test that empty list returns error"""
    result = ctrl.moderate_multiple_posts([])
    
    assert result['success'] is False
    assert result['error'] is not None

def test_safe_post_transformation():
    """Test transformation of safe post"""
    result = ctrl.transform_post("Hello world, nice day!")
    
    assert result['success'] is True
    assert result['data']['category'] == 'safe'
    assert result['data']['requires_moderation'] is False

def test_offensive_post_transformation():
    """Test transformation censors offensive words"""
    result = ctrl.transform_post("You are stupid")
    
    assert result['success'] is True
    assert result['data']['transformed_text'] != result['data']['original_text']
    assert '***' in result['data']['transformed_text']
    assert len(result['data']['replacements']) > 0

def test_transformation_with_warning():
    """Test that transformation includes warning for violations"""
    result = ctrl.transform_post("You are stupid idiot")
    
    assert result['success'] is True
    assert result['data']['warning'] is not None
    assert len(result['data']['suggested_actions']) > 0

def test_empty_text_transformation():
    """Test that empty text returns error"""
    result = ctrl.transform_post("")
    
    assert result['success'] is False
    assert result['error'] is not None

def test_valid_post_visualization():
    """Test visualization of valid post"""
    result = ctrl.validate_and_visualize_post("Hello @user check #python")
    
    assert result['success'] is True
    assert result['data']['valid'] is True
    assert result['data']['html_preview'] is not None
    assert result['data']['full_html_page'] is not None

def test_visualization_with_transformed_text():
    """Test visualization with different display text"""
    result = ctrl.validate_and_visualize_post(
        "Hello stupid world",
        display_text="Hello *** world"
    )
    
    assert result['success'] is True
    assert '***' in result['data']['html_preview']

def test_empty_text_visualization():
    """Test that empty text returns error"""
    result = ctrl.validate_and_visualize_post("")
    
    assert result['success'] is False
    assert result['error'] is not None

def test_enhancement_suggestions():
    """Test that enhancement suggestions are provided"""
    result = ctrl.validate_and_visualize_post("Hello world")
    
    assert result['success'] is True
    assert 'enhancements' in result['data']
    assert len(result['data']['enhancements']) > 0

def test_complete_pipeline_safe_post():
    """Test complete pipeline with safe post"""
    result = ctrl.process_complete_pipeline("Hello @user check #python")
    
    assert result['success'] is True
    assert 'preprocessing' in result['data']
    assert 'moderation' in result['data']
    assert 'transformation' in result['data']
    assert 'visualization' in result['data']

def test_complete_pipeline_offensive_post():
    """Test complete pipeline with offensive post"""
    result = ctrl.process_complete_pipeline("You are stupid")
    
    assert result['success'] is True
    assert result['data']['moderation']['category'] == 'violation'
    assert '***' in result['data']['transformation']['transformed_text']
    assert result['data']['visualization']['valid'] is True

def test_pipeline_empty_text():
    """Test that empty text returns error"""
    result = ctrl.process_complete_pipeline("")
    
    assert result['success'] is False
    assert result['error'] is not None

def test_pipeline_data_flow():
    """Test that data flows correctly through pipeline stages"""
    text = "Hello @user this sucks #tag"
    result = ctrl.process_complete_pipeline(text)
    
    assert result['success'] is True
    
    preprocessing = result['data']['preprocessing']
    assert len(preprocessing['mentions']) > 0
    assert len(preprocessing['hashtags']) > 0
    
    moderation = result['data']['moderation']
    assert moderation['category'] in ['safe', 'needs_review', 'violation']
    
    transformation = result['data']['transformation']
    assert transformation['original_text'] == text
    assert transformation['transformed_text'] is not None
    
    visualization = result['data']['visualization']
    assert visualization['valid'] is True
    assert visualization['html_preview'] is not None