# Preprocessing Module Diagrams

## 1. Module Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                    Preprocessing Module                             │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                 Controller Layer                            │    │
│  │                 (controller.py)                             │    │
│  │                                                             │    │
│  │  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐    │    │
│  │  │process_     │  │process_      │  │get_post_         │    │    │
│  │  │single_post()│  │multiple_     │  │summary()         │    │    │
│  │  └─────────────┘  │posts()       │  └──────────────────┘    │    │
│  │                   └──────────────┘                          │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                │                                    │
│                                ▼                                    │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                    Model Layer                              │    │
│  │                (preprocessing.py)                           │    │
│  │                                                             │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │    │
│  │  │extract_      │  │extract_      │  │extract_urls()    │   │    │
│  │  │mentions()    │  │hashtags()    │  │                  │   │    │
│  │  └──────────────┘  └──────────────┘  └──────────────────┘   │    │
│  │           │                │                 │              │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │    │
│  │  │extract_      │  │normalize_    │  │prepare_words()   │   │    │
│  │  │emojis()      │  │text()        │  │                  │   │    │
│  │  └──────────────┘  └──────────────┘  └──────────────────┘   │    │
│  │           │                │                 │              │    │
│  │  ┌──────────────────────────────────────────────────────┐   │    │
│  │  │            tokenize_post()                           │   │    │
│  │  └──────────────────────────────────────────────────────┘   │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                │                                    │
│                                ▼                                    │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                   Helper Layer                              │    │
│  │                   (helpers.py)                              │    │
│  │                                                             │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │    │
│  │  │validate_text_│  │validate_post_│  │calculate_stats() │   │    │
│  │  │input()       │  │content()     │  │                  │   │    │
│  │  └──────────────┘  └──────────────┘  └──────────────────┘   │    │
│  │           │                │                 │              │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │    │
│  │  │calculate_    │  │get_post_     │  │get_timestamp()   │   │    │
│  │  │batch_stats() │  │summary()     │  │                  │   │    │
│  │  └──────────────┘  └──────────────┘  └──────────────────┘   │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 2. UML Structure Diagram

```
┌─────────────────────────────┐
                    │       controller            │
                    │                             │
                    │  + process_single_post()    │
                    │  + process_multiple_posts() │
                    │  + get_post_summary()       │
                    └─────────────┬───────────────┘
                                  │ uses
                                  ▼
                    ┌─────────────────────────────┐
                    │      preprocessing          │
                    │                             │
                    │  + extract_mentions()       │
                    │  + extract_hashtags()       │
                    │  + extract_urls()           │
                    │  + extract_emojis()         │
                    │  + normalize_text()         │
                    │  + prepare_words()          │
                    │  + tokenize_post()          │
                    └─────────────┬───────────────┘
                                  │ uses
                                  ▼
                    ┌─────────────────────────────┐
                    │      Regex Patterns         │
                    │                             │
                    │  + MENTION_PATTERN          │
                    │  + HASHTAG_PATTERN          │
                    │  + URL_PATTERN              │
                    │  + EMOJI_PATTERN            │
                    │  + WHITESPACE_PATTERN       │
                    │  + PUNCTUATION_PATTERN      │
                    └─────────────┬───────────────┘
                                  │ uses
                                  ▼
                    ┌─────────────────────────────┐
                    │         helpers             │
                    │                             │
                    │  + validate_text_input()    │
                    │  + validate_post_content()  │
                    │  + calculate_stats()        │
                    │  + calculate_batch_stats()  │
                    │  + get_post_summary()       │
                    │  + get_timestamp()          │
                    └─────────────────────────────┘
```

---

## 3. Data Flow Diagram

### Single Post Processing Flow

