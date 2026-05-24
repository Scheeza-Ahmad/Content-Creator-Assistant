# Content Creator Assistant

Content Creator Assistant is a premium, brand-forward micro web app that turns product details for traditional clothing and jewelry into polished Instagram-ready copy. It generates captions, hashtags, product descriptions, story ideas, and ad copy in a single click, while preserving a luxurious aesthetic designed for boutique retail and premium craftsmanship.

This project pairs a lightweight Flask backend with a refined static HTML/CSS/JS frontend. The backend calls Groq's API for generation, and the frontend provides a clean form, instant copy-to-clipboard actions, and a prompt preview for manual use.

## Features

- Premium, responsive UI with a luxury visual tone.
- Multiple output formats (caption, hashtags, ad copy, story ideas, product description).
- Copy buttons with visual feedback (green state + "Copied").
- Prompt preview for manual usage in any LLM.
- Groq API integration via secure environment variables.

## Local Setup

1) Create and activate a virtual environment (recommended).
2) Install dependencies:

```
pip install -r requirements.txt
```

3) Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
GROQ_MODEL=your_supported_model_name
```

4) Run the app:

```
python app.py
```

Open http://127.0.0.1:5001 in your browser.

## Security Notes (Important)

- Never commit your `.env` file.
- `.env` is already listed in `.gitignore` so it will not be pushed to GitHub.
- If a key is ever exposed, revoke it immediately and generate a new one.

## Project Structure

```
.
├─ app.py
├─ requirements.txt
├─ .env
├─ static/
│  ├─ index.html
│  ├─ style.css
│  └─ app.js
└─ README.md
```

## Troubleshooting

- **Missing GROQ_API_KEY**: ensure `.env` exists in the project root and has valid values.
- **Model decommissioned**: update `GROQ_MODEL` to a supported Groq model.
- **Port already in use**: change the port in `app.py` and update your browser URL.
