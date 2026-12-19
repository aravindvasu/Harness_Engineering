# Color Agent

A small Google ADK agent that answers with the usual color of an object. For example, `sky` returns `blue`.

## Run on Windows PowerShell

```powershell
py -m venv .venv
.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
$env:GOOGLE_API_KEY = "your-Google-AI-Studio-key"
adk web
```

Open the local URL printed by ADK and select `color_agent`. The agent needs a Google AI Studio API key to use the Gemini model.

Supported objects are `apple`, `cloud`, `grass`, `lemon`, `ocean`, and `sky`. Add more entries to the `colors` mapping in `color_agent/agent.py`.