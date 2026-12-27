# Post Grammar & Visualization Module Diagrams

## 1. Module Architecture Diagram

```
┌──────────────────────────────────────────────────────────────────────────┐
│                     Post Grammar & Visualization Module                   │
├──────────────────────────────────────────────────────────────────────────┤
│                                                                          │
│  ┌──────────────────────────────────────────────────────────────────┐    │
│  │                        Controller Layer                          │    │
│  │                 (post_pipeline_controller.py)                     │    │
│  │                                                                  │    │
│  │  ┌──────────────────┐  ┌────────────────────┐  ┌──────────────┐   │    │
│  │  │process_single_    │  │moderate_post()     │  │transform_    │   │    │
│  │  │post()             │  │                   │  │post()        │   │    │
│  │  └──────────────────┘  └────────────────────┘  └──────────────┘   │    │
│  │          │                          │                │             │    │
│  │          ▼                          ▼                ▼             │    │
│  │  ┌──────────────────────────┐  ┌────────────────────┐  ┌────────┐  │    │
│  │  │validate_and_visualize_   │  │process_complete_   │  │get_    │  │    │
│  │  │post()                    │  │pipeline()          │  │summary│  │    │
│  │  └──────────────────────────┘  └────────────────────┘  └────────┘  │    │
│  └──────────────────────────────────────────────────────────────────┘    │
│                                   │                                       │
│                                   ▼                                       │
│  ┌──────────────────────────────────────────────────────────────────┐    │
│  │                       Model Layer                                │    │
│  │               (post_validator.py)                                │    │
│  │                                                                  │    │
│  │  ┌──────────────────┐  ┌──────────────────────┐  ┌────────────┐  │    │
│  │  │validate_post()    │  │generate_html_from_  │  │generate_   │  │    │
│  │  │                   │  │model()              │  │full_html() │  │    │
│  │  └──────────────────┘  └──────────────────────┘  └────────────┘  │    │
│  │           │                         │                │            │    │
│  │           ▼                         ▼                ▼            │    │
│  │  ┌────────────────────┐  ┌────────────────────┐  ┌────────────┐  │    │
│  │  │convert_emoticons_  │  │convert_upside_     │  │parse_latex│  │    │
│  │  │to_emoji()          │  │down()              │  │_simple()   │  │    │
│  │  └────────────────────┘  └────────────────────┘  └────────────┘  │    │
│  └──────────────────────────────────────────────────────────────────┘    │
│                                   │                                       │
│                                   ▼                                       │
│  ┌──────────────────────────────────────────────────────────────────┐    │
│  │                      Utility Layer (helpers)                     │    │
│  │                     (src/util/helpers.py)                        │    │
│  │  ┌──────────────────────────┐  ┌──────────────────────────────┐  │    │
│  │  │validate_text_input()     │  │calculate_stats(), get_       │  │    │
│  │  │validate_list_input()     │  │timestamp(), format_data()    │  │    │
│  │  └──────────────────────────┘  └──────────────────────────────┘  │    │
│  └──────────────────────────────────────────────────────────────────┘    │
└──────────────────────────────────────────────────────────────────────────┘
```

---

## 2. UML Structure Diagram

```
             ┌────────────────────────────┐
             │  post_pipeline_controller  │
             │                            │
             │ + process_single_post()    │
             │ + moderate_post()          │
             │ + transform_post()         │
             │ + validate_and_visualize_  │
             │   post()                   │
             │ + process_complete_        │
             │   pipeline()               │
             └───────────┬────────────────┘
                         │ uses
                         ▼
             ┌────────────────────────────┐
             │      post_validator        │
             │                            │
             │ + validate_post()          │
             │ + generate_html_from_model()│
             │ + generate_full_html()     │
             │ + get_enhancement_         │
             │   suggestions()            │
             └───────────┬────────────────┘
                         │ uses
                         ▼
             ┌────────────────────────────┐
             │        util.helpers        │
             │                            │
             │ + validate_text_input()    │
             │ + get_timestamp()          │
             │ + calculate_stats()        │
             │ + format_results()         │
             └───────────┬────────────────┘
                         │ uses
                         ▼
             ┌────────────────────────────┐
             │       textx.grammar        │
             │                            │
             │ Grammar: post_grammar.tx   │
             │ Rules: Mention, Hashtag,   │
             │ Link, Enhancement, Emoji,  │
             │ Text, TextEmoticon, etc.   │
             └────────────────────────────┘
```

