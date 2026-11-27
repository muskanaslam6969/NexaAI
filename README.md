# NexaAI – Generative AI Studio

NexaAI is a Streamlit application that provides several AI-powered productivity tools in one interface.

## Features

- AI Chat Assistant
- Content Creator
- Professional Email Writer
- Text Summarizer
- Code Assistant
- Business Idea Generator
- Report Generator
- Translation Assistant
- Download generated results as text files

## Technology

- Python
- Streamlit
- OpenAI API
- Streamlit Community Cloud
- GitHub

> You do not need to install Python on your own laptop to deploy this project. Streamlit Community Cloud runs the app in its own hosted environment.

## Deploy on Streamlit Community Cloud

1. Create a GitHub repository and upload `app.py`, `requirements.txt`, `README.md`, and `.gitignore`.
2. Do not upload your API key or a real `secrets.toml` file.
3. Open https://share.streamlit.io/ and sign in with GitHub.
4. Create an app and select this repository, its branch, and `app.py` as the main file.
5. In the app's settings, open **Secrets** and add:

   ```toml
   OPENAI_API_KEY = "your-secret-api-key"
   OPENAI_MODEL = "gpt-4.1-mini"
   ```

6. Save the secrets and deploy the app.

## Local development (optional)

If you later choose to run this app locally, install the packages in `requirements.txt`, configure Streamlit secrets, and run:

```bash
streamlit run app.py
```

## Security

- Never commit API keys to GitHub.
- Store secrets in Streamlit Community Cloud's Secrets settings.
- API usage may incur charges. Review the provider's pricing and usage limits.
- Do not put private or sensitive information into prompts unless you are comfortable sharing it with the AI service.

## Customization

You can change the app title, tools, instructions, and model in `app.py`. The model can also be configured using the `OPENAI_MODEL` secret.
