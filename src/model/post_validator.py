import html
import os
import re

from textx import metamodel_from_file

DEFAULT_GRAMMAR_PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'post_grammar.tx')

EMOTICON_MAP = {
    ':)': '😊', ':-)': '😊', ':(': '😢', ':-(': '😢',
    ':D': '😃', ':-D': '😃', ':P': '😛', ':-P': '😛',
    ';)': '😉', ';-)': '😉', ':o': '😮', ':-o': '😮'
}

UPSIDE_DOWN_CHARS = {
    'a': 'ɐ', 'b': 'q', 'c': 'ɔ', 'd': 'p', 'e': 'ǝ', 'f': 'ɟ',
    'g': 'ƃ', 'h': 'ɥ', 'i': 'ᴉ', 'j': 'ɾ', 'k': 'ʞ', 'l': 'l',
    'm': 'ɯ', 'n': 'u', 'o': 'o', 'p': 'd', 'q': 'b', 'r': 'ɹ',
    's': 's', 't': 'ʇ', 'u': 'n', 'v': 'ʌ', 'w': 'ʍ', 'x': 'x',
    'y': 'ʎ', 'z': 'z', ' ': ' '
}

def load_metamodel(grammar_path=DEFAULT_GRAMMAR_PATH):
    try:
        return metamodel_from_file(grammar_path)
    except Exception as e:
        raise Exception(f'Failed to load grammar: {str(e)}')

def validate_post(text, grammar_path=DEFAULT_GRAMMAR_PATH):
    if not text or not text.strip():
        return False, 'Empty or invalid text'
    try:
        mm = load_metamodel(grammar_path)
        model = mm.model_from_str(text)
        return True, model
    except Exception as e:
        return False, str(e)

def convert_emoticons_to_emoji(text):
    result = text
    for emoticon, emoji in EMOTICON_MAP.items():
        result = result.replace(emoticon, emoji)
    return result

def convert_upside_down(text):
    result = []
    for char in text.lower():
        result.append(UPSIDE_DOWN_CHARS.get(char, char))
    return ''.join(reversed(result))

def parse_latex_simple(latex):
    result = latex
    subscript_map = {'0': '₀', '1': '₁', '2': '₂', '3': '₃', '4': '₄',
                     '5': '₅', '6': '₆', '7': '₇', '8': '₈', '9': '₉'}
    result = re.sub(r'([A-Za-z])_(\d)',
                    lambda m: m.group(1) + subscript_map.get(m.group(2), m.group(2)),
                    result)
    superscript_map = {'0': '⁰', '1': '¹', '2': '²', '3': '³', '4': '⁴',
                       '5': '⁵', '6': '⁶', '7': '⁷', '8': '⁸', '9': '⁹'}
    result = re.sub(r'([A-Za-z0-9])\^(\d)',
                    lambda m: m.group(1) + superscript_map.get(m.group(2), m.group(2)),
                    result)
    result = result.replace('\\times', '×').replace('\\div', '÷')
    result = result.replace('\\pm', '±').replace('\\neq', '≠')
    return result

def _replace_censored_words(text_content, word_replacements):
    if not word_replacements:
        return text_content
    leading = text_content[:len(text_content) - len(text_content.lstrip())]
    trailing = text_content[len(text_content.rstrip()):]
    words = [word_replacements.get(word.lower(), word) for word in text_content.split()]
    return leading + ' '.join(words) + trailing


def _attr(part, name, default=''):
    return getattr(part, name, default)


