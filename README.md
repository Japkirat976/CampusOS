# 🤖 CampusOS

> An AI-powered multi-agent assistant that helps students manage tasks, schedules, and academic workflows using natural language.

---

<img width="1920" height="990" alt="prototype" src="https://github.com/user-attachments/assets/06424a80-5dcb-4315-991e-cee63e25187a" />

## 🚀 Features

- 💬 Natural language input → structured actions
- 📅 Smart task & schedule management
- 📚 AI-generated study plans
- 🤖 Multi-agent orchestration system
- 🔍 Context-aware information retrieval
- ⚡ Real-time intelligent responses
- ☁️ Cloud-based data persistence
- 🔗 Integration with external tools (Calendar, Email)

---

## 🛠️ Tech Stack

| Layer | Technology |
|-------|-----------|
| Language | Python |
| Web Framework | FastAPI + Uvicorn |
| AI / LLM | Google Gemini |
| Agent Framework | Google ADK |
| Tool Protocol | MCP (Model Context Protocol) |
| Database | Cloud Datastore |
| Deployment | Cloud Run |

---

## 🧠 How It Works

```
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
```

CampusOS converts plain text into real-world actions — not just suggestions.

---

## 📂 Project Structure

```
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
```

---

## ⚙️ Installation

```bash
git clone https://github.com/your-username/campusos.git
cd campusos
pip install -r requirements.txt
```

---

## ▶️ Run Locally

```bash
uvicorn main:app --reload
```

---

## ☁️ Deploy to Cloud Run

```bash
gcloud run deploy campusos \
  --source . \
  --region=us-central1 \
  --allow-unauthenticated \
  --set-env-vars GEMINI_API_KEY=YOUR_API_KEY
```

---

## 🔐 Environment Variables

Create a `.env` file in the root directory:

```env
GEMINI_API_KEY=your_api_key
PROJECT_ID=your_project_id
GOOGLE_APPLICATION_CREDENTIALS=path_to_service_account.json
```

---

## 📌 Usage

1. Start the server
2. Open the API / UI endpoint
3. Enter a natural language query, for example:

   > _"I have exams in 3 days"_

**You'll get back:**

- ✅ Study plan
- ✅ Tasks
- ✅ Schedule
- ✅ Key insights

---

## 🌟 Why CampusOS?

Unlike typical productivity apps, CampusOS:

| Capability | Description |
|-----------|-------------|
| 🧠 **Thinks** | Understands your intent |
| 📋 **Plans** | Creates structured workflows |
| ⚙️ **Acts** | Executes via tools and APIs |

It's your **AI Chief of Staff** for student life.

---

## 🤝 Contributing

Pull requests are welcome! For major changes, please open an issue first to discuss what you'd like to change.

---

## 📄 License

[MIT License](LICENSE)

---

## ⭐ Support

If you find this project useful, consider giving it a star ⭐ — it helps a lot!