```
┌─────────────┐
│ Raw Post    │ "Hello @user! Check #awesome post 😊 https://example.com"
│ Input Text  │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│Validation   │ ✓ Is string?
│Check        │ ✓ Not empty?
├─────────────┤ ✓ Length < 5000?
│• Empty?     │ ✓ Not only spaces?
│• Type OK?   │
│• Length OK? │
└──────┬──────┘
       │ VALID
       ▼
┌────────────────────────────────────────────────────────┐
│            Parallel Regex Extraction                   │
├─────────────┬─────────────┬─────────────┬──────────────┤
│extract_     │extract_     │extract_     │extract_      │
│mentions()   │hashtags()   │urls()       │emojis()      │
│             │             │             │              │
│@[a-zA-Z0-9_]│#\w+         │(https?://   │Unicode       │
│+            │             │\S+)         │Ranges        │
└─────┬───────┴─────┬───────┴─────┬───────┴──────┬───────┘
      │             │             │              │
      ▼             ▼             ▼              ▼
┌─────────────┬─────────────┬─────────────┬──────────────┐
│["@user"]    │["#awesome"] │["https://   │["😊"]        │
│             │             │example.com"]│              │
└─────┬───────┴─────┬───────┴─────┬───────┴──────┬───────┘
      │             │             │              │
      └─────────────┼─────────────┼──────────────┘
                    │             │
                    ▼             ▼
               ┌─────────────────────────┐
               │   normalize_text()      │
               │                         │
               │• "HELLO" → "hello"      │
               │• "   " → " "            │
               │• Remove extra spaces    │
               └────────────┬────────────┘
                            │
                            ▼
               ┌─────────────────────────┐
               │   tokenize_post()       │
               │   Combine Results       │
               │                         │
               │{                        │
               │  'original_text': str   │
               │  'mentions': List       │
               │  'hashtags': List       │
               │  'urls': List           │
               │  'emojis': List         │
               │  'normalized_text': str │
               │}                        │
               └────────────┬────────────┘
                            │
                            ▼
               ┌─────────────────────────┐
               │process_single_post()    │
               │Controller Enhancement   │
               │                         │
               │• Add timestamp          │
               │• Calculate stats        │
               │• Format response        │
               │• Error handling         │
               └────────────┬────────────┘
                            │
                            ▼
               ┌─────────────────────────┐
               │    Final Output         │
               │                         │
               │{                        │
               │  'success': True        │
               │  'error': None          │
               │  'data': {              │
               │    ...tokenized_data... │
               │    'processed_at': str  │
               │    'stats': {           │
               │      'mention_count': 1 │
               │      'hashtag_count': 1 │
               │      'url_count': 1     │
               │      'emoji_count': 1   │
               │    }                    │
               │  }                      │
               │}                        │
               └─────────────────────────┘
```

---

## 4. Functional Flow Sequence

```
User Input → Controller → Model → Regex Patterns → Results

Step 1: User calls process_single_post("Hello @user! #awesome 😊 https://example.com")
            │
            ▼
Step 2: Controller validates input
        ├─ helpers.validate_text_input()
        ├─ Check: not empty ✓
        ├─ Check: is string ✓  
        └─ Return: (True, None)
            │
            ▼
Step 3: Controller calls Model
        └─ preprocessing.tokenize_post(text)
            │
            ▼
Step 4: Model executes regex extractions in parallel
        ├─ MENTION_PATTERN.findall() → ["@user"]
        ├─ HASHTAG_PATTERN.findall() → ["#awesome"]  
        ├─ URL_PATTERN.findall() → ["https://example.com"]
        └─ EMOJI_PATTERN.findall() → ["😊"]
            │
            ▼
Step 5: Model normalizes text
        └─ normalize_text() → "hello @user! #awesome 😊 https://example.com"
            │
            ▼
Step 6: Model combines all results
        └─ Return complete dictionary
            │
            ▼
Step 7: Controller enhances results
        ├─ helpers.calculate_stats() → counts and metrics
        ├─ helpers.get_timestamp() → "2025-10-05T10:30:00"
        └─ Format final response
            │
            ▼
Step 8: Return to User
        └─ {success: true, error: null, data: {...}}
```
