# Content Moderation Module Diagrams

## 1. Module Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│                   Content Moderation Module                         │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                 Controller Layer                            │    │
│  │                  (controller.py)                            │    │
│  │                                                             │    │
│  │  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐    │    │
│  │  │moderate_    │  │moderate_     │  │transform_post()  │    │    │
│  │  │post()       │  │multiple_     │  │                  │    │    │
│  │  └─────────────┘  │posts()       │  └──────────────────┘    │    │
│  │                   └──────────────┘                          │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                │                                    │
│                                ▼                                    │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                    Model Layer                              │    │
│  │              (content_moderator.py)                         │    │
│  │                                                             │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │    │
│  │  │build_hate_   │  │build_        │  │build_spam_       │   │    │
│  │  │speech_dfa()  │  │offensive_    │  │detection_dfa()   │   │    │
│  │  └──────────────┘  │language_dfa()│  └──────────────────┘   │    │
│  │           │        └──────────────┘           │             │    │
│  │  ┌──────────────┐  ┌──────────────────────────────────────┐ │    │
│  │  │check_words_  │  │       classify_post()                │ │    │
│  │  │against_dfa() │  │  • Builds all 3 DFAs                 │ │    │
│  │  └──────────────┘  │  • Checks words against each DFA     │ │    │
│  │                    │  • Checks spam patterns              │ │    │
│  │                    │  • Determines category               │ │    │
│  │                    │  • Returns (category, violations)    │ │    │
│  │                    └──────────────────────────────────────┘ │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                │                                    │
│                                ▼                                    │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                   Helper Layer                              │    │
│  │                   (helpers.py)                              │    │
│  │                                                             │    │
│  │  ┌──────────────┐  ┌──────────────┐                         │    │
│  │  │prepare_text_ │  │check_spam_   │                         │    │
│  │  │for_          │  │patterns()    │                         │    │
│  │  │moderation()  │  │              │                         │    │
│  │  └──────────────┘  └──────────────┘                         │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                │                                    │
│                                ▼                                    │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                   Data Layer                                │    │
│  │                   (words.py)                                │    │
│  │                                                             │    │
│  │  ┌──────────────┐  ┌──────────────┐  ┌──────────────────┐   │    │
│  │  │HATE_SPEECH_  │  │OFFENSIVE_    │  │SPAM_PHRASES      │   │    │
│  │  │WORDS (set)   │  │WORDS (set)   │  │(set)             │   │    │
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
                    │  + moderate_post()          │
                    │  + moderate_multiple_posts()│
                    │  + transform_post()         │
                    └─────────────┬───────────────┘
                                  │ uses
                                  ▼
                    ┌─────────────────────────────┐
                    │    content_moderator        │
                    │                             │
                    │  + build_hate_speech_dfa()  │
                    │  + build_offensive_         │
                    │    language_dfa()           │
                    │  + build_spam_detection_dfa │
                    │  + check_words_against_dfa()│
                    │  + classify_post()          │
                    └─────────────┬───────────────┘
                                  │ uses
                                  ▼
                    ┌─────────────────────────────┐
                    │      pyformlang             │
                    │                             │
                    │  + DeterministicFinite      │
                    │    Automaton                │
                    │  + State                    │
                    │  + Symbol                   │
                    └─────────────┬───────────────┘
                                  │
                    ┌─────────────▼───────────────┐
                    │         helpers             │
                    │                             │
                    │  + prepare_text_for_        │
                    │    moderation()             │
                    │  + check_spam_patterns()    │
                    └─────────────┬───────────────┘
                                  │ uses
                                  ▼
                    ┌─────────────────────────────┐
                    │         words               │
                    │                             │
                    │  + HATE_SPEECH_WORDS        │
                    │  + OFFENSIVE_WORDS          │
                    │  + SPAM_PHRASES             │
                    └─────────────────────────────┘
