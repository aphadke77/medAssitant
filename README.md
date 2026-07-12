# MedGemma Local Assistant

A local, privacy-friendly medical AI chat app built with **MedGemma** (Google's medically-tuned open model), **Ollama** (local model runtime), and **Streamlit** (chat interface). Chat about medical text, upload images like X-rays, or attach lab reports (PDF/TXT) for plain-language explanations — all running on your own machine, with nothing sent to the cloud.

> ⚠️ **Disclaimer:** MedGemma is a developer model, not a medical device. Outputs are not intended to inform real diagnosis, patient management, or treatment decisions. This project is for learning, prototyping, and research only. Always consult a qualified healthcare professional for real medical questions.

## Features

- 💬 ChatGPT-style interface for MedGemma, running entirely on your own hardware
- 🖼️ Image upload for X-rays, skin photos, and other medical images
- 📄 Lab report upload (PDF/TXT) with automatic text extraction for plain-language explanations
- ⚙️ Adjustable system prompt and model selection (`medgemma:4b` or `medgemma:27b`)
- 🔒 No data leaves your machine — no API keys, no cloud calls

## Prerequisites

- Python 3.9+
- [Ollama](https://ollama.com) installed and running
- ~4 GB free disk space for `medgemma:4b` (or ~20 GB for `medgemma:27b`)

## Setup

1. **Clone this repo**
   ```bash
   git clone https://github.com/<your-username>/medgemma-local-assistant.git
   cd medgemma-local-assistant
   ```

2. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

3. **Pull the MedGemma model**
   ```bash
   ollama pull medgemma:4b
   # or, for the larger multimodal variant (needs a strong GPU):
   ollama pull medgemma:27b
   ```

4. **Make sure Ollama is running**
   ```bash
   ollama serve
   ```
   (Ollama usually starts this automatically after install. It listens on `http://localhost:11434`.)

5. **Launch the app**
   ```bash
   streamlit run medgemma_chat.py
   ```
   Open the URL Streamlit prints (usually `http://localhost:8501`) in your browser.

## Usage

- Pick a model and edit the system prompt in the sidebar
- Attach an image (X-ray, skin lesion, etc.) and/or a lab report (PDF/TXT)
- Ask a question in the chat box, e.g.:
  > Summarize this radiology report in plain language a patient could understand.
- Use **Clear conversation** in the sidebar to reset the chat history

## Project structure

```
.
├── medgemma_chat.py   # Streamlit app
├── requirements.txt   # Python dependencies
└── README.md
```

## Deployment notes

This app is designed to run **locally**, since Ollama needs direct access to your machine's CPU/GPU:

- **Local machine (recommended):** simplest and most private — just follow the setup steps above
- **Your own server/VPS:** clone the repo, install Ollama + MedGemma on the server, run `ollama serve` and `streamlit run medgemma_chat.py` there, and expose the Streamlit port (default `8501`) behind a reverse proxy (e.g. nginx or Caddy) with HTTPS
- **Streamlit Community Cloud:** won't work out of the box — their servers don't have Ollama or MedGemma installed, and can't reach a `localhost` Ollama instance running on your own computer

Rough hardware guide:
- `medgemma:4b` — runs on most modern laptops (CPU or modest GPU)
- `medgemma:27b` — needs a GPU with substantial VRAM (17 GB+ model size)

## Troubleshooting

- **Model doesn't appear / no response:** confirm `ollama serve` is running and you've pulled the model with `ollama pull medgemma:4b`
- **PDF text extraction looks empty or garbled:** scanned/image-only PDFs may need OCR first; try uploading the report as an image instead, since MedGemma's vision model can read it directly
- **Slow responses:** try the smaller `medgemma:4b` model, or check that Ollama is using your GPU if available

## License

Add your preferred license here (e.g. MIT).
