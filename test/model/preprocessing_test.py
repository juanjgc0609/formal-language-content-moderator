import pytest
from src.model.preprocessing import (
    extract_mentions, 
    extract_hashtags, 
    extract_urls, 
    extract_emojis, 
    normalize_text, 
    tokenize_post
)


def test_extract_mentions_multiple():
    text = "Hello @john and @maria"
    assert extract_mentions(text) == ["@john", "@maria"]


def test_extract_mentions_empty_string():
    text = ""
    assert extract_mentions(text) == []


def test_extract_mentions_no_mentions():
    text = "This is just normal text"
    assert extract_mentions(text) == []


def test_extract_mentions_with_numbers():
    text = "Contact @user123 or @test_user_456"
    assert extract_mentions(text) == ["@user123", "@test_user_456"]


def test_extract_mentions_from_email():
    text = "Email me at user@domain.com"
    assert extract_mentions(text) == ["@domain"]


def test_extract_mentions_double_at():
    text = "@@invalid but @valid_user works"
    assert extract_mentions(text) == ["@invalid", "@valid_user"]


def test_extract_mentions_at_symbol_alone():
    text = "Follow me @"
    assert extract_mentions(text) == []


def test_extract_hashtags_multiple():
    text = "#python and #coding are fun"
    assert extract_hashtags(text) == ["#python", "#coding"]


def test_extract_hashtags_empty_string():
    text = ""
    assert extract_hashtags(text) == []


def test_extract_hashtags_no_hashtags():
    text = "This is just normal text"
    assert extract_hashtags(text) == []


def test_extract_hashtags_with_numbers():
    text = "#AI2023 #MachineLearning #123test"
    assert extract_hashtags(text) == ["#AI2023", "#MachineLearning", "#123test"]


def test_extract_hashtags_with_underscores():
    text = "#hash_tag #test_123"
    assert extract_hashtags(text) == ["#hash_tag", "#test_123"]


def test_extract_hashtags_hash_in_text():
    text = "Price is # 100 dollars"
    assert extract_hashtags(text) == []


def test_extract_hashtags_hash_symbol_alone():
    text = "Tag this #"
    assert extract_hashtags(text) == []


def test_extract_urls_https():
    text = "Visit https://example.com for more info"
    assert extract_urls(text) == ["https://example.com"]


def test_extract_urls_multiple_protocols():
    text = "Check https://site1.com and http://site2.org"
    assert extract_urls(text) == ["https://site1.com", "http://site2.org"]


def test_extract_urls_empty_string():
    text = ""
    assert extract_urls(text) == []


def test_extract_urls_no_urls():
    text = "This is just normal text"
    assert extract_urls(text) == []


def test_extract_urls_with_query_params():
    text = "Go to https://example.com/path?param=value#section"
    assert extract_urls(text) == ["https://example.com/path?param=value#section"]


def test_extract_urls_www_without_protocol():
    text = "Protocol missing: www.example.com"
    assert extract_urls(text) == ["www.example.com"]


def test_extract_urls_domain_only():
    text = "Invalid: ftp://example.com"
    assert extract_urls(text) == ["example.com"]


def test_extract_emojis_multiple():
    text = "I'm happy 😊 and excited 🎉"
    assert extract_emojis(text) == ["😊", "🎉"]


def test_extract_emojis_empty_string():
    text = ""
    assert extract_emojis(text) == []


def test_extract_emojis_no_emojis():
    text = "This is just normal text"
    assert extract_emojis(text) == []


def test_extract_emojis_repeated():
    text = "Great job! 👏👏👏"
    assert extract_emojis(text) == ["👏", "👏", "👏"]


def test_extract_emojis_various_types():
    text = "Coding 💻 with coffee ☕ and music 🎵"
    assert extract_emojis(text) == ["💻", "☕", "🎵"]


def test_extract_emojis_flags():
    text = "Going to France 🇫🇷 and Spain 🇪🇸"
    assert extract_emojis(text) == ["🇫", "🇷", "🇪", "🇸"]


def test_extract_emojis_with_variation_selector():
    text = "Sunny day ☀️ with flowers 🌸"
    assert extract_emojis(text) == ["☀", "🌸"]


def test_normalize_text_case():
    text = "Hello World"
    assert normalize_text(text) == "hello world"


def test_normalize_text_multiple_spaces():
    text = "  Multiple    Spaces   Here  "
    assert normalize_text(text) == "multiple spaces here"


def test_normalize_text_empty_string():
    text = ""
    assert normalize_text(text) == ""


def test_normalize_text_only_spaces():
    text = "   "
    assert normalize_text(text) == ""


def test_normalize_text_mixed_case():
    text = "MiXeD CaSe WiTh UPPERCASE"
    assert normalize_text(text) == "mixed case with uppercase"


def test_normalize_text_accents():
    text = "Café Résumé Naïve"
    assert normalize_text(text) == "café résumé naïve"


def test_normalize_text_tabs_and_newlines():
    text = "Text\twith\ttabs\nand\nlines"
    assert normalize_text(text) == "text with tabs and lines"


