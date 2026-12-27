# Social Media Content Moderator 🛡️

Automated content moderation system using Formal Language Theory (DFA, FST, CFG, Regex).

## Team Members

- **Juan José Gordillo** - [@juanjgc0609](https://github.com/juanjgc0609)
- **Anderson Olave** - [@OI22A](https://github.com/OI22A)
- **Santiago Gómez** - [@SantiagoGomez719](https://github.com/SantiagoGomez719)

## Course Information

- **Course**: Discrete Structures III
- **Institution**: ICESI University
- **Semester**: 4th Semester
- **Project Deadline**: September 26th, 2024

## Project Overview

This project implements a complete content moderation pipeline for social media posts using formal language theory. The system processes text through multiple stages: preprocessing with regular expressions, classification with deterministic finite automata, transformation with finite state transducers, and validation with context-free grammars.

### Key Features

- **Text Preprocessing**: Extract mentions, hashtags, URLs, and emojis using regular expressions
- **Content Moderation**: Classify posts as safe, needs review, or violation using DFA-based pattern matching
- **Content Transformation**: Censor offensive words using finite state transducers
- **Structure Validation**: Validate post structure and enhancements using context-free grammars
- **HTML Visualization**: Generate rich HTML previews of processed posts
- **Batch Processing**: Handle multiple posts efficiently with aggregated statistics

## Quick Start

### Installation

Requires Python 3.10 or newer. Run every command from the repository root.

```bash
python -m venv .venv
source .venv/bin/activate        # Windows: .venv\Scripts\activate
pip install -r src/requirements.txt   # or: make install
```

### Running the Application

```bash
# Start Streamlit web interface
make run

# Or directly
python -m streamlit run src/ui/main.py
```

The application will open automatically in your browser at `http://localhost:8501`

### Running Tests

```bash
# Run all tests
make test

# Or directly
python -m pytest test -v

# Run with coverage report
make test-coverage
```

## User Guide

### 1. Using the Web Interface

Once the application is running:

1. **Select a Mode** (left sidebar):
   - **Complete Pipeline**: Full analysis with all stages
   - **Preprocessing Only**: Extract mentions, hashtags, URLs, emojis
   - **Moderation Only**: Classify content safety
   - **Validation Only**: Check post structure

2. **Enter Your Post**: Type or paste text in the input area

3. **Click "Analyze"**: Process the post

4. **View Results**: See extracted data, moderation category, transformations, and HTML preview

### 2. Example Posts to Try

**Safe Post:**
```
Hello @user! Check out #Python at https://python.org 😊
```

**Post with Formatting:**
```
Learn *Python* programming with -easy- tutorials!
Formula: $x^2 + y^2 = z^2$
```

**Post Requiring Review:**
```
This movie really sucks, what a waste of time
```

**Post with Violations:**
```
You are stupid and idiot
```

### 3. Understanding Results

#### Preprocessing Results
- Counts of mentions (@user), hashtags (#tag), URLs, and emojis
- Extracted and normalized text

#### Moderation Categories
- 🟢 **Safe**: No violations detected
- 🟡 **Needs Review**: Contains offensive language
- 🔴 **Violation**: Contains hate speech or spam (two or more distinct spam words, or too many hashtags or links)

#### Transformation Results
- Original vs transformed (censored) text
- List of replaced offensive words
- Suggested moderation actions

#### Validation & Preview
- HTML preview of formatted post (all user text is HTML-escaped, so a post cannot inject markup)
- Available enhancement options (bold, italic, underline, LaTeX formulas)

## Development

### Code Quality

```bash
# Format code
make format

# Check linting
make lint

# Run all quality checks
make check
```

### Testing

```bash
# Run tests in watch mode
make test-watch

# Clean temporary files
make clean
```

### Full Pipeline

```bash
# Install, format, lint, and test everything
make all
```

## Project Structure

```
social-content-moderator/
├── src/
│   ├── model/
│   │   ├── preprocessing.py           # Regular expressions for text extraction
│   │   ├── content_moderator.py       # DFA-based content classification
│   │   ├── post_transformation.py     # FST for content censoring
│   │   ├── post_validator.py          # CFG for structure validation
│   │   └── post_grammar.tx            # TextX grammar definition
│   ├── controller/
│   │   └── controller.py              # Orchestration and pipeline logic
│   ├── util/
│   │   ├── helpers.py                 # Validation and utility functions
│   │   └── words.py                   # Moderation word lists
│   ├── ui/
│   │   └── main.py                    # Streamlit web interface
│   └── requirements.txt               # Project dependencies
├── test/
│   ├── model/
│   │   ├── preprocessing_test.py      # Preprocessing tests
│   │   ├── content_moderator_test.py  # Moderation tests
│   │   ├── post_transformation_test.py # Transformation tests
│   │   ├── post_validator_test.py     # Validation tests
│   │   └── post_validator_security_test.py # HTML escaping of the preview
│   ├── controller/
│   │   └── controller_test.py         # Controller tests
│   └── util/
│       └── helpers_test.py            # Helpers tests
├── docs/
│   └── tests.md                       # Comprehensive test documentation
├── Makefile                           # Development commands
└── README.md                          # This file
```

## Technical Details

### Formal Language Theory Components

1. **Regular Expressions**: Text tokenization and pattern extraction
2. **DFA (Deterministic Finite Automaton)**: Content classification
3. **FST (Finite State Transducer)**: Text transformation and censoring
4. **CFG (Context-Free Grammar)**: Structure validation using TextX

### Dependencies

- `pyformlang`: Finite automata and formal languages
- `textx`: Context-free grammar framework
- `streamlit`: Web interface
- `emoji`: Emoji processing
- `pytest`: Testing framework

## License

This project is developed for academic purposes as part of the Discrete Structures III course at ICESI University.

## Contact

For questions or issues, please contact any of the team members listed above.