# Article Summarizer

A web article summarizer powered by [BART](https://huggingface.co/facebook/bart-large-cnn) from HuggingFace.
Paste any article URL and get a clean, readable summary at your preferred length.
Runs entirely on your machine, no API key or cost.

---

## Demo

![App demo](assets/demo.gif)

---

## Features

- Paste any news or Wikipedia URL and get a summary instantly
- Adjustable summary length with min and max sliders
- Collapsible panel showing the raw scraped text
- Runs 100% locally

---

## Setup

**1. Clone the repo**

```bash
git clone https://github.com/aminzafar/article-summarizer.git
cd article-summarizer
```

**2. Create and activate a virtual environment**

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the app**

```bash
python app.py
# Opens automatically at http://127.0.0.1:7860
# First run downloads the BART model (~1.6GB) — subsequent runs are instant
```

---

## Tech Stack

| Tool | Purpose |
|------|---------|
| [BART (facebook/bart-large-cnn)](https://huggingface.co/facebook/bart-large-cnn) | Seq2seq summarization model |
| [HuggingFace Transformers](https://huggingface.co/docs/transformers) | Model loading and inference |
| [BeautifulSoup4](https://www.crummy.com/software/BeautifulSoup/) | HTML parsing and text extraction |
| [Requests](https://requests.readthedocs.io/) | HTTP requests |
| [Gradio](https://gradio.app/) | Web UI framework |
| Python 3.11 | Core language |

---

Built by [Amin Zafar](https://github.com/aminzafar)