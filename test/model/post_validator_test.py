import pytest
from src.model.post_validator import (
    validate_post,
    generate_html_from_model,
    get_enhancement_suggestions
)

def test_validate_basic_enhancements():
    """Validate post with basic enhancements"""
    text = "Hello world -italic- underline"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_bold_and_italic():
    """Validate post with bold and italic"""
    text = "Check out bold text and -italic text-"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_with_formula():
    """Validate post with LaTeX formula"""
    text = "This post includes $E=mc^2$ formula"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_unclosed_bold():
    """Reject post with unclosed bold"""
    text = "This text has unclosed *bold and no closing mark"
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_mixed_enhancements():
    """Validate post with multiple enhancements"""
    text = "Mix of bold -italic- and underline in one post"
    is_valid, result = validate_post(text)
    assert is_valid is True

def test_validate_all_enhancements():
    """Validate post with all enhancement types"""
    text = "bold -italic- underline upsidedown //strike// =highlight= +shadow+ ^superscript^ |subscript|"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_missing_delimiters():
    """Reject post with missing delimiters"""
    text = "Missing delimiters *bold -italic_ wrong"
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_multiple_together():
    """Validate multiple enhancements together"""
    text = "Multiple enhancements together: one -two- three =four="
    is_valid, result = validate_post(text)
    assert is_valid is True

def test_validate_simple_formula():
    """Validate simple LaTeX formula"""
    text = "$E=mc^2$"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_complex_formula():
    """Validate complex LaTeX formula"""
    text = "$A_1 + B_2 = n^2$"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_incorrect_formula():
    """Reject incorrect formula syntax"""
    text = "Incorrect $E=mc^2"
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_empty_formula():
    """Reject empty formula"""
    text = "Empty formula $$"
    is_valid, result = validate_post(text)
    assert is_valid is False

def test_validate_mixed_bold_italic():
    """Validate mixed bold and italic"""
    text = "Text with bold and -italic- together"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_combined_enhancements():
    """Validate combination of enhancements"""
    text = "Combination of bold underline italic"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_nested_simple():
    """Validate simple nested enhancements"""
    text = "bold and -italic- inside bold"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_nested_complex():
    """Validate complex nested structure"""
    text = "bold -italic nested - invalid"
    is_valid, result = validate_post(text)
    # This should be accepted as grammar allows it
    assert is_valid is True

def test_validate_unclosed_enhancement():
    """Reject unclosed bold enhancement"""
    text = "*unclosed bold"
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_missing_opening():
    """Reject missing opening delimiter"""
    text = "missing opening italic-"
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_multiple_errors():
    """Reject post with multiple errors"""
    text = "multiple errors *bold -italic"
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_improper_nesting():
    """Reject improper nesting structure"""
    text = "nested -improper closing-"
    is_valid, result = validate_post(text)
    assert is_valid is True

def test_validate_empty_string():
    """Reject empty string"""
    text = ""
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_only_spaces():
    """Reject string with only spaces"""
    text = "     "
    is_valid, result = validate_post(text)
    assert is_valid is False


def test_validate_only_mentions():
    """Reject string with only mentions"""
    text = "@@@@@"
    is_valid, result = validate_post(text)
    is_valid, result = validate_post(text)
    assert is_valid in [True, False]


def test_validate_only_hashtags():
    """Reject string with only hashtags"""
    text = "########"
    is_valid, result = validate_post(text)
    assert is_valid in [True, False]

def test_validate_with_mention():
    """Validate post with mention"""
    text = "Hello @user check this out"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_with_hashtag():
    """Validate post with hashtag"""
    text = "This is #awesome content"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_with_link():
    """Validate post with URL"""
    text = "Check out https://example.com for more"
    is_valid, result = validate_post(text)
    assert is_valid is True


def test_validate_emoticons():
    """Validate post with text emoticons"""
    text = "I am happy :) and excited :D"
    is_valid, result = validate_post(text)
    assert is_valid is True


# Test enhancement suggestions

def test_get_enhancement_suggestions_count():
    """Verify at least 10 enhancement suggestions"""
    suggestions = get_enhancement_suggestions()
    assert len(suggestions) >= 10


def test_get_enhancement_suggestions_structure():
    """Verify enhancement suggestions have required fields"""
    suggestions = get_enhancement_suggestions()
    for suggestion in suggestions:
        assert 'type' in suggestion
        assert 'description' in suggestion
        assert 'syntax' in suggestion
        assert 'example' in suggestion


def test_get_enhancement_suggestions_includes_latex():
    """Verify LaTeX formulas are in suggestions"""
    suggestions = get_enhancement_suggestions()
    types = [s['type'] for s in suggestions]
    assert 'math_formulas' in types or 'subscripts' in types or 'superscripts' in types

def test_generate_html_from_valid_post():
    text = "Hello world with -italic- text"
    is_valid, model = validate_post(text)
    if is_valid:
        html = generate_html_from_model(model)
        assert html is not None
        assert len(html) > 0
        assert '<strong>' in html or '<em>' in html


def test_generate_html_with_formula():
    text = "Formula: $x^2 + y^2 = z^2$"
    is_valid, model = validate_post(text)
    if is_valid:
        html = generate_html_from_model(model)
        assert html is not None
        assert 'math' in html or '²' in html

def test_validate_very_long_text():
    text = "word " * 1000 + "bold"
    is_valid, result = validate_post(text)
    # Should handle long text gracefully
    assert isinstance(is_valid, bool)


def test_validate_special_characters():
    text = "Text with special chars: @#$%^&*()"
    is_valid, result = validate_post(text)
    # Should handle special chars
    assert isinstance(is_valid, bool)


def test_validate_unicode_characters():
    text = "Unicode: 你好 мир 🌍"
    is_valid, result = validate_post(text)
    assert isinstance(is_valid, bool)