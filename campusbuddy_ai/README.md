# CampusBuddy AI

A mobile-friendly AI college assistant built with Streamlit and the OpenAI API.

## Features
- Academic explanations and study support
- C, Java and Python programming help
- Exam preparation and study planning
- Assignment and project guidance
- Career and internship preparation
- Chat history during the current session
- Suggested starter questions
- Secure API-key configuration through hosting secrets

## Run locally
```bash
python -m pip install -r requirements.txt
streamlit run app.py
```

## Configure the API key
Set `OPENAI_API_KEY` in your environment or in your Streamlit secrets.

For Streamlit secrets, create `.streamlit/secrets.toml`:
```toml
OPENAI_API_KEY = "paste-your-key-here"
```

Do not commit `secrets.toml` or share your key. It is excluded by `.gitignore`.

## Deploy with Streamlit Community Cloud
1. Push this project to a GitHub repository.
2. Sign in to Streamlit Community Cloud.
3. Create an app and select the repository, branch `main`, and file `app.py`.
4. In the app's Advanced settings / Secrets, add:
   `OPENAI_API_KEY = "your-key"`
5. Deploy the app.

API usage may incur charges under your OpenAI API account. Set a usage budget/limit in the OpenAI platform before testing.