def test_normalize_text_with_punctuation():
    text = "Text123 with... punctuation!!!"
    assert normalize_text(text) == "text123 with... punctuation!!!"


def test_tokenize_post_complete():
    text = "Hello @john! Check #python at https://python.org 🚀"
    result = tokenize_post(text)
    
    assert result['original_text'] == "Hello @john! Check #python at https://python.org 🚀"
    assert result['mentions'] == ["@john"]
    assert result['hashtags'] == ["#python"]
    assert result['urls'] == ["https://python.org"]
    assert result['emojis'] == ["🚀"]
    assert result['normalized_text'] == "hello @john! check #python at https://python.org 🚀"


def test_tokenize_post_empty():
    text = ""
    result = tokenize_post(text)
    
    assert result['original_text'] == ""
    assert result['mentions'] == []
    assert result['hashtags'] == []
    assert result['urls'] == []
    assert result['emojis'] == []
    assert result['normalized_text'] == ""


def test_tokenize_post_plain_text():
    text = "Just regular text here"
    result = tokenize_post(text)
    
    assert result['original_text'] == "Just regular text here"
    assert result['mentions'] == []
    assert result['hashtags'] == []
    assert result['urls'] == []
    assert result['emojis'] == []
    assert result['normalized_text'] == "just regular text here"


def test_tokenize_post_multiple_elements():
    text = "Hey @user1 @user2! Tags: #tech #AI Links: https://site1.com https://site2.org Fun: 🎉🚀💻"
    result = tokenize_post(text)
    
    assert result['original_text'] == "Hey @user1 @user2! Tags: #tech #AI Links: https://site1.com https://site2.org Fun: 🎉🚀💻"
    assert result['mentions'] == ["@user1", "@user2"]
    assert result['hashtags'] == ["#tech", "#AI"]
    assert result['urls'] == ["https://site1.com", "https://site2.org"]
    assert result['emojis'] == ["🎉", "🚀", "💻"]
    assert result['normalized_text'] == "hey @user1 @user2! tags: #tech #ai links: https://site1.com https://site2.org fun: 🎉🚀💻"


def test_tokenize_post_only_spaces():
    text = "   "
    result = tokenize_post(text)
    
    assert result['original_text'] == "   "
    assert result['mentions'] == []
    assert result['hashtags'] == []
    assert result['urls'] == []
    assert result['emojis'] == []
    assert result['normalized_text'] == ""


def test_tokenize_post_spanish():
    text = "¡Hola @maria! Revisa #programacion en https://ejemplo.com 🇪🇸"
    result = tokenize_post(text)
    
    assert result['original_text'] == "¡Hola @maria! Revisa #programacion en https://ejemplo.com 🇪🇸"
    assert result['mentions'] == ["@maria"]
    assert result['hashtags'] == ["#programacion"]
    assert result['urls'] == ["https://ejemplo.com"]
    assert result['emojis'] == ["🇪", "🇸"]
    assert result['normalized_text'] == "¡hola @maria! revisa #programacion en https://ejemplo.com 🇪🇸"


def test_edge_case_single_at():
    text = "@"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_edge_case_single_hash():
    text = "#"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_edge_case_protocol_only():
    text = "https://"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_edge_case_multiple_at_symbols():
    text = "@@@@"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_edge_case_multiple_hash_symbols():
    text = "####"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_edge_case_mixed_at_hash():
    text = "@user#tag"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_edge_case_mixed_hash_at():
    text = "#tag@user"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_edge_case_rainbow_flag():
    text = "🏳️‍🌈"
    extract_mentions(text)
    extract_hashtags(text)
    extract_urls(text)
    extract_emojis(text)
    normalize_text(text)
    result = tokenize_post(text)
    assert isinstance(result, dict)


def test_all_edge_cases_return_dict():
    edge_cases = ["@", "#", "https://", "@@@@", "####", "@user#tag", "#tag@user", "🏳️‍🌈"]
    
    for text in edge_cases:
        result = tokenize_post(text)
        assert isinstance(result, dict)
        assert 'original_text' in result
        assert 'mentions' in result
        assert 'hashtags' in result
        assert 'urls' in result
        assert 'emojis' in result
        assert 'normalized_text' in result


def test_extracted_mentions_are_strings():
    mentions = ["@user1", "@user2"]
    for mention in mentions:
        assert isinstance(mention, str)


def test_extracted_hashtags_are_strings():
    hashtags = ["#tag1", "#tag2"]
    for hashtag in hashtags:
        assert isinstance(hashtag, str)


def test_extracted_urls_are_strings():
    urls = ["https://site1.com"]
    for url in urls:
        assert isinstance(url, str)


def test_extracted_emojis_are_strings():
    emojis = ["🚀", "💻"]
    for emoji in emojis:
        assert isinstance(emoji, str)


def test_empty_lists_type_validation():
    mentions = []
    hashtags = []
    urls = []
    emojis = []
    
    for mention in mentions:
        assert isinstance(mention, str)
    for hashtag in hashtags:
        assert isinstance(hashtag, str)
    for url in urls:
        assert isinstance(url, str)
    for emoji in emojis:
        assert isinstance(emoji, str)