import os

from src.model.post_validator import generate_html_from_model, validate_post


def _render(text):
    is_valid, model = validate_post(text)
    assert is_valid is True, model
    return generate_html_from_model(model, text)


def test_html_in_text_is_escaped():
    html = _render("hello <script>alert(1)</script> there")
    assert "<script>" not in html
    assert "&lt;script&gt;" in html


def test_html_in_enhancement_is_escaped():
    html = _render("*<img src=x>*")
    assert "<img" not in html
    assert "<strong>&lt;img src" in html


def test_link_attribute_cannot_be_broken():
    html = _render('https://example.com/a"onmouseover=alert(1)')
    assert 'href="https://example.com/a&quot;onmouseover' in html
    assert '"onmouseover' not in html


def test_generation_does_not_print(capsys):
    _render("Hello @user #tag")
    assert capsys.readouterr().out == ""


def test_grammar_loads_from_any_working_directory(tmp_path, monkeypatch):
    monkeypatch.chdir(tmp_path)
    is_valid, _ = validate_post("Hello *world*")
    assert is_valid is True
    assert os.getcwd() == str(tmp_path)
