import gradio as gr
import requests
from bs4 import BeautifulSoup
from transformers import pipeline
from transformers import BartForConditionalGeneration, BartTokenizer

tokenizer = BartTokenizer.from_pretrained("facebook/bart-large-cnn")
model = BartForConditionalGeneration.from_pretrained("facebook/bart-large-cnn")


def scrape_article(url):
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36"
    }
    response = requests.get(url, headers=headers, timeout=10)
    response.raise_for_status()

    soup = BeautifulSoup(response.text, "html.parser")

    for tag in soup(["script", "style", "nav", "footer", "header", "aside"]):
        tag.decompose()

    article = soup.find("article") or soup
    paragraphs = article.find_all("p")
    text = " ".join(p.get_text() for p in paragraphs)

    return text.strip()


def summarize(url, max_length, min_length):
    if not url.strip():
        return "Please enter a URL.", ""

    if not url.startswith("http"):
        return "Please enter a valid URL starting with http:// or https://", ""

    try:
        article_text = scrape_article(url)
    except requests.exceptions.Timeout:
        return "Request timed out. The site took too long to respond.", ""
    except requests.exceptions.HTTPError as e:
        return f"HTTP error: {e}", ""
    except Exception as e:
        return f"Could not fetch article: {str(e)}", ""

    if len(article_text) < 100:
        return "Could not extract enough text. The site may use JavaScript rendering or block scrapers.", ""

    words = article_text.split()
    truncated = " ".join(words[:700])

    try:
        inputs = tokenizer(truncated, return_tensors="pt", truncation=True, max_length=1024)
        ids = model.generate(inputs["input_ids"], max_length=max_length, min_length=min_length, early_stopping=True)
        summary = tokenizer.decode(ids[0], skip_special_tokens=True)
    except Exception as e:
        return f"Summarization failed: {str(e)}", article_text[:500]

    preview = article_text[:1500] + "..." if len(article_text) > 1500 else article_text
    return summary, preview


with gr.Blocks(title="Article Summarizer", theme=gr.themes.Soft()) as demo:
    gr.Markdown("# Article Summarizer")
    gr.Markdown("Paste any article URL and get a clean summary. Powered by BART.")

    url_input = gr.Textbox(
        label="Article URL",
        placeholder="https://www.bbc.com/news/..."
    )

    with gr.Row():
        max_length = gr.Slider(
            minimum=60, maximum=300, value=150, step=10,
            label="Max Summary Length (tokens)"
        )
        min_length = gr.Slider(
            minimum=20, maximum=100, value=50, step=10,
            label="Min Summary Length (tokens)"
        )

    summarize_btn = gr.Button("Summarize", variant="primary", size="lg")

    summary_output = gr.Textbox(label="Summary", lines=6)

    with gr.Accordion("Scraped Article Text", open=False):
        article_preview = gr.Textbox(
            label="Raw text extracted from the URL",
            lines=10,
            interactive=False
        )

    summarize_btn.click(
        fn=summarize,
        inputs=[url_input, max_length, min_length],
        outputs=[summary_output, article_preview]
    )

demo.launch()