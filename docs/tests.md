# Tests Documentation

## Preprocessing Module

### Scenarios

| **Name**          | **File**                | **Scenario**                                                                        |
|-------------------|-------------------------|-------------------------------------------------------------------------------------|
| Extract Mentions  | preprocessing_test      | Extract user mentions (@username) from social media text, handling edge cases.     |
| Extract Hashtags  | preprocessing_test      | Extract hashtags (#tag) from social media text, including numbers and underscores. |
| Extract URLs      | preprocessing_test      | Extract HTTP/HTTPS URLs from text, validating protocol requirements.               |
| Extract Emojis    | preprocessing_test      | Extract Unicode emojis from text, including complex flag emojis.                   |
| Normalize Text    | preprocessing_test      | Normalize text by converting to lowercase and removing extra whitespace.           |
| Tokenize Post     | preprocessing_test      | Complete tokenization of social media posts extracting all elements.               |
| Edge Cases        | preprocessing_test      | Verify functions handle edge cases without crashing and maintain data integrity.   |
| Type Validation   | preprocessing_test      | Verify all extracted elements maintain proper string data types.                   |

### Use Cases

#### Test Objective: Verify that the `extract_mentions` method correctly identifies user mentions in social media text.

| **Method**          | **Stage**         | **Input Values**                           | **Expected Result**                        |
|---------------------|-------------------|--------------------------------------------|---------------------------------------------|
| `extract_mentions`  | Extract Mentions  | `"Hello @john and @maria"`                 | `["@john", "@maria"]`                      |
| `extract_mentions`  | Extract Mentions  | `""`                                       | `[]`                                       |
| `extract_mentions`  | Extract Mentions  | `"This is just normal text"`               | `[]`                                       |
| `extract_mentions`  | Extract Mentions  | `"Contact @user123 or @test_user_456"`     | `["@user123", "@test_user_456"]`           |
| `extract_mentions`  | Extract Mentions  | `"Email me at user@domain.com"`            | `["@domain"]`                              |
| `extract_mentions`  | Extract Mentions  | `"@@invalid but @valid_user works"`        | `["@invalid", "@valid_user"]`              |
| `extract_mentions`  | Extract Mentions  | `"Follow me @"`                            | `[]`                                       |

#### Test Objective: Verify that the `extract_hashtags` method correctly identifies hashtags in social media text.

| **Method**          | **Stage**         | **Input Values**                           | **Expected Result**                        |
|---------------------|-------------------|--------------------------------------------|---------------------------------------------|
| `extract_hashtags`  | Extract Hashtags  | `"#python and #coding are fun"`            | `["#python", "#coding"]`                   |
| `extract_hashtags`  | Extract Hashtags  | `""`                                       | `[]`                                       |
| `extract_hashtags`  | Extract Hashtags  | `"This is just normal text"`               | `[]`                                       |
| `extract_hashtags`  | Extract Hashtags  | `"#AI2023 #MachineLearning #123test"`      | `["#AI2023", "#MachineLearning", "#123test"]` |
| `extract_hashtags`  | Extract Hashtags  | `"#hash_tag #test_123"`                    | `["#hash_tag", "#test_123"]`               |
| `extract_hashtags`  | Extract Hashtags  | `"Price is # 100 dollars"`                 | `[]`                                       |
| `extract_hashtags`  | Extract Hashtags  | `"Tag this #"`                             | `[]`                                       |

#### Test Objective: Verify that the `extract_urls` method correctly identifies HTTP and HTTPS URLs in text.

| **Method**      | **Stage**     | **Input Values**                                                          | **Expected Result**                                                        |
|-----------------|---------------|---------------------------------------------------------------------------|-----------------------------------------------------------------------------|
| `extract_urls`  | Extract URLs  | `"Visit https://example.com for more info"`                              | `["https://example.com"]`                                                  |
| `extract_urls`  | Extract URLs  | `"Check https://site1.com and http://site2.org"`                         | `["https://site1.com", "http://site2.org"]`                                |
| `extract_urls`  | Extract URLs  | `""`                                                                      | `[]`                                                                        |
| `extract_urls`  | Extract URLs  | `"This is just normal text"`                                              | `[]`                                                                        |
| `extract_urls`  | Extract URLs  | `"Go to https://example.com/path?param=value#section"`                    | `["https://example.com/path?param=value#section"]`                         |
| `extract_urls`  | Extract URLs  | `"Protocol missing: www.example.com"`                                     | `["www.example.com"]`                                                      |
| `extract_urls`  | Extract URLs  | `"Invalid: ftp://example.com"`                                            | `["example.com"]`                                                          |

#### Test Objective: Verify that the `extract_emojis` method correctly identifies Unicode emojis in text.

| **Method**      | **Stage**     | **Input Values**                                  | **Expected Result**                           |
|-----------------|---------------|---------------------------------------------------|-----------------------------------------------|
| `extract_emojis`| Extract Emojis| `"I'm happy 😊 and excited 🎉"`                   | `["😊", "🎉"]`                                |
| `extract_emojis`| Extract Emojis| `""`                                              | `[]`                                          |
| `extract_emojis`| Extract Emojis| `"This is just normal text"`                      | `[]`                                          |
| `extract_emojis`| Extract Emojis| `"Great job! 👏👏👏"`                             | `["👏", "👏", "👏"]`                          |
| `extract_emojis`| Extract Emojis| `"Coding 💻 with coffee ☕ and music 🎵"`         | `["💻", "☕", "🎵"]`                          |
| `extract_emojis`| Extract Emojis| `"Going to France 🇫🇷 and Spain 🇪🇸"`            | `["🇫", "🇷", "🇪", "🇸"]`                     |
| `extract_emojis`| Extract Emojis| `"Sunny day ☀️ with flowers 🌸"`                 | `["☀", "🌸"]`                                |

#### Test Objective: Verify that the `normalize_text` method correctly normalizes text by converting to lowercase and removing extra whitespace.

| **Method**      | **Stage**     | **Input Values**                              | **Expected Result**                           |
|-----------------|---------------|-----------------------------------------------|-----------------------------------------------|
| `normalize_text`| Normalize Text| `"Hello World"`                               | `"hello world"`                               |
| `normalize_text`| Normalize Text| `"  Multiple    Spaces   Here  "`             | `"multiple spaces here"`                      |
| `normalize_text`| Normalize Text| `""`                                          | `""`                                          |
| `normalize_text`| Normalize Text| `"   "`                                       | `""`                                          |
| `normalize_text`| Normalize Text| `"MiXeD CaSe WiTh UPPERCASE"`                 | `"mixed case with uppercase"`                 |
| `normalize_text`| Normalize Text| `"Café Résumé Naïve"`                         | `"café résumé naïve"`                         |
| `normalize_text`| Normalize Text| `"Text\twith\ttabs\nand\nlines"`               | `"text with tabs and lines"`                  |
| `normalize_text`| Normalize Text| `"Text123 with... punctuation!!!"`            | `"text123 with... punctuation!!!"`           |

#### Test Objective: Verify that the `tokenize_post` method correctly performs complete tokenization of social media posts.

| **Method**      | **Stage**     | **Input Values**                                                                                         | **Expected Result**                                                                                                                                                                                                                                                                                         |
|-----------------|---------------|----------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| `tokenize_post` | Tokenize Post | `"Hello @john! Check #python at https://python.org 🚀"`                                                  | `{'original_text': "Hello @john! Check #python at https://python.org 🚀", 'mentions': ["@john"], 'hashtags': ["#python"], 'urls': ["https://python.org"], 'emojis': ["🚀"], 'normalized_text': "hello @john! check #python at https://python.org 🚀"}`                                              |
| `tokenize_post` | Tokenize Post | `""`                                                                                                     | `{'original_text': "", 'mentions': [], 'hashtags': [], 'urls': [], 'emojis': [], 'normalized_text': ""}`                                                                                                                                                                                                   |
| `tokenize_post` | Tokenize Post | `"Just regular text here"`                                                                               | `{'original_text': "Just regular text here", 'mentions': [], 'hashtags': [], 'urls': [], 'emojis': [], 'normalized_text': "just regular text here"}`                                                                                                                                                       |
| `tokenize_post` | Tokenize Post | `"Hey @user1 @user2! Tags: #tech #AI Links: https://site1.com https://site2.org Fun: 🎉🚀💻"`          | `{'original_text': "Hey @user1 @user2! Tags: #tech #AI Links: https://site1.com https://site2.org Fun: 🎉🚀💻", 'mentions': ["@user1", "@user2"], 'hashtags': ["#tech", "#AI"], 'urls': ["https://site1.com", "https://site2.org"], 'emojis': ["🎉", "🚀", "💻"], 'normalized_text': "hey @user1 @user2! tags: #tech #ai links: https://site1.com https://site2.org fun: 🎉🚀💻"}` |
| `tokenize_post` | Tokenize Post | `"   "`                                                                                                  | `{'original_text': "   ", 'mentions': [], 'hashtags': [], 'urls': [], 'emojis': [], 'normalized_text': ""}`                                                                                                                                                                                               |
| `tokenize_post` | Tokenize Post | `"¡Hola @maria! Revisa #programacion en https://ejemplo.com 🇪🇸"`                                       | `{'original_text': "¡Hola @maria! Revisa #programacion en https://ejemplo.com 🇪🇸", 'mentions': ["@maria"], 'hashtags': ["#programacion"], 'urls': ["https://ejemplo.com"], 'emojis': ["🇪", "🇸"], 'normalized_text': "¡hola @maria! revisa #programacion en https://ejemplo.com 🇪🇸"}`              |

#### Test Objective: Verify that edge cases do not cause function crashes and maintain proper data structure integrity.

| **Method**                 | **Stage**        | **Input Values**      | **Expected Result**                                                              |
|----------------------------|------------------|-----------------------|----------------------------------------------------------------------------------|
| `test_edge_cases_no_crash` | Edge Cases       | `"@"`                 | All functions execute without exceptions and return proper data structures      |
| `test_edge_cases_no_crash` | Edge Cases       | `"#"`                 | All functions execute without exceptions and return proper data structures      |
| `test_edge_cases_no_crash` | Edge Cases       | `"https://"`          | All functions execute without exceptions and return proper data structures      |
| `test_edge_cases_no_crash` | Edge Cases       | `"@@@@"`              | All functions execute without exceptions and return proper data structures      |
| `test_edge_cases_no_crash` | Edge Cases       | `"####"`              | All functions execute without exceptions and return proper data structures      |
| `test_edge_cases_no_crash` | Edge Cases       | `"@user#tag"`         | All functions execute without exceptions and return proper data structures      |
| `test_edge_cases_no_crash` | Edge Cases       | `"#tag@user"`         | All functions execute without exceptions and return proper data structures      |
| `test_edge_cases_no_crash` | Edge Cases       | `"🏳️‍🌈"`              | All functions execute without exceptions and return proper data structures      |

#### Test Objective: Verify that all extracted elements maintain proper string data types.

| **Method**                                | **Stage**              | **Input Values**                                              | **Expected Result**                                    |
|-------------------------------------------|------------------------|---------------------------------------------------------------|--------------------------------------------------------|
| `test_extracted_elements_are_strings`     | Data Type Validation   | `mentions=["@user1", "@user2"], hashtags=["#tag1", "#tag2"]` | All elements in lists are confirmed to be string type |
| `test_extracted_elements_are_strings`     | Data Type Validation   | `urls=["https://site1.com"], emojis=["🚀", "💻"]`           | All elements in lists are confirmed to be string type |
| `test_extracted_elements_are_strings`     | Data Type Validation   | `mentions=[], hashtags=[], urls=[], emojis=[]`               | Empty lists are handled properly                       |

## Content Moderation Module

### Scenarios

| **Name**                   | **File**                    | **Scenario**                                                                        |
|----------------------------|-----------------------------|-------------------------------------------------------------------------------------|
| DFA Construction           | content_moderation_test     | Verify DFA objects are built correctly with proper states and transitions.        |
| Hate Speech DFA            | content_moderation_test     | Build and validate hate speech detection DFA with proper state machine structure. |
| Offensive Language DFA     | content_moderation_test     | Build and validate offensive language detection DFA for review classification.    |
| Spam Detection DFA         | content_moderation_test     | Build and validate spam detection DFA with phrase recognition capabilities.       |
| Word Checking              | content_moderation_test     | Check words against DFA for pattern detection using pyformlang.                   |
| Word Set Management        | content_moderation_test     | Test moderation word sets for hate speech, offensive language, and spam phrases.  |
| Word Set Validation        | content_moderation_test     | Verify word sets contain expected content and proper structure.                   |
| Word Set Statistics        | content_moderation_test     | Verify word set statistics and counts are correctly calculated.                   |
| Case Sensitivity           | content_moderation_test     | Test case-insensitive word detection across all moderation categories.           |
| Edge Case Handling         | content_moderation_test     | Verify DFA functions handle edge cases without crashes and maintain integrity.    |
| Post Classification        | content_moderation_test     | Classify posts into safe, needs_review, or violation categories using DFA logic.  |
| Spam Pattern Detection     | content_moderation_test     | Detect spam based on excessive hashtags and URLs in tokenized data.               |
| Violation Precedence       | content_moderation_test     | Verify hate speech takes precedence over offensive language and spam.             |

### Use Cases

#### Test Objective: Verify that DFA construction methods create proper finite automata with correct states and transitions.

| **Method**                    | **Stage**           | **Input Values** | **Expected Result**                                                    |
|-------------------------------|---------------------|------------------|------------------------------------------------------------------------|
| `build_hate_speech_dfa`       | DFA Construction    | `None`           | `DeterministicFiniteAutomaton` object with start and final states     |
| `build_offensive_language_dfa`| DFA Construction    | `None`           | `DeterministicFiniteAutomaton` object with start and final states     |
| `build_spam_detection_dfa`    | DFA Construction    | `None`           | `DeterministicFiniteAutomaton` object with start and final states     |
| `build_hate_speech_dfa`       | State Validation    | `None`           | DFA with `len(states) > 0`                                            |
| `build_offensive_language_dfa`| State Validation    | `None`           | DFA with `len(states) > 0`                                            |
| `build_spam_detection_dfa`    | State Validation    | `None`           | DFA with `len(states) > 0`                                            |

#### Test Objective: Verify that the `check_words_against_dfa` method correctly detects hate speech words using DFA logic.

| **Method**              | **Stage**               | **Input Values**                                      | **Expected Result**                        |
|-------------------------|-------------------------|-------------------------------------------------------|--------------------------------------------|
| `check_words_against_dfa`| Hate Speech Detection  | `["you", "are", "stupid"], hate_dfa`                 | `(True, ["stupid"])`                       |
| `check_words_against_dfa`| Hate Speech Detection  | `["hello", "world"], hate_dfa`                       | `(False, [])`                              |
| `check_words_against_dfa`| Hate Speech Detection  | `[], hate_dfa`                                       | `(False, [])`                              |
| `check_words_against_dfa`| Hate Speech Detection  | `["hate", "you", "idiot"], hate_dfa`                 | `(True, ["hate", "idiot"])`                |
| `check_words_against_dfa`| Hate Speech Detection  | `["STUPID", "Moron"], hate_dfa`                      | `(True, ["stupid", "moron"])`              |
| `check_words_against_dfa`| Hate Speech Detection  | `["nice", "good", "great"], hate_dfa`                | `(False, [])`                              |

#### Test Objective: Verify that the `check_words_against_dfa` method correctly detects offensive language for review classification.

| **Method**              | **Stage**               | **Input Values**                                      | **Expected Result**                        |
|-------------------------|-------------------------|-------------------------------------------------------|--------------------------------------------|
| `check_words_against_dfa`| Offensive Detection    | `["this", "sucks", "badly"], offensive_dfa`          | `(True, ["sucks"])`                        |
| `check_words_against_dfa`| Offensive Detection    | `["great", "awesome"], offensive_dfa`                | `(False, [])`                              |
| `check_words_against_dfa`| Offensive Detection    | `["damn", "hell"], offensive_dfa`                    | `(True, ["damn", "hell"])`                 |
| `check_words_against_dfa`| Offensive Detection    | `[], offensive_dfa`                                  | `(False, [])`                              |
| `check_words_against_dfa`| Offensive Detection    | `["freaking", "jerk"], offensive_dfa`                | `(True, ["freaking", "jerk"])`             |
| `check_words_against_dfa`| Offensive Detection    | `["wonderful", "amazing"], offensive_dfa`            | `(False, [])`                              |

#### Test Objective: Verify that the `check_words_against_dfa` method correctly detects spam phrases using DFA logic.

| **Method**              | **Stage**               | **Input Values**                                           | **Expected Result**                        |
|-------------------------|-------------------------|------------------------------------------------------------|-------------------------------------------|
| `check_words_against_dfa`| Spam Detection         | `["buy", "now"], spam_dfa`                                | `(True, ["buy", "now"])` or `(True, ["buy"])` or `(True, ["now"])`  |
| `check_words_against_dfa`| Spam Detection         | `["hello", "friends"], spam_dfa`                          | `(False, [])`                             |
| `check_words_against_dfa`| Spam Detection         | `["free", "money"], spam_dfa`                             | `(True, ["free", "money"])` or `(True, ["free"])` or `(True, ["money"])` |
| `check_words_against_dfa`| Spam Detection         | `[], spam_dfa`                                            | `(False, [])`                             |
| `check_words_against_dfa`| Spam Detection         | `["bitcoin", "crypto"], spam_dfa`                         | `(True, ["bitcoin", "crypto"])` or `(True, ["bitcoin"])` or `(True, ["crypto"])` |
| `check_words_against_dfa`| Spam Detection         | `["normal", "conversation"], spam_dfa`                    | `(False, [])`                             |

#### Test Objective: Verify that individual word checking against moderation word sets works correctly.

| **Method**              | **Stage**               | **Input Values**                          | **Expected Result**                        |
|-------------------------|-------------------------|-------------------------------------------|--------------------------------------------|
| `check_words_against_dfa`| Word Checking          | `["stupid"], hate_dfa`                    | `(True, _)`                                |
| `check_words_against_dfa`| Word Checking          | `["hello"], hate_dfa`                     | `(False, _)`                               |
| `check_words_against_dfa`| Word Checking          | `["sucks"], offensive_dfa`                | `(True, _)`                                |
| `check_words_against_dfa`| Word Checking          | `["great"], offensive_dfa`                | `(False, _)`                               |
| `check_words_against_dfa`| Word Checking          | `[""], hate_dfa`                          | `(False, _)`                               |
| `check_words_against_dfa`| Word Checking          | `["STUPID"], hate_dfa`                    | `(True, ["stupid"])`                       |

#### Test Objective: Verify that moderation word sets contain expected content and structure.

| **Method**                | **Stage**               | **Input Values** | **Expected Result**                                                    |
|---------------------------|-------------------------|------------------|------------------------------------------------------------------------|
| `HATE_SPEECH_WORDS`       | Word Set Validation     | N/A              | Set contains words like 'hate', 'stupid', 'idiot', 'moron'            |
| `OFFENSIVE_WORDS`         | Word Set Validation     | N/A              | Set contains words like 'damn', 'hell', 'sucks'                        |
| `SPAM_PHRASES`            | Word Set Validation     | N/A              | Set contains phrases like 'buy', 'free', 'money'                       |
| `HATE_SPEECH_WORDS`       | Type Validation         | N/A              | `isinstance(HATE_SPEECH_WORDS, set)` returns `True`                   |
| `OFFENSIVE_WORDS`         | Type Validation         | N/A              | `isinstance(OFFENSIVE_WORDS, set)` returns `True`                      |
| `SPAM_PHRASES`            | Type Validation         | N/A              | `isinstance(SPAM_PHRASES, set)` returns `True`                         |
| `HATE_SPEECH_WORDS`       | Content Validation      | N/A              | All words are stored in lowercase format                               |
| `OFFENSIVE_WORDS`         | Content Validation      | N/A              | All words are stored in lowercase format                               |
| `SPAM_PHRASES`            | Content Validation      | N/A              | All phrases are stored in lowercase format                             |

#### Test Objective: Verify that word set statistics are correctly calculated.

| **Method**            | **Stage**               | **Input Values**                               | **Expected Result**                        |
|-----------------------|-------------------------|------------------------------------------------|--------------------------------------------|
| `len(HATE_SPEECH_WORDS)` | Statistics           | N/A                                            | `> 10`                                     |
| `len(OFFENSIVE_WORDS)`   | Statistics           | N/A                                            | `> 10`                                     |
| `len(SPAM_PHRASES)`      | Statistics           | N/A                                            | `> 10`                                     |
| Combined count           | Statistics           | N/A                                            | Total count `> 30`                         |
| `HATE_SPEECH_WORDS & OFFENSIVE_WORDS` | Overlap Check | N/A                                   | `len(overlap) == 0`                        |
| Set distinctness         | Validation           | N/A                                            | All three sets are different               |

#### Test Objective: Verify that edge cases do not cause function crashes and maintain proper data structure integrity.

| **Method**                 | **Stage**        | **Input Values**                      | **Expected Result**                                                              |
|----------------------------|------------------|---------------------------------------|----------------------------------------------------------------------------------|
| `check_words_against_dfa`  | Edge Cases       | `[], dfa`                             | `(False, [])`                                                                    |
| `check_words_against_dfa`  | Edge Cases       | `["a", "b"], dfa`                     | `(False, [])`                                                                    |
| `check_words_against_dfa`  | Edge Cases       | `["stupid", "stupid", "stupid"], dfa` | `(True, ["stupid"])` - no duplicates in matches                                  |
| `check_words_against_dfa`  | Edge Cases       | `["@#$%"], dfa`                       | `(False, [])`                                                                    |
| `check_words_against_dfa`  | Edge Cases       | `["Stupid", "STUPID", "stupid"], dfa` | `(True, ["stupid"])` - case-insensitive, no duplicates                           |
| `check_words_against_dfa`  | Edge Cases       | `["café", "naïve"], dfa`              | `(False, [])`                                                                    |
| `dfa.accepts()`            | DFA Direct Test  | `[Symbol("stupid")]`                  | `True`                                                                           |
| `dfa.accepts()`            | DFA Direct Test  | `[Symbol("hello")]`                   | `False`                                                                          |
| Multiple DFA independence  | Isolation Test   | Same word, different DFAs             | Each DFA only detects words from its own set                                     |
| Word not in any set        | Negative Test    | `["randomword"]` across all DFAs      | All return `(False, [])`                                                         |

#### Test Objective: Verify that `classify_post()` correctly categorizes posts into safe, needs_review, or violation based on content analysis.

| **Method**        | **Stage**                  | **Input Values**                                                                                  | **Expected Result**                                          |
|-------------------|----------------------------|---------------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| `classify_post`   | Safe Classification        | `words=["hello", "world", "nice", "day"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}` | `('safe', [])`                                               |
| `classify_post`   | Hate Speech Violation      | `words=["you", "are", "stupid", "idiot"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`  | `('violation', [violations containing 'hate_speech'])`       |
| `classify_post`   | Offensive Needs Review     | `words=["this", "sucks", "really", "badly"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}` | `('needs_review', [violations containing 'offensive'])`      |
| `classify_post`   | Spam Text Violation        | `words=["buy", "now", "free", "money"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`    | `('violation', [violations containing 'spam'])`              |
| `classify_post`   | Spam Pattern Violation     | `words=["check", "this", "out"]`, `tokenized={'hashtags': ['#tag1'...'#tag11'], 'urls': []}`         | `('violation', [violations containing 'spam'])`              |
| `classify_post`   | Excessive URLs             | `words=["visit", "sites"]`, `tokenized={'hashtags': [], 'urls': ['url1', 'url2', 'url3', 'url4']}`  | `('violation', [violations containing 'spam'])`              |
| `classify_post`   | Empty Input                | `words=[]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`                                  | `('safe', [])`                                               |
| `classify_post`   | Mixed Violations           | `words=["stupid", "buy", "now"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`           | `('violation', [violations containing 'hate_speech'])`       |
| `classify_post`   | Case Insensitive           | `words=["STUPID", "IDIOT"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`                | `('violation', [violations with lowercase words])`           |
| `classify_post`   | Multiple Hate Words        | `words=["stupid", "moron", "idiot"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`       | `('violation', [≥3 hate_speech violations])`                 |
| `classify_post`   | Multiple Offensive Words   | `words=["damn", "hell", "sucks"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`          | `('needs_review', [≥3 offensive violations])`                |
| `classify_post`   | Spam Text and Pattern      | `words=["buy", "free"]`, `tokenized={'hashtags': ['#tag1'...'#tag11'], 'urls': []}`                  | `('violation', [multiple spam violations])`                  |
| `classify_post`   | Safe with Tokens           | `words=["hello", "friends"]`, `tokenized={'hashtags': ['#hello'], 'urls': ['url'], 'mentions': ['@user']}` | `('safe', [])`                                     |
| `classify_post`   | Hashtag Boundary (10)      | `words=["check", "this"]`, `tokenized={'hashtags': ['#tag1'...'#tag10'], 'urls': []}`                | `('safe', [])`                                               |
| `classify_post`   | URL Boundary (3)           | `words=["visit", "these"]`, `tokenized={'hashtags': [], 'urls': ['url1', 'url2', 'url3']}`           | `('safe', [])`                                               |
| `classify_post`   | Offensive Without Hate     | `words=["damn", "this", "is", "bad"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`      | `('needs_review', [only offensive violations])`              |
| `classify_post`   | Return Type Validation     | `words=["hello"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`                          | Returns `tuple` with length 2                                |
| `classify_post`   | Category Type              | `words=["hello"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`                          | Category is `str` in ['safe', 'needs_review', 'violation']  |
| `classify_post`   | Violations Type            | `words=["stupid"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`                         | Violations is `list`                                         |
| `classify_post`   | Violation Format           | `words=["stupid"]`, `tokenized={'hashtags': [], 'urls': [], 'mentions': []}`                         | Violations formatted as "type: word"                         |

#### Test Objective: Verify violation precedence rules where hate speech has highest priority, followed by spam, then offensive language.

| **Method**        | **Stage**              | **Input Values**                                                                              | **Expected Result**                                          |
|-------------------|------------------------|-----------------------------------------------------------------------------------------------|--------------------------------------------------------------|
| `classify_post`   | Hate > Spam            | `words=["stupid", "buy", "free"]`, `tokenized={'hashtags': [], 'urls': []}`                  | `('violation', [contains 'hate_speech'])`                    |
| `classify_post`   | Hate > Offensive       | `words=["stupid", "damn"]`, `tokenized={'hashtags': [], 'urls': []}`                         | `('violation', [contains 'hate_speech'])`                    |
| `classify_post`   | Spam > Offensive       | `words=["buy", "damn"]`, `tokenized={'hashtags': [], 'urls': []}`                            | `('violation', [contains 'spam'])`                           |
| `classify_post`   | Only Offensive         | `words=["damn"]`, `tokenized={'hashtags': [], 'urls': []}`                                   | `('needs_review', [contains 'offensive'])`                   |
## Post Validator Module

### Scenarios

| **Name**                     | **File**                  | **Scenario**                                                                 |
|------------------------------|---------------------------|------------------------------------------------------------------------------|
| Basic Post Validation        | post_validator_test       | Validate that posts with basic enhancements are correctly parsed.            |
| Enhancement Recognition      | post_validator_test       | Verify detection of all enhancement formats (bold, italic, underline, etc.). |
| Formula Validation           | post_validator_test       | Ensure validator accepts and correctly parses LaTeX-style formulas.          |
| Mixed Enhancements Handling  | post_validator_test       | Validate posts that combine multiple enhancements in the same text.          |
| Invalid Structure Detection  | post_validator_test       | Validate rejection of malformed or unbalanced enhancement syntax.            |
| Nested Enhancements Handling | post_validator_test       | Verify validator can process nested structures correctly.                    |
| Empty or Invalid Input       | post_validator_test       | Ensure validator handles empty or invalid text appropriately.                |
| Social Features Validation   | post_validator_test       | Verify mentions, hashtags, and links are correctly recognized.               |
| Emoticon Conversion          | post_validator_test       | Validate emoticon to emoji conversion functionality.                         |
| HTML Generation              | post_validator_test       | Verify HTML output is correctly generated from parsed models.                |
| Enhancement Suggestions      | post_validator_test       | Validate enhancement suggestion system provides correct information.         |
| Edge Cases                   | post_validator_test       | Test handling of very long text, special characters, and unicode.            |

---

### Use Cases

#### Test Objective: Verify that the validator correctly processes basic enhancements.

| **Method**              | **Stage**                | **Input Values**                                      | **Expected Result**       |
|-------------------------|--------------------------|-------------------------------------------------------|----------------------------|
| `validate_post`         | Basic Validation         | `"Hello *world* -italic- _underline_"`                | `True`                    |
| `validate_post`         | Basic Validation         | `"Check out *bold text* and -italic text-"`           | `True`                    |
| `validate_post`         | Basic Validation         | `"Mix of *bold* -italic- and _underline_ in post"`    | `True`                    |

---

#### Test Objective: Verify that the validator recognizes all enhancement formats.

| **Method**              | **Stage**               | **Input Values**                                                    | **Expected Result**       |
|-------------------------|-------------------------|---------------------------------------------------------------------|----------------------------|
| `validate_post`         | Enhancement Recognition | `"Text with multiple enhancements *bold* -italic- _underline_"`     | `True`                    |
| `validate_post`         | Enhancement Recognition | `"All enhancements: *b* -i- _u_ ~ud~ //s// =h= \`c\` ^up^ +sh+ \|sb\|"` | `True`                    |
| `validate_post`         | Enhancement Recognition | `"*unclosed bold"`                                                  | `False`                   |

---

#### Test Objective: Verify that LaTeX-style formulas are properly validated.

| **Method**              | **Stage**                | **Input Values**                   | **Expected Result**       |
|-------------------------|--------------------------|------------------------------------|----------------------------|
| `validate_post`         | Formula Validation       | `"Simple formula $E=mc^2$"`        | `True`                    |
| `validate_post`         | Formula Validation       | `"Complex $A_1 + B_2 = n^2$"`      | `True`                    |
| `validate_post`         | Formula Validation       | `"Incorrect $E=mc^2"`              | `False`                   |
| `validate_post`         | Formula Validation       | `"Empty formula $$"`               | `False`                   |

---

#### Test Objective: Verify validator handles mixed and combined enhancements.

| **Method**              | **Stage**               | **Input Values**                                 | **Expected Result**       |
|-------------------------|-------------------------|--------------------------------------------------|----------------------------|
| `validate_post`         | Mixed Enhancements      | `"Text with *bold* and -italic- together"`       | `True`                    |
| `validate_post`         | Mixed Enhancements      | `"Multiple *one* -two- _three_ =four="`          | `True`                    |
| `validate_post`         | Combined Enhancements   | `"*bold* then -italic- then _underline_"`        | `True`                    |

---

#### Test Objective: Verify validator handles nested structures correctly.

| **Method**              | **Stage**               | **Input Values**                          | **Expected Result**       |
|-------------------------|-------------------------|-------------------------------------------|----------------------------|
| `validate_post`         | Nested Enhancements     | `"*bold with -italic- inside*"`           | `True`                    |
| `validate_post`         | Nested Enhancements     | `"Complex *bold -italic _nested_ text-*"` | `True`                    |

---

#### Test Objective: Verify validator rejects malformed or incomplete structures.

| **Method**              | **Stage**              | **Input Values**                          | **Expected Result**       |
|-------------------------|------------------------|-------------------------------------------|----------------------------|
| `validate_post`         | Invalid Structure      | `"*unclosed enhancement"`                 | `False`                   |
| `validate_post`         | Invalid Structure      | `"missing opening delimiter-"`            | `False`                   |
| `validate_post`         | Invalid Structure      | `"multiple errors *bold -italic"`         | `False`                   |
| `validate_post`         | Invalid Structure      | `"nested -improper closing-"`             | `False`                   |

---

#### Test Objective: Verify that empty or invalid input is handled appropriately.

| **Method**              | **Stage**              | **Input Values**      | **Expected Result**       |
|-------------------------|------------------------|-----------------------|----------------------------|
| `validate_post`         | Empty Input            | `""`                  | `False`                   |
| `validate_post`         | Empty Input            | `"     "`             | `False`                   |

---

#### Test Objective: Verify social features (mentions, hashtags, links) are recognized.

| **Method**              | **Stage**              | **Input Values**                              | **Expected Result**       |
|-------------------------|------------------------|-----------------------------------------------|----------------------------|
| `validate_post`         | Social Features        | `"@@@@@"`                                     | `True`                    |
| `validate_post`         | Social Features        | `"########"`                                  | `True`                    |
| `validate_post`         | Social Features        | `"Hello @username how are you?"`              | `True`                    |
| `validate_post`         | Social Features        | `"Check #python and #coding"`                 | `True`                    |
| `validate_post`         | Social Features        | `"Visit https://example.com for more"`        | `True`                    |

---

#### Test Objective: Verify emoticon to emoji conversion works correctly.

| **Method**                      | **Stage**              | **Input Values**                | **Expected Result**           |
|---------------------------------|------------------------|---------------------------------|-------------------------------|
| `convert_emoticons_to_emoji`   | Emoticon Conversion    | `"Hello :) how are you?"`       | `"Hello 😊 how are you?"`     |
| `validate_post`                 | Emoticon Recognition   | `"Text with :) :D :( emoticons"`| `True`                        |

---

#### Test Objective: Verify HTML generation from validated posts.

| **Method**                  | **Stage**          | **Input Values**                      | **Expected Result**                           |
|-----------------------------|--------------------|------------------------------------|-----------------------------------------------|
| `generate_html_from_model`  | HTML Generation    | Valid post with `*bold*`           | HTML with `<strong>bold</strong>`             |
| `generate_html_from_model`  | HTML Generation    | Valid post with `$E=mc^2$`         | HTML with rendered formula                    |

---

#### Test Objective: Verify enhancement suggestions provide correct information.

| **Method**                      | **Stage**                   | **Input Values** | **Expected Result**                              |
|---------------------------------|-----------------------------|------------------|--------------------------------------------------|
| `get_enhancement_suggestions`   | Suggestions Count           | N/A              | Returns at least 10 suggestions                  |
| `get_enhancement_suggestions`   | Suggestions Structure       | N/A              | Each has 'type', 'description', 'syntax', 'example'|
| `get_enhancement_suggestions`   | LaTeX Inclusion             | N/A              | Includes math formula suggestions                |

---

#### Test Objective: Test handling of edge cases (long text, special characters, unicode).

| **Method**              | **Stage**              | **Input Values**                              | **Expected Result**       |
|-------------------------|------------------------|-----------------------------------------------|----------------------------|
| `validate_post`         | Long Text              | Text with 5000+ characters                    | `True` or `False` based on grammar |
| `validate_post`         | Special Characters     | `"Text with !@#$%^&*() symbols"`              | Handled appropriately     |
| `validate_post`         | Unicode Characters     | `"Text with emoji 😊 and unicode ñ á é"`      | `True`                    |

---

## Post Transformation and Action Suggestion Module
### Scenarios

Name| File | Scenario|
|:---|:---|:---|
|Censor a single word| moderation_test |Verify that an offensive word is replaced with *|
|Censor phrase| moderation_test |Verify that a known offensive phrase (multiple words) is correctly censored|
|Partial Word Match| moderation_test| Ensure that the FST does not censor non-offensive words that contain a censored word (e.g., "great" is not censored)|
|Warning Generation| moderation_test| Verify that the system generates a moderation warning when an offensive content is detected when the user is publishing and send a warning notification|
|Insensivity to caps| moderation_test| Test and verify that the FST censor offensive words even if is used capitalization methods to express an offensive word|

### Use Cases

#### **Test Objective:** Verify that the `transform_post_text` method censors a single offensive word by replacing it with ***

| Method| Stage| Input Values| Expected Result|
|:---:|:---:|:---:|:---:|
|transform_post_text| Censor a single word| "slimy" | "***"|
|transform_post_text| Censor a single word| "silly" | "***"|
|transform_post_text| Censor a single word| "dumb" | "***"|
|transform_post_text| Censor a single word| "fuck" | "***"|
|transform_post_text| Censor a single word| "stupid" | "***"|
|transform_post_text| Censor a single word| "bastard" | "***"|
|transform_post_text| Censor a single word| "bitch" | "***"|

#### **Test Objective:** Verify that `transform_post_text` method censor a known offensive phrase (multiple words)

| Method| Stage| Input Values| Expected Result|
|:---:|:---:|:---:|:---:|
|transform_post_text| Censor phrase| `"Fuck you"`| `"***"` |
|transform_post_text| Censor phrase| `"You are a jerk"`| `"***"`|
|transform_post_text| Censor phrase| `"Fck u"`| `"****"` |
|transform_post_text| Censor phrase| `"Son of a bitch "`|`"****"` |
|transform_post_text| Censor phrase| `"You are a complete fool"`| `"****"` |
|transform_post_text| Censor phrase| `"Stupid kid"`| `"****"` |

#### **Test Objective** Ensure that the `transform_post_text` method does not censor non-offensive words that contain a censored word (e.g., "great" is not censored)

| Method| Stage| Input Values| Expected Result|
|:---:|:---:|:---:|:---:|
|transform_post_text| Partial World Match| `"Hello bro what's going on"`| `"Hello bro what's going on"`(no changes) |
|transform_post_text| Partial World Match| `"You are a son of bitch"`| `"You are a ***"` |
|transform_post_text| Partial World Match| `"This jerk want me to buy it"`| `"*** want me to buy it"` |
|transform_post_text| Partial World Match| `"You are a complete fool"`| `"You are a  ****"` |
|transform_post_text| Partial World Match| `"Son of a bitch @Alguien"`| `"**** @Alguien"` |
|transform_post_text| Partial World Match| `"¡You are a complete fool!"`| `"¡You are a  ****!"` |
|transform_post_text| Partial World Match| `"When that mother fucker comes i gonna break his fucking head down"`| `"When **** comes i gonna break **** head down"` + Warning shown: `"Multiple offensive terms detected."`|

#### **Test Objective** Verify that the `generate_warning_message` method generates a moderation warning when an offensive content is detected when the user is publishing and send a warning notification

| Method| Stage| Input Values| Expected Censored Text | Expected Warning| 
|:---:|:---:|:---:|:---:|:--:|
|transform_post_text| Warning Generation| `"Hello bro what's going on"`| (none) | (none)|
|transform_post_text| Warning Generation| `"You are a son of bitch"`| `"You are a ***"` | Warning shown: `"Offensive language detected."` |
|transform_post_text| Warning Generation| `"This jerk want me to buy it"`| `"*** want me to buy it"` | Warning shown: `"Offensive language detected."`|
|transform_post_text| Warning Generation| `"You are a complete fool"`| `"You are a  ****"` | Warning shown: `"Offensive language detected."`|
|transform_post_text| Warning Generation| `"Son of a bitch @Alguien"`| `"**** @Alguien"` | Warning shown: `"Offensive language detected."`|
|transform_post_text| Warning Generation| `"¡You are a complete fool!"`| `"¡You are a  ****!"` | Warning shown: `"Offensive language detected."` |
|transform_post_text| Warning Generation| `"That stupid kid dont believe you"`| `"**** kid dont believe you"` | Warning shown: `"Offensive language detected."`|

#### **Test Objective** Test and verify that the `"transform_post_text"` censor offensive words even if are implemented capitalization methods to express an offensive word

| Method | Stage | Input Values| Expected Censored Text | Expected Warning |
|:--:|:--:|:--:|:--:|:--:|
| `transform_post_text` | Case Insensitivity | "You are S-TUP.ID" | "You are ****" | Warning shown: `"Offensive language detected."` |
| `transform_post_text` | Case Insensitivity | "That BITCH is crazy"  | "That *** is crazy"  | Warning shown: `"Offensive language detected."` |
| `transform_post_text` | Case Insensitivity | "Don’t be a JERK"  | "Don’t be a ***" | Warning shown: `"Offensive language detected."` |
| `transform_post_text` | Case Insensitivity | "What a F*Ck!nG mess"  | "What a **** mess" | Warning shown: `"Offensive language detected."` |
| `transform_post_text` | Case Insensitivity | "He’s such a BaSTarD!" | "He’s such a ***!" | Warning shown: `"Offensive language detected."` |
| `transform_post_text` | Case Insensitivity | "OMG this is SiLlY"  | "OMG this is ***"| Warning shown: `"Offensive language detected."` |

## Controller Module

### Scenarios

| **Name**                      | **File**                | **Scenario**                                                                        |
|-------------------------------|-------------------------|-------------------------------------------------------------------------------------|
| Single Post Processing        | controller_test         | Process individual posts with tokenization and statistics calculation.             |
| Batch Post Processing         | controller_test         | Process multiple posts in batch with aggregated statistics.                        |
| Post Summary Generation       | controller_test         | Generate quick summaries of post content and features.                             |
| Post Moderation               | controller_test         | Moderate posts using DFA-based classification system.                              |
| Batch Moderation              | controller_test         | Moderate multiple posts with category aggregation.                                 |
| Post Transformation           | controller_test         | Transform posts by censoring offensive content with FST.                           |
| Post Validation & Visualization| controller_test        | Validate post structure with CFG and generate HTML previews.                       |
| Complete Pipeline Execution   | controller_test         | Execute full pipeline: preprocess → moderate → transform → validate → visualize.  |
| Error Handling                | controller_test         | Verify proper error handling for invalid inputs across all functions.             |
| Data Flow Validation          | controller_test         | Ensure data flows correctly between pipeline stages.                               |

### Use Cases

#### Test Objective: Verify that `process_single_post` correctly processes individual posts with tokenization and statistics.

| **Method**              | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|-------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `process_single_post`   | Valid Processing         | `"Hello @user check #python"`                 | `{'success': True, 'data': {...}, 'error': None}`           |
| `process_single_post`   | Empty Input              | `""`                                          | `{'success': False, 'error': '...', 'data': None}`          |
| `process_single_post`   | None Input               | `None`                                        | `{'success': False, 'error': '...', 'data': None}`          |
| `process_single_post`   | Non-String Input         | `123`                                         | `{'success': False, 'error': '...', 'data': None}`          |
| `process_single_post`   | All Elements             | `"Hey @john! Check #python at https://python.org 🚀"` | Data contains mentions, hashtags, URLs, emojis      |
| `process_single_post`   | Stats Calculation        | `"Hello @user #tag"`                          | Stats show mention_count=1, hashtag_count=1                 |

#### Test Objective: Verify that `process_multiple_posts` handles batch processing with aggregated statistics.

| **Method**                | **Stage**                | **Input Values**                                      | **Expected Result**                                          |
|---------------------------|--------------------------|-------------------------------------------------------|--------------------------------------------------------------|
| `process_multiple_posts`  | Batch Success            | `["Hello @user1", "Check #python", "Visit https://example.com"]` | `total_posts=3, successful=3, failed=0`     |
| `process_multiple_posts`  | Empty List               | `[]`                                                  | `{'success': False, 'error': '...'}`                        |
| `process_multiple_posts`  | None Input               | `None`                                                | `{'success': False, 'error': '...'}`                        |
| `process_multiple_posts`  | Mixed Valid/Invalid      | `["Valid post @user", "", "Another valid #tag"]`      | `successful=2, failed=1`                                    |
| `process_multiple_posts`  | Batch Stats              | `["Hello @user1 #tag1", "Hi @user2 #tag2 https://example.com"]` | Batch stats show total_mentions=2, total_hashtags=2 |

#### Test Objective: Verify that `get_post_summary` generates accurate quick summaries of post content.

| **Method**          | **Stage**                | **Input Values**                                      | **Expected Result**                                          |
|---------------------|--------------------------|-------------------------------------------------------|--------------------------------------------------------------|
| `get_post_summary`  | Valid Summary            | `"Hello @user #tag https://example.com 😊"`          | `{'valid': True, 'summary': {...}}`                         |
| `get_post_summary`  | Empty Input              | `""`                                                  | `{'valid': False, 'error': '...'}`                          |
| `get_post_summary`  | Plain Text               | `"Just plain text"`                                   | Summary shows all has_* flags as False                      |

#### Test Objective: Verify that `moderate_post` correctly classifies posts using DFA-based moderation.

| **Method**        | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|-------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `moderate_post`   | Safe Post                | `"Hello world, nice day!"`                    | `category='safe', violations=[]`                            |
| `moderate_post`   | Violation Post           | `"You are stupid and idiot"`                  | `category='violation', len(violations) > 0`                 |
| `moderate_post`   | Needs Review             | `"This really sucks badly"`                   | `category='needs_review', len(violations) > 0`              |
| `moderate_post`   | Empty Input              | `""`                                          | `{'success': False, 'error': '...'}`                        |

#### Test Objective: Verify that `moderate_multiple_posts` handles batch moderation with category aggregation.

| **Method**                | **Stage**                | **Input Values**                                      | **Expected Result**                                          |
|---------------------------|--------------------------|-------------------------------------------------------|--------------------------------------------------------------|
| `moderate_multiple_posts` | Batch Moderation         | `["Hello world", "You are stupid", "This sucks"]`     | `total_posts=3, summary with category counts`               |
| `moderate_multiple_posts` | Empty List               | `[]`                                                  | `{'success': False, 'error': '...'}`                        |

#### Test Objective: Verify that `transform_post` censors offensive content and provides warnings.

| **Method**        | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|-------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `transform_post`  | Safe Post                | `"Hello world, nice day!"`                    | `category='safe', requires_moderation=False`                |
| `transform_post`  | Offensive Post           | `"You are stupid"`                            | `transformed_text contains '***', len(replacements) > 0`    |
| `transform_post`  | With Warning             | `"You are stupid idiot"`                      | `warning is not None, len(suggested_actions) > 0`           |
| `transform_post`  | Empty Input              | `""`                                          | `{'success': False, 'error': '...'}`                        |

#### Test Objective: Verify that `validate_and_visualize_post` validates structure and generates HTML.

| **Method**                    | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|-------------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `validate_and_visualize_post` | Valid Post               | `"Hello @user check #python"`                 | `valid=True, html_preview is not None`                      |
| `validate_and_visualize_post` | With Transformed Text    | `text="Hello stupid world", display_text="Hello *** world"` | HTML preview contains '***'                  |
| `validate_and_visualize_post` | Empty Input              | `""`                                          | `{'success': False, 'error': '...'}`                        |
| `validate_and_visualize_post` | Enhancement Suggestions  | `"Hello world"`                               | `len(enhancements) > 0`                                     |

#### Test Objective: Verify that `process_complete_pipeline` executes all stages correctly.

| **Method**                  | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|-----------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `process_complete_pipeline` | Safe Post                | `"Hello @user check #python"`                 | All stages present: preprocessing, moderation, transformation, visualization |
| `process_complete_pipeline` | Offensive Post           | `"You are stupid"`                            | `moderation.category='violation', transformation contains '***'` |
| `process_complete_pipeline` | Empty Input              | `""`                                          | `{'success': False, 'error': '...'}`                        |
| `process_complete_pipeline` | Data Flow                | `"Hello @user this sucks #tag"`               | Data flows correctly through all pipeline stages            |

---

## Helpers/Utilities Module

### Scenarios

| **Name**                      | **File**                | **Scenario**                                                                        |
|-------------------------------|-------------------------|-------------------------------------------------------------------------------------|
| Text Input Validation         | helpers_test            | Validate that text inputs are non-empty strings.                                   |
| List Input Validation         | helpers_test            | Validate that list inputs are non-empty lists.                                     |
| Post Content Validation       | helpers_test            | Validate post content for emptiness, type, and length constraints.                 |
| Spam Pattern Detection        | helpers_test            | Detect spam patterns based on excessive hashtags and URLs.                         |
| Timestamp Generation          | helpers_test            | Generate ISO format timestamps for tracking.                                       |
| Statistics Calculation        | helpers_test            | Calculate statistics for individual posts (counts of elements).                    |
| Batch Statistics Calculation  | helpers_test            | Calculate aggregated statistics for multiple posts.                                |
| Post Summary Generation       | helpers_test            | Generate quick summaries indicating presence of various elements.                  |
| Text Preparation              | helpers_test            | Prepare text for moderation by converting to word list.                            |
| Boundary Testing              | helpers_test            | Test validation at exact boundaries (max length, max hashtags, max URLs).          |

### Use Cases

#### Test Objective: Verify that `validate_text_input` correctly validates text inputs.

| **Method**              | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|-------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `validate_text_input`   | Valid Text               | `"Hello world"`                               | `(True, None)`                                              |
| `validate_text_input`   | Empty String             | `""`                                          | `(False, 'Invalid input: text must be a non-empty string')` |
| `validate_text_input`   | None Input               | `None`                                        | `(False, '...')`                                            |
| `validate_text_input`   | Non-String               | `123`                                         | `(False, '...')`                                            |
| `validate_text_input`   | List Input               | `["hello"]`                                   | `(False, '...')`                                            |

#### Test Objective: Verify that `validate_list_input` correctly validates list inputs.

| **Method**              | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|-------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `validate_list_input`   | Valid List               | `["item1", "item2"]`                          | `(True, None)`                                              |
| `validate_list_input`   | Empty List               | `[]`                                          | `(False, 'Invalid input: posts must be a non-empty list')`  |
| `validate_list_input`   | None Input               | `None`                                        | `(False, '...')`                                            |
| `validate_list_input`   | Non-List                 | `"not a list"`                                | `(False, '...')`                                            |

#### Test Objective: Verify that `validate_post_content` validates post content comprehensively.

| **Method**                | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|---------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `validate_post_content`   | Valid Content            | `"Hello world"`                               | `(True, None)`                                              |
| `validate_post_content`   | Empty Content            | `""`                                          | `(False, 'Post text cannot be empty')`                      |
| `validate_post_content`   | Whitespace Only          | `"   "`                                       | `(False, 'Post text cannot be only whitespace')`            |
| `validate_post_content`   | Non-String               | `123`                                         | `(False, 'Post text must be a string')`                     |
| `validate_post_content`   | Too Long                 | `"a" * (MAX_POST_LENGTH + 1)`                 | `(False, 'Post text too long ...')`                         |
| `validate_post_content`   | Max Length Boundary      | `"a" * MAX_POST_LENGTH`                       | `(True, None)`                                              |

#### Test Objective: Verify that `check_spam_patterns` detects spam based on excessive elements.

| **Method**              | **Stage**                | **Input Values**                                      | **Expected Result**                                          |
|-------------------------|--------------------------|-------------------------------------------------------|--------------------------------------------------------------|
| `check_spam_patterns`   | No Spam                  | `{'hashtags': ['#python', '#coding'], 'urls': ['https://example.com']}` | `False`                                     |
| `check_spam_patterns`   | Excessive Hashtags       | `{'hashtags': [f'#tag{i}' for i in range(MAX_HASHTAGS + 1)], 'urls': []}` | `True`                                    |
| `check_spam_patterns`   | Excessive URLs           | `{'hashtags': [], 'urls': [f'https://site{i}.com' for i in range(MAX_URLS + 1)]}` | `True`                            |
| `check_spam_patterns`   | Hashtag Boundary         | `{'hashtags': [f'#tag{i}' for i in range(MAX_HASHTAGS)], 'urls': []}` | `False`                                       |
| `check_spam_patterns`   | URL Boundary             | `{'hashtags': [], 'urls': [f'https://site{i}.com' for i in range(MAX_URLS)]}` | `False`                                |

#### Test Objective: Verify that `get_timestamp` generates valid ISO format timestamps.

| **Method**          | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|---------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `get_timestamp`     | Format Validation        | N/A                                           | Returns string containing 'T' (ISO format)                  |
| `get_timestamp`     | Uniqueness               | N/A                                           | Consecutive calls return different timestamps               |

#### Test Objective: Verify that `calculate_stats` correctly calculates post statistics.

| **Method**          | **Stage**                | **Input Values**                                      | **Expected Result**                                          |
|---------------------|--------------------------|-------------------------------------------------------|--------------------------------------------------------------|
| `calculate_stats`   | All Elements             | Tokenized data with mentions, hashtags, URLs, emojis  | Correct counts for all element types                        |
| `calculate_stats`   | Empty Elements           | Tokenized data with empty lists                       | All counts are 0                                            |

#### Test Objective: Verify that `calculate_batch_stats` aggregates statistics correctly.

| **Method**                | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|---------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `calculate_batch_stats`   | Multiple Results         | List of successful results with data          | Correct aggregated totals and averages                      |
| `calculate_batch_stats`   | Empty Results            | List with no successful results               | All totals are 0, avg_post_length is 0                      |
| `calculate_batch_stats`   | Mixed Results            | List with both successful and failed results  | Only successful results counted                             |

#### Test Objective: Verify that `get_post_summary` generates accurate summaries.

| **Method**          | **Stage**                | **Input Values**                                      | **Expected Result**                                          |
|---------------------|--------------------------|-------------------------------------------------------|--------------------------------------------------------------|
| `get_post_summary`  | All Elements             | `"Hello @user check #python at https://example.com 😊"` | All has_* flags are True                                  |
| `get_post_summary`  | Plain Text               | `"Just plain text"`                                   | All has_* flags are False                                   |
| `get_post_summary`  | Partial Elements         | `"Hello @user and #tag"`                              | has_mentions and has_hashtags are True, others False        |

#### Test Objective: Verify that `prepare_text_for_moderation` prepares text correctly.

| **Method**                      | **Stage**                | **Input Values**                              | **Expected Result**                                          |
|---------------------------------|--------------------------|-----------------------------------------------|--------------------------------------------------------------|
| `prepare_text_for_moderation`   | Normal Text              | `"Hello World Test"`                          | Returns list of words                                       |
| `prepare_text_for_moderation`   | Empty Text               | `""`                                          | Returns empty list                                          |
\`\`\`






