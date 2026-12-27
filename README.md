# Wikipedia Deep Dive Bot: Recursive Wikipedia Crawler Sketch

A Python sketch: start from one Wikipedia topic, follow a few internal links recursively, ask a language model which tangents look interesting, and write a Markdown research document.

Write-up with honest limits: https://muhammadrauf.com/wikipedia-deep-dive-bot-research-tool/

## Honest scope first

This is a guided exploration sketch, not research evidence yet. The rabbit hole instinct and three module shape are useful. Full evidence, fair link judgement, validated choices, a delivered graph, and citations need building.

- Only each page summary is stored. Full text, sections, tables, references, revision date, and page address never reach the knowledge base, so the essay synthesises introductions and invents connective tissue.
- Disambiguation pages are not handled. Redirects and capitalisation variants are not normalised, the visited set stores the requested title, and the same article can be crawled twice under two spellings.
- The link evaluator samples only the first thirty links in dictionary order. The most interesting tangent on a large article is usually invisible. The command line hardcodes two links per page, with no argument to change it.
- Depth defaults to one and no maximum is enforced, despite the original plan demanding a strict cap. Deep values branch exponentially with a model call per node and no budget or estimate. Negative depth produces an empty knowledge base and still saves a document.
- One evaluator function is dead broken code: it asks for a JSON list under a JSON object response format and returns nothing. The fixed version parses a links key, but returned titles are never checked against the real link list, deduplicated, or capped, so invented titles enter the crawl and graph.
- Without a key, or when the model call fails, the first links in dictionary order are followed, which are the mundane broad links the tool claims to prune. Nothing in the output admits the fallback ran.
- The directed graph is built in memory and then discarded by the command line. No export, image, or adjacency list is delivered. Edges are added before target pages are checked, so missing and invented titles look like relationships.
- The compiler sends every summary in one unbounded prompt to a hardcoded old model, with no token count, cost estimate, timeout, or retry. Page text is untrusted prompt input. No citations, source list, dates, or licence attribution are produced.
- Model failure text is written to the research file with a success message and success exit code. The output file name comes from the raw topic, so slashes write into other folders and existing documents are overwritten.
- Both model clients are constructed before the key check, so construction can raise before the labelled mock fallback runs. The mock truncates each summary to two hundred characters.
- No rate limiting, caching, or retry around Wikipedia requests, and the user agent is a generic bot name with no contact route.
- Tests only check initialisation and then pass without asserting anything. The test runner is not in requirements, and requirements are unpinned.
- The requirements document contains a backdating commit strategy. It was not followed: dates in the release and changelog are labelled honestly.

## What is in the code

- Crawler: recursive traversal with a visited set, summary storage, graph edges.
- Link evaluator: model picks interesting titles from the first thirty links, first links as fallback.
- Document compiler: one synthesis prompt, Markdown file output, labelled mock without a key.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Wikipedia-Deep-Dive-Bot.git
cd Wikipedia-Deep-Dive-Bot
pip install -r requirements.txt
python -m src.document_compiler --topic "Apollo 11" --depth 1
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Keep depth small until a page budget and cost estimate exist.

## Testing

Tests check crawler initialisation only. Before real use, add recorded page fixtures covering disambiguation, aliases, invented model links, empty topics, negative depth, and fallback behaviour. Pytest must be added to requirements first.

Wikipedia, dependencies, and the model were not run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Store full evidence with canonical title, address, revision, and retrieval date. Normalise titles, handle disambiguation.
2. Rank links fairly, expose links per page, enforce maximum depth and page budget with cost estimate.
3. Validate model choices against the real link list, deduplicate, cap, record reasons, label fallbacks.
4. Deliver the graph in the document with depth and parentage, missing targets marked honestly.
5. Citations and licence attribution, untrusted page text fenced, loud failure with failure exit codes.
6. Polite crawling: descriptive user agent, rate limit, cache, retry, fixture based tests.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Generated research must cite its pages.

## License

MIT, see [LICENSE](LICENSE).
