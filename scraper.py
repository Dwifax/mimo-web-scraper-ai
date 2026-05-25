#!/usr/bin/env python3
"""MiMo Web Scraper AI - Scrape + AI extraction."""
import os, json, requests as req
from openai import OpenAI

client = OpenAI(api_key=os.getenv("MIMO_API_KEY"), base_url="https://api.xiaomimimo.com/v1")

def extract(html, schema):
    r = client.chat.completions.create(model="mimo-v2.5", messages=[
        {"role": "system", "content": "Extract structured data from HTML. Output JSON."},
        {"role": "user", "content": f"Schema: {json.dumps(schema)}\nHTML: {html[:8000]}"}], response_format={"type": "json_object"})
    return json.loads(r.choices[0].message.content)

if __name__ == "__main__":
    html = req.get("https://books.toscrape.com", timeout=10).text
    print(json.dumps(extract(html, {"items": [{"name": "string", "price": "string"}]}), indent=2))
