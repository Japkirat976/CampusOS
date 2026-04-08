🤖 CampusOS

An AI-powered multi-agent assistant that helps students manage tasks, schedules, and academic workflows using natural language.

🚀 Features
💬 Natural language input → structured actions
📅 Smart task & schedule management
📚 AI-generated study plans
🤖 Multi-agent orchestration system
🔍 Context-aware information retrieval
⚡ Real-time intelligent responses
☁️ Cloud-based data persistence
🔗 Integration with external tools (Calendar, Email)
🛠️ Tech Stack
Python
FastAPI
Google ADK
Google Gemini (LLM)
MCP (Model Context Protocol)
Cloud Datastore
Cloud Run
Uvicorn
🧠 How It Works
User Input
   ↓
Intent Understanding
   ↓
Orchestrator Agent
   ↓
Specialized Agents (Tasks | Study | Scheduler | Context)
   ↓
Tool Execution (APIs, Datastore)
   ↓
Structured Response

Converts plain text into real-world actions, not just suggestions.

📂 Project Structure
.
├── main.py
├── requirements.txt
├── agents/
│   ├── orchestrator.py
│   ├── task_agent.py
│   ├── study_agent.py
│   ├── scheduler_agent.py
│   └── context_agent.py
├── tools/
│   ├── datastore.py
│   ├── calendar.py
│   └── notes.py
├── config/
├── .env
└── README.md
⚙️ Installation
git clone https://github.com/your-username/campusos.git
cd campusos
pip install -r requirements.txt
▶️ Run Locally
uvicorn main:app --reload
☁️ Deploy to Cloud Run
gcloud run deploy campusos \
  --source . \
  --region=us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=YOUR_API_KEY
🔐 Environment Variables

Create a .env file:

GEMINI_API_KEY=your_api_key
PROJECT_ID=your_project_id
GOOGLE_APPLICATION_CREDENTIALS=path_to_service_account.json
📌 Usage
Start the server
Open the API/UI endpoint
Enter a query like:
"I have exams in 3 days"

You’ll get:

Study plan
Tasks
Schedule
Key insights
🌟 Why CampusOS?

Unlike typical productivity apps, CampusOS:

Thinks (understands intent)
Plans (creates structured workflows)
Acts (executes via tools)

It’s your AI Chief of Staff for student life.

🤝 Contributing

Pull requests are welcome.
For major changes, please open an issue first.

📄 License

MIT License

⭐ Support

If you like this project, give it a star ⭐
