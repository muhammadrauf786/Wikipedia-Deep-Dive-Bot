import os
import json
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class LinkEvaluator:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def evaluate_links(self, topic, links, limit=3):
        if not self.client.api_key:
            return list(links)[:limit]
            
        # We need to filter out mundane links and keep interesting ones
        sample_links = list(links)[:20] # Take a sample to avoid token limits
        
        prompt = f"""
        You are an AI research assistant. The user is researching "{topic}".
        Here is a list of internal Wikipedia links found on the page:
        {json.dumps(sample_links)}
        
        Identify the top {limit} most interesting, specific, and highly relevant tangential links to follow for a deep dive.
        Ignore mundane or overly broad links (e.g., "United States", "English language", "World War II", etc. unless directly crucial).
        
        Return exactly a JSON list of strings representing the selected link titles.
        """
        
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            # The prompt says return JSON list, but response_format json_object requires an object. Let's adjust slightly:
            # We will handle it by wrapping the prompt instruction.
        except Exception as e:
            print(f"LLM Link Evaluator Error: {e}")
            return sample_links[:limit]
            
    def evaluate_links_fixed(self, topic, links, limit=3):
        if not self.client.api_key:
            return list(links)[:limit]
            
        sample_links = list(links)[:30]
        
        prompt = f"""
        You are an AI research assistant. The user is researching "{topic}".
        Here is a list of internal Wikipedia links found on the page:
        {json.dumps(sample_links)}
        
        Identify the top {limit} most interesting, specific, and highly relevant tangential links to follow for a deep dive.
        Ignore mundane or overly broad links.
        
        Return a JSON object with a key 'links' containing a list of strings representing the selected link titles.
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                response_format={"type": "json_object"}
            )
            data = json.loads(response.choices[0].message.content)
            return data.get("links", sample_links[:limit])
        except Exception as e:
            return sample_links[:limit]