```

---

## 3. Data Flow Diagram

### Single Post Moderation Flow

```
┌─────────────┐
│Preprocessed │ {'original_text': "You are stupid!",
│Post Data    │  'mentions': [], 'hashtags': [],
│(Tokenized)  │  'urls': [], 'emojis': [],
└──────┬──────┘  'normalized_text': "you are stupid!"}
       │
       ▼
┌─────────────┐
│Text         │ helpers.prepare_text_for_moderation()
│Preparation  │ • Split into words
├─────────────┤ • Clean punctuation
│• Tokenize   │ • Filter empty
│• Clean      │ • Return: ["you", "are", "stupid"]
└──────┬──────┘
       │
       ▼
┌──────────────────────────────────────────────────────────────┐
│              classify_post(words, tokenized_data)            │
│                    (Single Function Call)                    │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Step 1: Build DFAs internally                               │
│  ├─ hate_dfa = build_hate_speech_dfa()                       │
│  ├─ offensive_dfa = build_offensive_language_dfa()           │
│  └─ spam_dfa = build_spam_detection_dfa()                    │
│                                                              │
│  Step 2: Check words against each DFA                        │
│  ├─ has_hate, hate_words = check_words_against_dfa(          │
│  │     words, hate_dfa)                                      │
│  │  Result: (True, ["stupid"])                               │
│  ├─ has_offensive, offensive_words = check_words_against_dfa(│
│  │     words, offensive_dfa)                                 │
│  │  Result: (False, [])                                      │
│  └─ has_spam_text, spam_words = check_words_against_dfa(     │
│       words, spam_dfa)                                       │
│     Result: (False, [])                                      │
│                                                              │
│  Step 3: Check spam patterns                                 │
│  └─ has_spam_patterns = check_spam_patterns(tokenized_data)  │
│     Result: False (no excessive hashtags/urls)               │
│                                                              │
│  Step 4: Determine category based on priority                │
│  ├─ IF has_hate: category = 'violation'  ← MATCHED           │
│  ├─ ELIF has_spam: category = 'violation'                    │
│  ├─ ELIF has_offensive: category = 'needs_review'            │
│  └─ ELSE: category = 'safe'                                  │
│                                                              │
│  Step 5: Build violations list                               │
│  └─ violations = ["hate_speech: stupid"]                     │
│                                                              │
│  Step 6: Return result                                       │
│  └─ return ('violation', ["hate_speech: stupid"])            │
│                                                              │
└──────────────────────────────┬───────────────────────────────┘
                               │
                               ▼
                  ┌────────────────────────┐
                  │  moderate_post()       │
                  │  (Controller formats)  │
                  │                        │
                  │  return {              │
                  │    'success': True,    │
                  │    'error': None,      │
                  │    'data': {           │
                  │      'category':       │
                  │        'violation',    │
                  │      'violations': [   │
                  │        'hate_speech:   │
                  │         stupid'        │
                  │      ],                │
                  │      'original_text':  │
                  │        "You are        │
                  │         stupid!"       │
                  │    }                   │
                  │  }                     │
                  └────────────────────────┘
```

---

## 4. Functional Flow Sequence

```
User Input → Controller → Preprocessing → classify_post() → Results

Step 1: moderate_post("You are stupid!")
            │
            ▼
Step 2: Tokenize text
        └─ preprocessing.tokenize_post(text)
        └─ Return: tokenized dictionary
            │
            ▼
Step 3: Prepare words for moderation
        └─ helpers.prepare_text_for_moderation(normalized_text)
        ├─ preprocessing.prepare_words(text)
        └─ Return: ["you", "are", "stupid"]
            │
            ▼
Step 4: Classify post (SINGLE FUNCTION)
        └─ content_moderator.classify_post(words, tokenized)
            │
            ├─ Internally builds 3 DFAs
            ├─ Checks each word against each DFA
            ├─ Checks spam patterns (hashtags/urls)
            ├─ Determines category by priority:
            │   Priority 1: hate_speech → violation
            │   Priority 2: spam → violation
            │   Priority 3: offensive → needs_review
            │   Priority 4: none → safe
            │
            └─ Returns: ('violation', ['hate_speech: stupid'])
            │
            ▼
