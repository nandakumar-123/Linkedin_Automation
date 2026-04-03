# LinkedIn AI Automation Dashboard

A premium, AI-powered Streamlit application to generate and publish professional LinkedIn content using **LangGraph** and **Cerebras**.

## 🚀 Features
- **AI Content Generation**: Leverage Cerebras Llama 3.1 to brainstorm and draft high-impact LinkedIn posts.
- **Direct Publishing**: One-click publishing to your LinkedIn feed using OAuth2.
- **Clean UI**: A professional, simple white interface for focused writing.

## 🛠️ Setup

1. **Clone the repository**:
   ```bash
   git clone <your-repo-url>
   cd Linkedin_Automation
   ```

2. **Install Dependencies**:
   ```bash
   pip install -r requirements.txt
   ```
   *(Note: You can create a requirements.txt using `pip freeze > requirements.txt`)*

3. **Environment Variables**:
   Copy the `.env.example` file to `.env` and fill in your credentials:
   ```bash
   cp .env.example .env
   ```
   - `CEREBRAS_API_KEY`: Get from [Cerebras AI](https://cerebras.ai/).
   - `LINKEDIN_CLIENT_ID`, `LINKEDIN_CLIENT_SECRET`: Get from [LinkedIn Developers](https://www.linkedin.com/developers/).
   - `LINKEDIN_AUTHOR_URN`: Your unique member ID (starts with `urn:li:person:`).
   - `LINKEDIN_ACCESS_TOKEN`: Your OAuth2 access token.

## 🎮 Usage
Run the dashboard locally with Streamlit:
```bash
streamlit run app.py
```

## 🔐 Security
Your secrets are protected by `.gitignore`. **Never** commit your `.env` file to any public repository.
