# Post Transformation and Action Suggestion Module

## 1. Module Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────┐
│            Post Transformation Module (FST-Based)                   │
├─────────────────────────────────────────────────────────────────────┤
│                                                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                 Controller Layer                            │    │
│  │          (post_transformation_controller)                   │    │
│  │                                                             │    │
│  │  ┌─────────────┐  ┌──────────────┐  ┌──────────────────┐    │    │
│  │  │transform_   │  │generate_     │  │generate_warning_ │    │    │
│  │  │post_text()  │  │moderation_   │  │message()         │    │    │
│  │  │             │  │actions()     │  │                  │    │    │
│  │  └─────────────┘  └──────────────┘  └──────────────────┘    │    │
│  │           │                │                 │              │    │
│  └───────────┼────────────────┼─────────────────┼──────────────┘    │
│              │                │                 │                   │
│              ▼                ▼                 ▼                   │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │                 FST Core Layer                              │    │
│  │            (post_transformation.py)                         │    │
│  │                                                             │    │
│  │  ┌──────────────────────┐  ┌──────────────────────────┐     │    │
│  │  │build_offensive_      │  │apply_fst_to_text()       │     │    │
│  │  │word_fst()            │  │                          │     │    │
│  │  │                      │  │ • Tokenize text          │     │    │
│  │  │ Creates FST with:    │  │ • Clean punctuation      │     │    │
│  │  │ • start state        │  │ • Check offensive set    │     │    │
│  │  │ • replaced state     │  │ • Apply transformations  │     │    │
│  │  │ • word→*** trans.    │  │ • Collect replacements   │     │    │
│  │  └──────────────────────┘  └──────────────────────────┘     │    │
│  │              │                         │                    │    │
│  │              │        ┌────────────────┘                    │    │
│  │              │        │                                     │    │
│  │              │        ▼                                     │    │
│  │              │  ┌──────────────────────┐                    │    │
│  │              │  │get_offensive_words_  │                    │    │
│  │              │  │set()                 │                    │    │
│  │              │  │                      │                    │    │
│  │              │  │ Returns: HATE ∪      │                    │    │
│  │              │  │          OFFENSIVE   │                    │    │
│  │              │  └──────────────────────┘                    │    │
│  │              │                                              │    │
│  │              └─────────────┬────────────────────────────────┘    │
│  │                            │                                     │
│  │                   Uses pyformlang.fst                            │
│  │                            │                                     │
│  └────────────────────────────┼─────────────────────────────────────┘
│                               │                                     │
│                               ▼                                     │
│  ┌─────────────────────────────────────────────────────────────┐    │
│  │              Word Dictionary Layer                          │    │
│  │                  (src.util.words)                           │    │
│  │                                                             │    │
│  │  ┌──────────────────┐  ┌──────────────────────────────┐     │    │
│  │  │HATE_SPEECH_      │  │OFFENSIVE_WORDS               │     │    │
│  │  │WORDS             │  │                              │     │    │
│  │  │                  │  │ • Profanity                  │     │    │
│  │  │ • Slurs          │  │ • Insults                    │     │    │
│  │  │ • Discriminatory │  │ • Derogatory terms           │     │    │
│  │  │   terms          │  │                              │     │    │
│  │  └──────────────────┘  └──────────────────────────────┘     │    │
│  │              │                         │                    │    │
│  │              └─────────────┬───────────┘                    │    │
│  │                            │                                │    │
│  │                   Union of word sets                        │    │
│  │                  Fed into FST builder                       │    │
│  └─────────────────────────────────────────────────────────────┘    │
│                                                                     │
└─────────────────────────────────────────────────────────────────────┘
```

---

## 2. UML Structure Diagram

```
  ┌─────────────────────────────┐
  │  Post Transformation API    │
  │                             │
  │  + transform_post_text()    │
  │  + generate_moderation_     │
  │    actions()                │
  │  + generate_warning_        │
  │    message()                │
  └─────────────┬───────────────┘
                │ uses
                ▼
  ┌─────────────────────────────┐
  │    FST Builder & Processor  │
  │  (post_transformation.py)   │
  │                             │
  │  + build_offensive_word_    │
  │    fst()                    │
  │    - Creates FST structure  │
  │    - Adds transitions       │
  │    - Sets start/final states│
  │                             │
  │  + get_offensive_words_set()│
  │    - Returns HATE ∪         │
  │      OFFENSIVE              │
  │                             │
  │  + apply_fst_to_text()      │
  │    - Tokenizes input        │
  │    - Cleans punctuation     │
  │    - Checks offensive set   │
  │    - Applies FST logic      │
  │    - Returns transformed    │
  │      text + replacements    │
  └─────────────┬───────────────┘
                │ uses
                ▼
  ┌─────────────────────────────┐
  │      pyformlang.fst.FST     │
  │                             │
  │  + add_transitions()        │
  │  + add_start_state()        │
  │  + add_final_state()        │
  │                             │
  │  FST Structure:             │
  │  ┌───────────────────────┐  │
  │  │ start ─word→ replaced │  │
  │  │         /  ***        │  │
  │  │    (input/output)     │  │
  │  └───────────────────────┘  │
  └─────────────┬───────────────┘
                │ reads from
                ▼
  ┌─────────────────────────────┐
  │   Word Dictionary Module    │
  │      (src.util.words)       │
  │                             │
  │  + HATE_SPEECH_WORDS: Set   │
  │  + OFFENSIVE_WORDS: Set     │
  │                             │
  │  Usage in FST:              │
  │  For each word w in         │
  │  (HATE ∪ OFFENSIVE):        │
  │   FST: start ─w/***─> replaced│
  └─────────────────────────────┘
```

---

# 3. Data Flow Diagram

### Single Post Transformation Flow

```
┌─────────────┐
│Original     │ "You stupid fucking bastard!"
│Post Text    │
└──────┬──────┘
       │
       ▼
┌─────────────┐
│Text         │ apply_fst_to_text()
│Tokenization │ • Split by whitespace
├─────────────┤ • Create word list
│Step 1       │ • Preserve original words
└──────┬──────┘
       │ ["You", "stupid", "fucking", "bastard!"]
       ▼
┌──────────────────────────────────────────────────────────────┐
│                    Word Processing Loop                      │
├──────────────────────────────────────────────────────────────┤
│                                                              │
│  Get offensive word set: HATE ∪ OFFENSIVE                    │
│                                                              │
│  For each word in tokenized list:                           │
│                                                              │
│  Word 1: "You"                                               │
│  ┌─────────────────┐                                         │
│  │Normalization    │                                         │
│  │• Store original │ original_word = "You"                   │
│  │• Lowercase      │ word_clean = "you"                      │
│  │• Replace punct. │ Remove: .,!?";:()¡¿*-                   │
│  │  (.replace())   │ word_clean = "you"                      │
│  └────────┬────────┘                                         │
│           │                                                  │
│           ▼                                                  │
│  ┌─────────────────┐     ┌──────────────────────┐           │
│  │Check against    │     │Offensive Set Lookup: │           │
│  │offensive_words  │────→│"you" ∉ offensive set │           │
│  └─────────────────┘     └──────────┬───────────┘           │
│                                     │                        │
│                                     ▼                        │
│                          ┌──────────────────┐                │
│                          │Keep original: "You"               │
│                          │transformed_words                 │
│                          │  = ["You"]                       │
│                          └──────────────────┘                │
│                                                              │
│  Word 2: "stupid"                                            │
│  ┌─────────────────┐                                         │
│  │Normalization    │                                         │
│  │• Store original │ original_word = "stupid"                │
│  │• Lowercase      │ word_clean = "stupid"                   │
│  │• Replace punct. │ word_clean = "stupid"                   │
│  └────────┬────────┘                                         │
│           │                                                  │
│           ▼                                                  │
│  ┌─────────────────┐     ┌──────────────────────┐           │
│  │Check against    │     │Offensive Set Lookup: │           │
│  │offensive_words  │────→│"stupid" ∈ OFFENSIVE ✓│           │
│  └─────────────────┘     └──────────┬───────────┘           │
│                                     │                        │
│                                     ▼                        │
│                          ┌──────────────────────┐            │
│                          │FST Transition Logic: │            │
│                          │start ─stupid/***→ replaced         │
│                          └──────────┬───────────┘            │
│                                     │                        │
│                                     ▼                        │
│                          ┌──────────────────────┐            │
│                          │Output: "***"         │            │
│                          │Add to replacements:  │            │
│                          │  ["stupid"]          │            │
│                          │transformed_words     │            │
│                          │  = ["You", "***"]    │            │
│                          └──────────────────────┘            │
│                                                              │
│  Word 3: "fucking"                                           │
│  ┌─────────────────┐                                         │
│  │Normalization    │                                         │
│  │• Store original │ original_word = "fucking"               │
│  │• Lowercase      │ word_clean = "fucking"                  │
│  │• Replace punct. │ word_clean = "fucking"                  │
│  └────────┬────────┘                                         │
│           │                                                  │
│           ▼                                                  │
│  ┌─────────────────┐     ┌──────────────────────┐           │
│  │Check against    │     │Offensive Set Lookup: │           │
│  │offensive_words  │────→│"fucking" ∈ HATE ✓    │           │
│  └─────────────────┘     └──────────┬───────────┘           │
│                                     │                        │
│                                     ▼                        │
│                          ┌──────────────────────┐            │
│                          │FST Transition Logic: │            │
│                          │start ─fucking/***→ replaced        │
│                          └──────────┬───────────┘            │
│                                     │                        │
│                                     ▼                        │
│                          ┌──────────────────────┐            │
│                          │Output: "***"         │            │
│                          │Add to replacements:  │            │
│                          │  ["stupid","fucking"]│            │
│                          │transformed_words     │            │
│                          │  = ["You","***","***"│            │
│                          └──────────────────────┘            │
│                                                              │
│  Word 4: "bastard!"                                          │
│  ┌─────────────────┐                                         │
│  │Normalization    │                                         │
│  │• Store original │ original_word = "bastard!"              │
│  │• Lowercase      │ word_clean = "bastard!"                 │
│  │• Replace punct. │ Remove ! → word_clean = "bastard"       │
│  └────────┬────────┘                                         │
│           │                                                  │
│           ▼                                                  │
│  ┌─────────────────┐     ┌──────────────────────┐           │
│  │Check against    │     │Offensive Set Lookup: │           │
│  │offensive_words  │────→│"bastard" ∈ OFFENSIVE ✓           │
│  └─────────────────┘     └──────────┬───────────┘           │
│                                     │                        │
│                                     ▼                        │
│                          ┌──────────────────────┐            │
│                          │FST Transition Logic: │            │
│                          │start ─bastard/***→ replaced        │
│                          └──────────┬───────────┘            │
│                                     │                        │
│                                     ▼                        │
│                          ┌──────────────────────┐            │
│                          │Output: "***"         │            │
│                          │Add to replacements:  │            │
│                          │["stupid","fucking",  │            │
│                          │ "bastard"]           │            │
│                          │transformed_words     │            │
│                          │=["You","***","***",  │            │
│                          │  "***"]              │            │
│                          └──────────────────────┘            │
└──────────────────────────────────────────────────────────────┘
           │
           ▼
┌──────────────────────┐
│Text Reconstruction   │
│Join transformed words│
│with spaces           │
└──────────┬───────────┘
           │
           ▼
┌──────────────────────┐
│   Final Output       │
│                      │
│censored_text:        │
│  "You *** *** ***"   │
│                      │
│replacements:         │
│  ["stupid",          │
│   "fucking",         │
│   "bastard"]         │
└──────────────────────┘
```

---

## 4. Functional Flow Sequence

```
User Input → FST Builder → Text Processor → Word Transformation → Output

Step 1: User calls transform_post_text("You stupid fucking bastard!")
            │
            ▼
Step 2: Build FST
        └─ build_offensive_word_fst()
        ├─ Get word sets from src.util.words
        │   ├─ HATE_SPEECH_WORDS = {...}
        │   └─ OFFENSIVE_WORDS = {...}
        ├─ Create union: all_offensive = HATE ∪ OFFENSIVE
        ├─ Initialize FST object
        ├─ Create transitions list
        │   └─ For each word w in all_offensive:
        │       transitions.append(('start', w, 'replaced', ['***']))
        ├─ Add transitions to FST
        │   └─ fst.add_transitions(transitions)
        ├─ Set start state: 'start'
        ├─ Set final state: 'replaced'
        └─ Return: FST object with N transitions
            │
            ▼
Step 3: Get Offensive Word Set
        └─ get_offensive_words_set()
        ├─ Create union: HATE_SPEECH_WORDS ∪ OFFENSIVE_WORDS
        └─ Return: offensive_words set
            │
            ▼
Step 4: Text Tokenization
        └─ apply_fst_to_text(text, fst)
        ├─ Check if text is empty → return early if yes
        ├─ Get offensive_words set
        ├─ Split text by whitespace
        │   └─ words = ["You", "stupid", "fucking", "bastard!"]
        ├─ Initialize empty lists:
        │   ├─ transformed_words = []
        │   └─ replacements = []
        └─ Proceed to word processing loop
            │
            ▼
Step 5: Process Word 1: "You"
        ├─ Store original: original_word = "You"
        ├─ Convert to lowercase: word_clean = "you"
        ├─ Remove punctuation via replace():
        │   └─ For each punct in '.,!?";:()¡¿*-':
        │       word_clean = word_clean.replace(punct, '')
        │   └─ Result: word_clean = "you"
        ├─ Check if "you" in offensive_words: False
        ├─ No transformation needed
        ├─ Keep original word: "You"
        └─ transformed_words = ["You"]
            │
            ▼
Step 6: Process Word 2: "stupid"
        ├─ Store original: original_word = "stupid"
        ├─ Convert to lowercase: word_clean = "stupid"
        ├─ Remove punctuation: word_clean = "stupid"
        ├─ Check if "stupid" in offensive_words: True ✓
        ├─ Apply FST transformation logic:
        │   ├─ FST defines: start ─stupid/***→ replaced
        │   └─ Output: "***"
        ├─ Add to transformed_words: "***"
        ├─ Add to replacements: "stupid"
        └─ transformed_words = ["You", "***"]
           replacements = ["stupid"]
            │
            ▼
Step 7: Process Word 3: "fucking"
        ├─ Store original: original_word = "fucking"
        ├─ Convert to lowercase: word_clean = "fucking"
        ├─ Remove punctuation: word_clean = "fucking"
        ├─ Check if "fucking" in offensive_words: True ✓
        ├─ Apply FST transformation logic:
        │   ├─ FST defines: start ─fucking/***→ replaced
        │   └─ Output: "***"
        ├─ Add to transformed_words: "***"
        ├─ Add to replacements: "fucking"
        └─ transformed_words = ["You", "***", "***"]
           replacements = ["stupid", "fucking"]
            │
            ▼
Step 8: Process Word 4: "bastard!"
        ├─ Store original: original_word = "bastard!"
        ├─ Convert to lowercase: word_clean = "bastard!"
        ├─ Remove punctuation via replace():
        │   └─ Remove '!' → word_clean = "bastard"
        ├─ Check if "bastard" in offensive_words: True ✓
        ├─ Apply FST transformation logic:
        │   ├─ FST defines: start ─bastard/***→ replaced
        │   └─ Output: "***"
        ├─ Add to transformed_words: "***"
        ├─ Add to replacements: "bastard"
        └─ transformed_words = ["You", "***", "***", "***"]
           replacements = ["stupid", "fucking", "bastard"]
            │
            ▼
Step 9: Text Reconstruction
        └─ Join transformed_words with spaces
        ├─ censored_text = "You *** *** ***"
        └─ Return (censored_text, replacements)
            │
            ▼
Step 10: Generate Warning and Actions (if needed)
        ├─ Check replacement count: 3 > 0
        ├─ Determine category based on count:
        │   └─ 3 replacements → "violation"
        ├─ Generate warning:
        │   └─ generate_warning_message("violation", violations)
        │   └─ "This post violates community guidelines and has been blocked."
        └─ Generate actions:
            └─ generate_moderation_actions("violation", violations)
            ├─ Action 1: block post (automatic)
            ├─ Action 2: blur content (manual)
            └─ Action 3: account warning (automatic)
            │
            ▼
Step 11: Return to User
        └─ Complete result:
           ├─ censored_text: "You *** *** ***"
           ├─ replacements: ["stupid", "fucking", "bastard"]
           ├─ warning: "This post violates community guidelines..."
           └─ actions: [block, blur, account_warning]
```

## 5. FST State Transition Diagrams

### Offensive Word Censoring FST

```
Finite State Transducer
                  for Offensive Word Censoring
                  ═══════════════════════════

Input Alphabet: Σ = {all words from HATE_SPEECH_WORDS ∪ OFFENSIVE_WORDS}
Output Alphabet: Γ = {***}

States: Q = {start, replaced}
Initial State: q₀ = start
Final States: F = {replaced}


╔════════════════════════════════════════╗
║  FST Transition Function δ             ║
╠════════════════════════════════════════╣
║                                        ║
║  For each word w ∈ Σ:                  ║
║                                        ║
║    δ(start, w) = (replaced, ***)      ║
║                                        ║
║  Where:                                ║
║    - Input: offensive word w           ║
║    - Output: censorship symbol ***     ║
║    - Next state: replaced              ║
╚════════════════════════════════════════╝


Visual Representation:

 ┌──────────────┐                    ┌──────────────┐
 │              │   w₁ : ***         │              │
 │              │───────────────────>│              │
 │              │   w₂ : ***         │              │
 │    start     │───────────────────>│   replaced   │
 │   (initial)  │   w₃ : ***         │    (final)   │
 │              │───────────────────>│              │
 │              │   ...              │              │
 │              │   wₙ : ***         │              │
 └──────────────┘───────────────────>└──────────────┘

Where:
  wᵢ ∈ HATE_SPEECH_WORDS ∪ OFFENSIVE_WORDS
  n = |HATE_SPEECH_WORDS ∪ OFFENSIVE_WORDS|


Example Transitions:
  δ(start, "stupid")  = (replaced, "***")
  δ(start, "bastard") = (replaced, "***")
  δ(start, "fuck")    = (replaced, "***")
  δ(start, "fucking") = (replaced, "***")
  δ(start, "jerk")    = (replaced, "***")
  δ(start, "bitch")   = (replaced, "***")
  δ(start, "damn")    = (replaced, "***")
```

### FST Execution Trace Example

```
Input Sequence: ["stupid", "fucking", "bastard"]

Execution Trace:

Step 1:
  Current State: start
  Input Symbol: "stupid"
  Transition: δ(start, "stupid") = (replaced, "***")
  Output: "***"
  New State: replaced

Step 2:
  Current State: replaced (reset to start for next word)
  Input Symbol: "fucking"
  Transition: δ(start, "fucking") = (replaced, "***")
  Output: "***"
  New State: replaced

Step 3:
  Current State: replaced (reset to start for next word)
  Input Symbol: "bastard"
  Transition: δ(start, "bastard") = (replaced, "***")
  Output: "***"
  New State: replaced

Final State: replaced (accepting state)
Output Sequence: ["***", "***", "***"]
```

## 6. Punctuation Cleaning Process

```
Punctuation characters removed: '.,!?";:()¡¿*-'

Method: Sequential .replace() calls

Example transformations:

Input Word        → After Lowercase → After Punct. Clean → Final
─────────────────────────────────────────────────────────────────
"bastard!"        → "bastard!"      → "bastard"          → "bastard"
"STUPID"          → "stupid"        → "stupid"           → "stupid"
"f*ck"            → "f*ck"          → "fck"              → "fck"
"son-of-a-bitch"  → "son-of-a-bitch"→ "sonofabitch"      → "sonofabitch"
"¡jerk!"          → "¡jerk!"        → "jerk"             → "jerk"
"stupid..."       → "stupid..."     → "stupid"           → "stupid"

Process:
  1. Store original_word
  2. word_clean = word.lower()
  3. For each punct in '.,!?";:()¡¿*-':
       word_clean = word_clean.replace(punct, '')
  4. Check word_clean in offensive_words
  5. If found: output "***", else: keep original_word
```
