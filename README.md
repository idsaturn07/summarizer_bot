# summarizer_bot

A simple AI-powered web application that extracts readable text from a webpage and generates a concise summary using OpenAI’s GPT model. Built with Playwright, BeautifulSoup, Gradio, and the OpenAI API.

This project works best for articles, blogs, and informational web pages.

---

## 🚀 Features

- Accepts any valid webpage URL  
- Extracts main readable content from the page  
- Removes scripts, styles, and unnecessary clutter  
- Generates a concise 3–5 sentence summary  
- Simple and clean Gradio web interface  
- Basic URL validation and error handling  

---

## 🧠 How It Works

1. Playwright loads the webpage (supports dynamic content).
2. BeautifulSoup parses the HTML and removes unwanted tags.
3. Text is extracted from `<main>`, `<article>`, and fallback tags.
4. Extracted text is sent to OpenAI GPT-3.5-Turbo for summarization.
5. The summary is displayed using a Gradio interface.

---

## 📁 Project Structure

summarizer_bot-main/
│
├── OpenAiProject/
│ ├── summarizer_bot.py
│ └── requirements.txt
│
├── LICENSE
└── README.md


---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/summarizer_bot.git
cd summarizer_bot/OpenAiProject

### 2. Create a Virtual Environment (Recommended)

## 📁 Project Structure

