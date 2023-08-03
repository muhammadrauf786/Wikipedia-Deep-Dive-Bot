# Wikipedia Deep Dive Bot

An Academic Research bot that recursively crawls Wikipedia to build a knowledge graph around a starting topic, using an LLM to evaluate link relevance and synthesize the findings into a cohesive Markdown document.

## Features
- **Recursive Crawling:** Uses `wikipedia-api` to safely traverse internal links up to a specified depth.
- **AI Relevance Filtering:** Evaluates internal links dynamically to prune mundane topics and follow interesting tangents.
- **Document Assembly:** Synthesizes the scraped knowledge from multiple pages into a multi-chapter Markdown essay.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.document_compiler --topic "Apollo 11" --depth 1
```

> **Note:** Set `--depth 2` or higher carefully, as it will branch out exponentially and consume more API tokens.