def generate_html_from_model(model, original_text=None, display_text=None):
    """
    Generate HTML from a parsed post model.

    Every piece of user text is HTML-escaped, so the preview cannot inject markup or scripts.

    Args:
        model: Parsed model from grammar
        original_text: Original text that was parsed
        display_text: Optional text to display instead (with profanity replaced)
    """
    word_replacements = {}
    if original_text and display_text and original_text != display_text:
        original_words = original_text.split()
        display_words = display_text.split()
        if len(original_words) == len(display_words):
            for orig, disp in zip(original_words, display_words):
                if orig != disp:
                    word_replacements[orig.lower()] = disp

    esc = html.escape
    simple_tags = {
        'Italic': ('<em>', '</em>'),
        'Bold': ('<strong>', '</strong>'),
        'Underlined': ('<u>', '</u>'),
        'Strikethrough': ('<s>', '</s>'),
        'Code': ('<code>', '</code>'),
        'Highlight': ('<mark>', '</mark>'),
        'Quote': ('<q>', '</q>'),
        'Shadow': ('<span class="shadow">', '</span>'),
        'Subscript': ('<sub>', '</sub>'),
    }

    html_parts = []
    for part in model.parts:
        part_type = part.__class__.__name__

        if part_type == 'Mention':
            html_parts.append(f'<a href="#" class="mention">@{esc(_attr(part, "username", "user"))}</a>')
        elif part_type == 'Hashtag':
            html_parts.append(f'<a href="#" class="hashtag">#{esc(_attr(part, "tag", "tag"))}</a>')
        elif part_type == 'Link':
            url = _attr(part, 'url', str(part))
            href = url if re.match(r'^https?://', url) else f'https://{url}'
            html_parts.append(
                f'<a href="{esc(href, quote=True)}" target="_blank" rel="noopener noreferrer" class="link">{esc(url)}</a>'
            )
        elif part_type == 'Emoji':
            html_parts.append(f'<span class="emoji">{esc(str(part))}</span>')
        elif part_type == 'TextEmoticon':
            emoticon = _attr(part, 'emoticon', ':)')
            html_parts.append(f'<span class="emoji">{esc(EMOTICON_MAP.get(emoticon, emoticon))}</span>')
        elif part_type == 'Text':
            text_content = _replace_censored_words(_attr(part, 'text', str(part)), word_replacements)
            html_parts.append(f'<span>{esc(convert_emoticons_to_emoji(text_content))}</span>')
        elif part_type in simple_tags:
            opening, closing = simple_tags[part_type]
            html_parts.append(f'{opening}{esc(_attr(part, "text"))}{closing}')
        elif part_type == 'UpsideDown':
            html_parts.append(f'<span class="upside-down">{esc(convert_upside_down(_attr(part, "text")))}</span>')
        elif part_type == 'Uppercase':
            html_parts.append(f'<span class="uppercase">{esc(_attr(part, "text").upper())}</span>')
        elif part_type == 'Formula':
            html_parts.append(f'<span class="math">{esc(parse_latex_simple(_attr(part, "formula")))}</span>')

    return ' '.join(html_parts)


def generate_full_html(html_content):
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Post Preview</title>
    <style>
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            max-width: 800px;
            margin: 40px auto;
            padding: 20px;
            background: #f5f8fa;
        }}
        .post-preview {{
            background: white;
            padding: 30px;
            border-radius: 12px;
            box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            line-height: 1.8;
            font-size: 16px;
        }}
        .mention, .hashtag {{ color: #1da1f2; text-decoration: none; font-weight: 600; }}
        .mention:hover, .hashtag:hover {{ text-decoration: underline; }}
        .link {{ 
            color: #1da1f2; 
            text-decoration: underline; 
            font-weight: 500;
        }}
        .link:hover {{ 
            text-decoration: underline; 
            opacity: 0.8; 
        }}
        .emoji {{ font-size: 1.2em; }}
        .math {{ font-family: 'Cambria Math', serif; font-style: italic; }}
        .upside-down {{ display: inline-block; }}
        code {{ background: #f0f0f0; padding: 2px 6px; border-radius: 3px; font-family: monospace; }}
        mark {{ background: #ffeb3b; padding: 2px 4px; }}
        .uppercase {{ text-transform: uppercase; font-weight: bold; }}
        .shadow {{ text-shadow: 2px 2px 4px rgba(0,0,0,0.3); }}
    </style>
</head>
<body>
    <div class="post-preview">
        {html_content}
    </div>
</body>
</html>"""

def get_enhancement_suggestions():
    return [
        {'type': 'emoticons', 'description': 'Convert emoticons to emojis', 'syntax': ':) :D :( :P ;)', 'example': ':) → 😊'},
        {'type': 'bold', 'description': 'Make text bold', 'syntax': '*your text*', 'example': '*important* → <strong>important</strong>'},
        {'type': 'italic', 'description': 'Make text italic', 'syntax': '-your text-', 'example': '-emphasis- → <em>emphasis</em>'},
        {'type': 'underline', 'description': 'Underline text', 'syntax': '_your text_', 'example': '_key point_ → underlined'},
        {'type': 'strikethrough', 'description': 'Strike through text', 'syntax': '//your text//', 'example': '//mistake// → <s>mistake</s>'},
        {'type': 'upside_down', 'description': 'Flip text upside down', 'syntax': '~your text~', 'example': '~hello~ → ollǝɥ'},
        {'type': 'code', 'description': 'Format as code', 'syntax': '`your code`', 'example': '`print()` → monospace'},
        {'type': 'highlight', 'description': 'Highlight text', 'syntax': '=your text=', 'example': '=important= → yellow highlight'},
        {'type': 'math_formulas', 'description': 'Add math formulas (LaTeX)', 'syntax': '$your latex$', 'example': '$E = mc^2$ → E = mc²'},
        {'type': 'subscripts', 'description': 'Use subscripts', 'syntax': '$H_2O$', 'example': '$H_2O$ → H₂O'},
        {'type': 'superscripts', 'description': 'Use superscripts', 'syntax': '$x^2$', 'example': '$x^2$ → x²'},
        {'type': 'mentions', 'description': 'Tag users', 'syntax': '@username', 'example': '@john → clickable mention'},
        {'type': 'hashtags', 'description': 'Add topic tags', 'syntax': '#topic', 'example': '#python → clickable hashtag'}
    ]