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
```
summarizer_bot-main/
│
├── OpenAiProject/
│ ├── summarizer_bot.py
│ └── requirements.txt
│
├── LICENSE
└── README.md

```
---

## ⚙️ Installation

### 1. Clone the Repository

```bash
git clone https://github.com/your-username/summarizer_bot.git
cd summarizer_bot/OpenAiProject
```

### 2. Create a Virtual Environment (Recommended)
```bash
python -m venv venv
source venv/bin/activate
```
For windows
```bash
venv\Scripts\activate
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Install Playwright Browsers
```bash
playwright install
```

### 🔧 Environment Setup
Create a .env file inside the OpenAiProject directory and add:
```bash
OPENAI_API_KEY=your_openai_api_key_here
```
The application will not run without a valid OpenAI API key.

### 🚀 Running the Application
Run the following command:
```bash
python summarizer_bot.py
```
Then open your browser and visit:
```bash
http://localhost:7860
```

### 🌐 Example URLs
- https://en.wikipedia.org/wiki/Artificial_intelligence
-  https://www.bbc.com/news/technology
- https://medium.com

### ⚠️ Limitations
- Uses GPT-3.5-Turbo only
- No handling for OpenAI API rate limits
- Some websites may block automated browsers
- Not suitable for very long, login-required, or paywalled pages
- No caching; repeated requests consume tokens again
- Async execution may cause issues in notebook environments

### 🛠️ Tech Stack
- Python
- Playwright
- BeautifulSoup4
- OpenAI API
- Gradio
- python-dotenv

### 🔮 Future Improvements
- PDF summarization support
- Improved content extraction logic
- Token usage optimization
- Model selection option
- Deployment using Docker or Hugging Face
- Summary download or history feature

### 📄 License
This project is licensed under the MIT License.