Step 5: Controller formats response
        └─ Structure final output with success/error handling
            │
            ▼
Step 6: Return to User
        └─ {
             'success': True,
             'data': {
               'category': 'violation',
               'violations': ['hate_speech: stupid'],
               'original_text': 'You are stupid!'
             }
           }
```

---

## 5. DFA State Transition Diagrams

### Hate Speech Detection DFA

```
Hate Speech Detection DFA:

    ┌───────┐
    │  q0   │  (Start State)
    └───┬───┘
        │
        │ Symbol(word) where word ∈ HATE_SPEECH_WORDS
        ▼
    ┌───────┐
    │  q1   │  (Final/Accepting State)
    └───┬───┘
        │
        │ Symbol(word) where word ∈ HATE_SPEECH_WORDS (self-loop)
        └──────┐
               │
               ▼
           ┌───────┐
           │  q1   │
           └───────┘

Note: Only 2 states exist in implementation.
If any input word is in HATE_SPEECH_WORDS, DFA accepts (q0→q1).

```
### Offensive Language Detection DFA

```
Offensive Language Detection DFA
┌───────┐
│  q0   │  (Start State)
│       │
└───┬───┘
    │
    │ if Symbol(word) where word ∈ OFFENSIVE_WORDS
    │
    ▼
┌───────┐
│  q1   │  (Final/Accepting State)
│       │
└───┬───┘
    │
    │ Symbol(word) ∈ OFFENSIVE_WORDS (self-loop)
    │
    └──────────────┐
                   │
                   ▼
               ┌───────┐
               │  q1   │
               │       │
               └───────┘

Implementation Notes:
- Only 2 states: q0 (start) and q1 (accepting)
- Transition q0 → q1 occurs when input Symbol matches any word in OFFENSIVE_WORDS
- Self-loop on q1 allows detection of multiple offensive words
- If DFA accepts (reaches q1), offensive language is detected
```

### Spam Detection DFA
```
Spam Detection DFA

┌───────┐
│  q0   │  (Start State)
│       │
└───┬───┘
    │
    │ if Symbol(phrase) where phrase ∈ SPAM_PHRASES
    │
    ▼
┌───────┐
│  q1   │  (Final/Accepting State)
│       │
└───┬───┘
    │
    │ Symbol(phrase) ∈ SPAM_PHRASES (self-loop)
    │
    └──────────────┐
                   │
                   ▼
               ┌───────┐
               │  q1   │
               │       │
               └───────┘

Implementation Notes:
- Only 2 states: q0 (start) and q1 (accepting)
- Transition q0 → q1 occurs when input Symbol matches any phrase in SPAM_PHRASES
- Self-loop on q1 allows detection of multiple spam phrases
- If DFA accepts (reaches q1), spam is detected
```
### 6. Classification Priority Logic
┌─────────────────────────────────────┐
│    classify_post() Decision Tree    │
└─────────────────────────────────────┘

                    START
                      │
                      ▼
            ┌──────────────────┐
            │  has_hate_speech? │
            └────┬────────┬─────┘
                 │ YES    │ NO
                 ▼        │
          ┌──────────┐    │
          │VIOLATION │    │
          │ (highest │    │
          │ priority)│    │
          └──────────┘    │
                          ▼
                 ┌──────────────────┐
                 │  has_spam_text   │
                 │  OR              │
                 │  has_spam_pattern?│
                 └────┬────────┬────┘
                      │ YES    │ NO
                      ▼        │
                 ┌──────────┐  │
                 │VIOLATION │  │
                 └──────────┘  │
                               ▼
                      ┌──────────────────┐
                      │  has_offensive?  │
                      └────┬────────┬────┘
                           │ YES    │ NO
                           ▼        ▼
                      ┌─────────┐ ┌──────┐
                      │NEEDS_   │ │SAFE  │
                      │REVIEW   │ │      │
                      └─────────┘ └──────┘