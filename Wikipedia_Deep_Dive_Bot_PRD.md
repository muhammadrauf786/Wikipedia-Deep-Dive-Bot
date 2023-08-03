# Product Requirements Document (PRD)

**Project Title:** Wikipedia Deep Dive Bot
**Category:** Python - Advanced Scrapers & Automation
**Target Audience:** Researchers, Writers, Students.

## 1. Executive Summary & Objective
A research rabbit hole automator. The user provides a starting topic (e.g., "Apollo 11"). The "Wikipedia Deep Dive Bot" scrapes the main page, identifies the 5 most interesting internal Wiki links, visits them, and recursively builds a graph of knowledge. Finally, it uses an LLM to output a cohesive, multi-chapter research document.

## 2. Core Features & Capabilities
- **Recursive Scraping:** Uses the official `wikipedia-api` library to safely traverse internal links up to a depth of 2.
- **Relevance Filtering:** The AI filters out mundane links (like "United States") and follows highly specific tangential links (like "Saturn V" or "Lunar Module").
- **Document Assembly:** Compiles the scraped knowledge from multiple pages into a single, cohesive Markdown essay.

## 3. Technical Specifications & Architecture
- **Language:** Python 3.9+
- **Paradigm:** Recursive Web Crawling.
- **Dependencies:** `wikipedia-api`, `networkx`, `openai`, `python-dotenv`.

### 3.1 Required Directory Structure
```text
Wikipedia_Deep_Dive_Bot/
├── Wikipedia_Deep_Dive_Bot_PRD.md
├── README.md
├── requirements.txt
├── .gitignore
├── LICENSE
├── src/
│   ├── __init__.py
│   ├── wiki_crawler.py
│   ├── link_evaluator.py
│   └── document_compiler.py
└── tests/
    ├── __init__.py
    └── test_wiki.py
```

## 4. Organic Git & Anti-Bot Strategy
- **README Style:** "Academic Research" style.
- **Commit Strategy (Backdating Script):**
  - **Commit 1:** Message: `Setup Wikipedia Deep Dive Bot`.
  - **Commit 2:** Message: `Add recursive crawler using Wikipedia API`.
  - **Commit 3:** Message: `Add LLM document synthesis and markdown export`.

## 5. Security & Edge Cases
- **Infinite Loops:** Wikipedia is highly interconnected. The crawler MUST maintain a `visited = set()` to prevent infinite loops and must strictly enforce `MAX_DEPTH=2` to prevent memory exhaustion and excessive API calls.
