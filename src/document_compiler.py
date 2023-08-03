import os
import argparse
from openai import OpenAI
from dotenv import load_dotenv
from src.wiki_crawler import WikiCrawler

load_dotenv()

class DocumentCompiler:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def compile_document(self, topic, knowledge_base):
        if not self.client.api_key:
            return f"# Deep Dive: {topic}\n\n(Mock Document - API Key Missing)\n\n" + "\n\n".join([f"## {k}\n{v[:200]}..." for k, v in knowledge_base.items()])
            
        context = ""
        for k, v in knowledge_base.items():
            context += f"### {k}\n{v}\n\n"
            
        prompt = f"""
        You are a research assistant. You have been gathering information on "{topic}" and its related tangential concepts.
        Based on the following compiled knowledge, write a cohesive, multi-chapter research document in Markdown format.
        Do not just copy the text; synthesize it into an engaging narrative that connects the dots between the main topic and the tangents explored.
        
        Knowledge Base:
        {context}
        """
        
        try:
            print("Synthesizing final document via LLM...")
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo-16k",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.4
            )
            return response.choices[0].message.content.strip()
        except Exception as e:
            print(f"Error during synthesis: {e}")
            return "Failed to generate document."

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--topic", type=str, required=True, help="Starting Wikipedia topic")
    parser.add_argument("--depth", type=int, default=1, help="Max recursive depth (default 1 to save time/tokens)")
    args = parser.parse_args()

    crawler = WikiCrawler()
    kb, graph = crawler.crawl(args.topic, max_depth=args.depth, links_per_page=2)
    
    compiler = DocumentCompiler()
    doc = compiler.compile_document(args.topic, kb)
    
    filename = f"{args.topic.replace(' ', '_')}_Research.md"
    with open(filename, "w", encoding="utf-8") as f:
        f.write(doc)
        
    print(f"\nResearch complete! Saved to {filename}")

if __name__ == "__main__":
    main()
