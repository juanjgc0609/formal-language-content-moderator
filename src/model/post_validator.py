from textx import metamodel_from_file
import re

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

def load_metamodel(grammar_path='src/model/post_grammar.tx'):
    try:
        return metamodel_from_file(grammar_path)
    except Exception as e:
        raise Exception(f'Failed to load grammar: {str(e)}')

def validate_post(text, grammar_path='src/model/post_grammar.tx'):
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

def generate_html_from_model(model, original_text=None, display_text=None):
    """
    Generate HTML from parsed model
    
    Args:
        model: Parsed model from grammar
        original_text: Original text that was parsed
        display_text: Optional text to display instead (with profanity replaced)
    """
    print("[v0] Starting HTML generation")
    print(f"[v0] Original text: {original_text}")
    print(f"[v0] Display text: {display_text}")
    print(f"[v0] Model parts count: {len(model.parts)}")
    
    html_parts = []
    
    word_replacements = {}
    if original_text and display_text and original_text != display_text:
        original_words = original_text.split()
        display_words = display_text.split()
        if len(original_words) == len(display_words):
            for orig, disp in zip(original_words, display_words):
                if orig != disp:
                    word_replacements[orig.lower()] = disp
    
    print(f"[v0] Word replacements: {word_replacements}")
    
    for i, part in enumerate(model.parts):
        part_type = part.__class__.__name__
        print(f"[v0] Part {i}: {part_type}")

        if part_type == 'Mention':
            username = part.username if hasattr(part, 'username') else 'user'
            html = f'<a href="#" class="mention">@{username}</a>'
            print(f"[v0]   Generated mention HTML: {html}")
            html_parts.append(html)
        elif part_type == 'Hashtag':
            tag = part.tag if hasattr(part, 'tag') else 'tag'
            html = f'<a href="#" class="hashtag">#{tag}</a>'
            print(f"[v0]   Generated hashtag HTML: {html}")
            html_parts.append(html)
        elif part_type == 'Link':
            url = part.url if hasattr(part, 'url') else str(part)
            html = f'<a href="{url}" target="_blank" class="link">{url}</a>'
            print(f"[v0]   Generated link HTML: {html}")
            html_parts.append(html)
        elif part_type == 'Emoji':
            html_parts.append(f'<span class="emoji">{part}</span>')
        elif part_type == 'TextEmoticon':
            emoticon = part.emoticon if hasattr(part, 'emoticon') else ':)'
            emoji = EMOTICON_MAP.get(emoticon, emoticon)
            html_parts.append(f'<span class="emoji">{emoji}</span>')
        elif part_type == 'Text':
            text_content = part.text if hasattr(part, 'text') else str(part)
            print(f"[v0]   Text content before replacement: '{text_content}'")
            
            if word_replacements:
                leading_space = len(text_content) - len(text_content.lstrip())
                trailing_space = len(text_content) - len(text_content.rstrip())
                
                words = text_content.split()
                replaced_words = []
                for word in words:
                    word_lower = word.lower()
                    if word_lower in word_replacements:
                        replaced_words.append(word_replacements[word_lower])
                    else:
                        replaced_words.append(word)
                
                text_content = ' '.join(replaced_words)
                
                if leading_space > 0:
                    text_content = ' ' * leading_space + text_content
                if trailing_space > 0:
                    text_content = text_content + ' ' * trailing_space
            
            print(f"[v0]   Text content after replacement: '{text_content}'")
            converted = convert_emoticons_to_emoji(text_content)
            html_parts.append(f'<span>{converted}</span>')
        elif part_type == 'Italic':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<em>{text}</em>')
        elif part_type == 'Bold':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<strong>{text}</strong>')
        elif part_type == 'Underlined':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<u>{text}</u>')
        elif part_type == 'UpsideDown':
            text = part.text if hasattr(part, 'text') else ''
            upside = convert_upside_down(text)
            html_parts.append(f'<span class="upside-down">{upside}</span>')
        elif part_type == 'Strikethrough':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<s>{text}</s>')
        elif part_type == 'Code':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<code>{text}</code>')
        elif part_type == 'Highlight':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<mark>{text}</mark>')
        elif part_type == 'Quote':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<q>{text}</q>')
        elif part_type == 'Uppercase':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<span class="uppercase">{text.upper()}</span>')
        elif part_type == 'Formula':
            formula = part.formula if hasattr(part, 'formula') else ''
            rendered = parse_latex_simple(formula)
            html_parts.append(f'<span class="math">{rendered}</span>')
        elif part_type == 'Shadow':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<span class="shadow">{text}</span>')
        elif part_type == 'Subscript':
            text = part.text if hasattr(part, 'text') else ''
            html_parts.append(f'<sub>{text}</sub>')
    
    html_result = ' '.join(html_parts)
    print(f"[v0] Final HTML: {html_result}")
    
    return html_result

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