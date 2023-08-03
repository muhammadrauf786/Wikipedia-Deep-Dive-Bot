import wikipediaapi
import networkx as nx
from src.link_evaluator import LinkEvaluator

class WikiCrawler:
    def __init__(self, user_agent="WikiDeepDiveBot/1.0"):
        self.wiki = wikipediaapi.Wikipedia(
            language='en',
            extract_format=wikipediaapi.ExtractFormat.WIKI,
            user_agent=user_agent
        )
        self.graph = nx.DiGraph()
        self.visited = set()
        self.knowledge_base = {}
        self.evaluator = LinkEvaluator()

    def crawl(self, start_topic, max_depth=2, links_per_page=3):
        print(f"Starting deep dive on: {start_topic}")
        self._crawl_recursive(start_topic, current_depth=0, max_depth=max_depth, links_per_page=links_per_page)
        return self.knowledge_base, self.graph

    def _crawl_recursive(self, title, current_depth, max_depth, links_per_page):
        if current_depth > max_depth or title in self.visited:
            return
            
        print(f"[{current_depth}/{max_depth}] Crawling: {title}")
        self.visited.add(title)
        
        page = self.wiki.page(title)
        if not page.exists():
            print(f"Page '{title}' does not exist.")
            return
            
        self.knowledge_base[title] = page.summary
        
        if current_depth < max_depth:
            links = page.links.keys()
            # Filter and select interesting links
            selected_links = self.evaluator.evaluate_links_fixed(title, links, limit=links_per_page)
            
            for next_title in selected_links:
                self.graph.add_edge(title, next_title)
                self._crawl_recursive(next_title, current_depth + 1, max_depth, links_per_page)
