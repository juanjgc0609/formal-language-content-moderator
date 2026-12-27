# System Diagrams and Visual Architecture

## Project: Social Media Content Moderator

---

## 1. Overall System Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                        Social Media Content Moderator                       │
└─────────────────────────────────────────────────────────────────────────────┘

┌─────────────┐    ┌──────────────┐    ┌──────────────┐    ┌─────────────────┐
│   Raw Post  │───▶│ Preprocessing│───▶│Content       │───▶│Post Validation  │
│   Input     │    │  (Regex)     │    │Moderation    │    │& Enhancement    │
│             │    │              │    │   (DFA)      │    │    (CFG)        │
└─────────────┘    └──────────────┘    └──────────────┘    └─────────────────┘
                           │                    │                     │
                           ▼                    ▼                     ▼
                   ┌──────────────┐    ┌──────────────┐    ┌─────────────────┐
                   │  Tokenized   │    │Classification│    │  Enhanced Post  │
                   │    Data      │    │   Result     │    │   + Preview     │
                   └──────────────┘    └──────────────┘    └─────────────────┘
                                              │                     ▲
                                              ▼                     │
                                      ┌──────────────┐              │
                                      │Content       │──────────────┘
                                      │Transformation│
                                      │    (FST)     │
                                      └──────────────┘
```