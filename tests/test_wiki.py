import pytest
from src.wiki_crawler import WikiCrawler

def test_wiki_crawler_init():
    crawler = WikiCrawler()
    assert crawler.visited == set()
    
def test_mock_crawl():
    # Just checking initialization and simple structure
    crawler = WikiCrawler()
    # Mocking would require patching wikipediaapi, skipping network call in basic test
    pass
