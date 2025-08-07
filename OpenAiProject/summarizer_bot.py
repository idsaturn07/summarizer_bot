import asyncio
from playwright.async_api import async_playwright
from bs4 import BeautifulSoup
import gradio as gr
from openai import OpenAI
import os
from dotenv import load_dotenv
import logging
from urllib.parse import urlparse

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")

if not OPENAI_API_KEY:
    raise ValueError("OPENAI_API_KEY not found in environment variables")

client = OpenAI(api_key=OPENAI_API_KEY)

async def fetch_page_text(url):
    """Fetch and extract main text content from a webpage"""
    try:
        parsed = urlparse(url)
        if not all([parsed.scheme, parsed.netloc]):
            return f"Error: Invalid URL format - {url}"
    except Exception as e:
        return f"Error: URL validation failed - {str(e)}"
    
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page()
        
        try:
            await page.goto(url, timeout=30000, wait_until="domcontentloaded")
            content = await page.content()
            soup = BeautifulSoup(content, "html.parser")
            for element in soup(['script', 'style', 'nav', 'footer', 'iframe', 'noscript']):
                element.decompose()
            
            main_content = soup.find('main') or soup.find('article') or soup.find('div', role='main')
            
            if main_content:
                paragraphs = main_content.find_all(['p', 'h1', 'h2', 'h3'])
            else:
                paragraphs = soup.find_all(['p', 'h1', 'h2', 'h3'])
            
            text = "\n".join(p.get_text().strip() for p in paragraphs if p.get_text().strip())
            
            if not text:
                return "Error: No readable text content found on the page"
                
            return text
            
        except Exception as e:
            logger.error(f"Error fetching page: {str(e)}")
            return f"Error: Failed to fetch page content - {str(e)}"
        finally:
            await browser.close()

def summarize_text(text):
    """Generate summary using OpenAI API"""
    if not text or "Error" in text:
        return text

    try:
        response = client.chat.completions.create(
            model="gpt-3.5-turbo",
            messages=[
                {"role": "system", "content": "You are a helpful summarization assistant. Provide a concise 3-5 sentence summary of the key points."},
                {"role": "user", "content": f"Summarize this content, focusing on main concepts:\n\n{text[:12000]}"}
            ],
            temperature=0.5,
            max_tokens=300
        )
        return response.choices[0].message.content.strip()
    except Exception as e:
        logger.error(f"Error generating summary: {str(e)}")
        return f"Error: Failed to generate summary - {str(e)}"

def summarize_webpage(url):
    """Main function to handle webpage summarization"""
    try:
        if not url.strip():
            return "Error: Please enter a valid URL"
            
        logger.info(f"Processing URL: {url}")
        text = asyncio.run(fetch_page_text(url))
        
        if "Error" in text:
            return text
            
        logger.info("Generating summary...")
        return summarize_text(text)
        
    except Exception as e:
        logger.error(f"Unexpected error: {str(e)}")
        return f"Error: An unexpected error occurred - {str(e)}"

iface = gr.Interface(
    fn=summarize_webpage,
    inputs=gr.Textbox(
        label="Enter Website URL",
        placeholder="https://example.com/article",
        lines=1
    ),
    outputs=gr.Textbox(
        label="Summary",
        placeholder="The summary will appear here...",
        lines=8
    ),
    title="🌐 Web Page Summarizer Bot",
    description="Enter a URL to get an AI-generated summary of the web page content.",
    examples=[
        ["https://en.wikipedia.org/wiki/Large_language_model"],
        ["https://www.bbc.com/news/technology-67861927"]
    ],
    flagging_mode="never" 
)

def main():
    iface.launch(
        server_name="localhost",
        server_port=7860,
        share=False
    )

if __name__ == "__main__":
    main()