import re

MENTION_PATTERN = re.compile(r'@[a-zA-Z0-9_]+')
HASHTAG_PATTERN = re.compile(r'#\w+')
URL_PATTERN = re.compile(
    r'\b(?:https?://|www\.)[^\s]+|(?:\b[a-zA-Z0-9.-]+\.[a-zA-Z]{2,})(?:/[^\s]*)?'
)

EMOJI_PATTERN = re.compile(
    r'[\U0001F600-\U0001F64F]|'
    r'[\U0001F300-\U0001F5FF]|'
    r'[\U0001F680-\U0001F6FF]|'
    r'[\U0001F1E0-\U0001F1FF]|'
    r'[\U00002600-\U000027BF]|'
    r'[\U0001F900-\U0001F9FF]|'
    r'[\U0001FA70-\U0001FAFF]'
)
EMOTICON_PATTERN = re.compile(r'[:;=][oO\-]?[D\)\]\(\[pP/\\|]')
WHITESPACE_PATTERN = re.compile(r'\s+')
PUNCTUATION_PATTERN = re.compile(r'[.,!?";:()\[\]{}]+')

def extract_mentions(text):
    return MENTION_PATTERN.findall(text) if text else []

def extract_hashtags(text):
    return HASHTAG_PATTERN.findall(text) if text else []

def extract_urls(text):
    return URL_PATTERN.findall(text) if text else []

def extract_emojis(text):
    if not text:
        return []
    
    urls = extract_urls(text)
    
    text_without_urls = text
    for url in urls:
        text_without_urls = text_without_urls.replace(url, ' ')
    
    unicode_emojis = EMOJI_PATTERN.findall(text)
    
    text_emoticons = EMOTICON_PATTERN.findall(text_without_urls)
    
    return unicode_emojis + text_emoticons

def normalize_text(text):
    if not text:
        return ""
    
    normalized = text.lower()
    normalized = WHITESPACE_PATTERN.sub(' ', normalized).strip()
    
    return normalized

def prepare_words(text):
    if not text:
        return []
    
    words = text.split()
    cleaned = []
    
    for word in words:
        clean = PUNCTUATION_PATTERN.sub('', word)
        if clean:
            cleaned.append(clean)
    
    return cleaned

def tokenize_post(text):
    if not text:
        return {
            'original_text': "",
            'mentions': [],
            'hashtags': [],
            'urls': [],
            'emojis': [],
            'normalized_text': ""
        }
    
    return {
        'original_text': text,
        'mentions': extract_mentions(text),
        'hashtags': extract_hashtags(text),
        'urls': extract_urls(text),
        'emojis': extract_emojis(text),
        'normalized_text': normalize_text(text)
    }