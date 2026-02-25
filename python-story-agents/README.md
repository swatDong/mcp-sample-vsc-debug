# python-story-agents

A simple multi-agent app using the [Microsoft Agent Framework SDK](https://github.com/microsoft/agent-framework).

- **Writer Agent**: Writes a short story based on user input.
- **Reviewer Agent**: Reviews the story and outputs a score from 0 to 100.

Both agents use an Azure AI Foundry model.

## Setup

1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

2. Copy `.env.example` to `.env` and fill in your Azure AI Foundry connection info:
   ```bash
   cp .env.example .env
   ```

3. Edit `.env` with your actual values:
   - `AZURE_AI_PROJECT_ENDPOINT` – Your Azure AI project endpoint
   - `AZURE_AI_API_KEY` – Your Azure AI API key
   - `AZURE_AI_MODEL_DEPLOYMENT_NAME` – Your model deployment name

## Run

```bash
python main.py
```

Enter a topic or prompt when asked, and the app will:
1. Have the **Writer Agent** write a short story
2. Have the **Reviewer Agent** score it (0–100) with brief feedback