---

## 3. Data Flow Diagram

```
┌───────────────┐
│ Input Post    │
│ "Check this   │
│ out @user :)  │
│ =awesome="    │
└──────┬────────┘
       ▼
┌─────────────────────┐
│ validate_post()     │
│ Load CFG from       │
│ post_grammar.tx     │
│ Parse into model    │
│ via TextX           │
└──────┬──────────────┘
       ▼
┌────────────────────────┐
│ generate_html_from_     │
│ model()                 │
│ Convert parts to HTML   │
│ <a>, <strong>, <mark>,  │
│ <em>, <span>, etc.      │
└──────┬─────────────────┘
       ▼
┌────────────────────────┐
│ convert_emoticons_      │
│ to_emoji()              │
│ Replace :) → 😊         │
└──────┬─────────────────┘
       ▼
┌────────────────────────┐
│ convert_upside_down()   │
│ Replace chars           │
│ a→ɐ, b→q, etc.          │
└──────┬─────────────────┘
       ▼
┌────────────────────────┐
│ parse_latex_simple()    │
│ Replace $H_2O$ → H₂O    │
│ Replace $x^2$ → x²      │
└──────┬─────────────────┘
       ▼
┌────────────────────────┐
│ generate_full_html()    │
│ Combine HTML into       │
│ styled preview page     │
│ with CSS styling        │
└──────┬─────────────────┘
       ▼
┌────────────────────────┐
│ Final Output:           │
│ HTML preview with        │
│ emojis, formatting,      │
│ and structure validation │
└──────────────────────────┘
```

---

## 4. Functional Flow Sequence

```
Step 1: User calls validate_and_visualize_post("=Great work= @maria :)")
            │
            ▼
Step 2: Load metamodel from post_grammar.tx using TextX
        └─ Parse post into model.parts
            │
            ▼
Step 3: Convert parsed model into HTML
        ├─ Mention → <a class="mention">@maria</a>
        ├─ Highlight → <mark>Great work</mark>
        ├─ Emoticon → 😊
            │
            ▼
Step 4: Replace LaTeX-like syntax in formulas
        └─ $E = mc^2$ → E = mc²
            │
            ▼
Step 5: Generate full HTML page
        ├─ Add CSS styles
        ├─ Create <body><div class="post-preview">...</div></body>
            │
            ▼
Step 6: Return structured result
        └─ { 
             valid: True,
             html_preview: "...",
             enhancements: [...],
             full_html_page: "..."
           }
```

---

## 5. Enhancement Examples

| Enhancement       | Syntax       | Example Input   | Output             |   |     |   |     |
| ----------------- | ------------ | --------------- | ------------------ | - | --- | - | --- |
| **Italic**        | `-text-`     | `-hello-`       | *hello*            |   |     |   |     |
| **Bold**          | `*text*`     | `*strong*`      | **strong**         |   |     |   |     |
| **Underline**     | `_text_`     | `_important_`   | <u>important</u>   |   |     |   |     |
| **Highlight**     | `=text=`     | `=focus=`       | <mark>focus</mark> |   |     |   |     |
| **Strikethrough** | `//text//`   | `//wrong//`     | <s>wrong</s>       |   |     |   |     |
| **Code**          | `` `text` `` | `` `print()` `` | `print()`          |   |     |   |     |
| **Quote**         | `"text"`     | `"wise words"`  | “wise words”       |   |     |   |     |
| **UpsideDown**    | `~text~`     | `~hello~`       | ʍǝlʍollǝɥ          |   |     |   |     |
| **Formula**       | `$H_2O$`     | `$H_2O$`        | H₂O                |   |     |   |     |
| **Subscript**     | `            | text            | `                  | ` | low | ` | ₗₒₜ |
| **Shadow**        | `+text+`     | `+cool+`        | text with shadow   |   |     |   |     |
| **Uppercase**     | `^text^`     | `^big^`         | BIG                |   |     |   |     |

---