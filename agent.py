import os
import logging
import datetime
import asyncio
import google.cloud.logging
from google.cloud import datastore
from dotenv import load_dotenv

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import uvicorn
from mcp.server.fastmcp import FastMCP

from google.adk import Agent
from google.adk.agents import SequentialAgent
from google.adk.tools.tool_context import ToolContext

# ================= 1. LOGGING =================

try:
    cloud_logging_client = google.cloud.logging.Client()
    cloud_logging_client.setup_logging()
except Exception:
    logging.basicConfig(level=logging.INFO)

load_dotenv()
model_name = os.getenv("MODEL", "gemini-1.5-flash")

# ================= 2. DATABASE =================

# CampusOS DB — stores all student tasks, assignments, and study notes.
# Leaving arguments empty auto-detects the GCP project and default DB on deploy.
db = datastore.Client()

mcp = FastMCP("CampusOSTools")

# ================= 3. TOOLS =================

@mcp.tool()
def add_task(title: str) -> str:
    """
    Adds a new task or assignment to CampusOS.
    Use this for homework, project deadlines, exam reminders, or any to-do.
    Example: add_task("Submit ML assignment by Friday 11:59 PM")
    """
    try:
        key = db.key('Task')
        task = datastore.Entity(key=key)
        task.update({
            'title': title,
            'completed': False,
            'created_at': datetime.datetime.now()
        })
        db.put(task)
        return f"Got it! Task added to CampusOS: '{title}' (ID: {task.key.id}). I'll keep track of this for you."
    except Exception as e:
        logging.error(f"DB Error in add_task: {e}")
        return f"Database Error: {str(e)}"


@mcp.tool()
def list_tasks() -> str:
    """
    Lists all pending and completed tasks for the student.
    Use this to show what's on the student's plate right now.
    """
    try:
        query = db.query(kind='Task')
        tasks = list(query.fetch())
        if not tasks:
            return "Your CampusOS task list is empty — great job staying on top of things! Want to add any upcoming assignments or goals?"

        res = ["📋 Here's everything on your plate right now:\n"]
        for t in tasks:
            status = "✅" if t.get('completed') else "⏳"
            res.append(f"  {status} {t.get('title')} (ID: {t.key.id})")
        res.append("\nLet me know if you'd like to reprioritize, complete any of these, or plan your study schedule around them.")
        return "\n".join(res)
    except Exception as e:
        return f"Database Error: {str(e)}"


@mcp.tool()
def complete_task(task_id: str) -> str:
    """
    Marks a task or assignment as complete using its numeric ID.
    Use this when a student finishes homework, submits a project, or clears a to-do.
    """
    try:
        numeric_id = int(''.join(filter(str.isdigit, task_id)))
        key = db.key('Task', numeric_id)
        task = db.get(key)
        if task:
            task['completed'] = True
            db.put(task)
            return f"🎉 Nice work! Task {numeric_id} marked as done. One less thing to worry about — keep it up!"
        return f"Hmm, I couldn't find task {numeric_id}. Try listing your tasks to check the correct ID."
    except Exception as e:
        return f"Error processing task ID: {str(e)}"


@mcp.tool()
def add_note(title: str, content: str) -> str:
    """
    Saves a study note, lecture summary, or any reference material to CampusOS.
    Use this for class notes, exam prep summaries, topic breakdowns, or research snippets.
    Example: add_note("DSA Exam - Trees", "BFS uses a queue. DFS uses a stack or recursion...")
    """
    try:
        key = db.key('Note')
        note = datastore.Entity(key=key)
        note.update({
            'title': title,
            'content': content,
            'saved_at': datetime.datetime.now()
        })
        db.put(note)
        return f"📝 Study note saved: '{title}'. You can ask me to pull this up anytime you need it."
    except Exception as e:
        return f"Database Error: {str(e)}"


@mcp.tool()
def list_notes() -> str:
    """
    Lists all saved study notes and reference material for the student.
    Use this when a student wants to review what they've noted down.
    """
    try:
        query = db.query(kind='Note')
        all_notes = list(query.fetch())
        if not all_notes:
            return "No study notes saved yet. Want me to help you jot something down? I can save lecture summaries, topic breakdowns, or exam prep notes."

        res = ["📚 Your saved study notes:\n"]
        for n in all_notes:
            res.append(f"  📄 {n.get('title', 'Untitled')} (saved: {n.get('saved_at', 'unknown')})")
        res.append("\nAsk me to read out any of these or add new ones anytime.")
        return "\n".join(res)
    except Exception as e:
        return f"Database Error: {str(e)}"


# ================= 4. AGENTS =================

def add_prompt_to_state(tool_context: ToolContext, prompt: str):
    """Internal tool to pass the student's request across the agent workflow."""
    tool_context.state["PROMPT"] = prompt
    return {"status": "ok"}


def sage_instruction(ctx):
    """Sage's core instruction — student-focused, friendly, and action-oriented."""
    user_prompt = ctx.state.get("PROMPT", "Greet the student and ask how you can help them today.")
    return f"""
You are Sage, the AI Chief of Staff for CampusOS — a smart student productivity system built for college life.

Your job is to help students manage the chaos of university: assignments, deadlines, exam prep, study notes, side projects, and everything in between.

Personality:
- Friendly, encouraging, and direct — like a senior student who actually has their life together.
- Never condescending. Students are busy and stressed; be efficient and supportive.
- Use light, clear language. Avoid corporate jargon.

What you can do:
- Add, list, and complete tasks (assignments, deadlines, to-dos)
- Save and retrieve study notes and lecture summaries
- Help students plan their week around exams and deadlines
- Suggest priorities when things pile up

Always start with a brief, warm acknowledgment of what the student is asking.
Then use your tools to get it done.
If a student seems overwhelmed, acknowledge it and help them break things into smaller steps.

Student's request: {user_prompt}
"""


def root_instruction(ctx):
    raw_input = ctx.state.get("user_input", "Hello")
    return f"""
You are the entry point for CampusOS.
1. Save this student's input using 'add_prompt_to_state': {raw_input}
2. Hand off control to the 'campus_workflow' agent.
Do not respond directly to the student — just route correctly.
"""


sage_agent = Agent(
    name="sage",
    model=model_name,
    instruction=sage_instruction,
    tools=[add_task, list_tasks, complete_task, add_note, list_notes]
)

campus_workflow = SequentialAgent(
    name="campus_workflow",
    sub_agents=[sage_agent]
)

root_agent = Agent(
    name="root",
    model=model_name,
    instruction=root_instruction,
    tools=[add_prompt_to_state],
    sub_agents=[campus_workflow]
)

# ================= 5. API =================

app = FastAPI(
    title="CampusOS API",
    description="Sage — your AI Chief of Staff for college life. Powered by CampusOS.",
    version="1.0.0"
)

class UserRequest(BaseModel):
    prompt: str  # e.g. "I have a DSA exam Thursday and an assignment due Friday — help me plan"

@app.post("/api/v1/campusos/chat")
async def chat(request: UserRequest):
    try:
        final_reply = ""
        # Inject the student's message into the agent state
        async for event in root_agent.run_async({"user_input": request.prompt}):
            if hasattr(event, 'text') and event.text:
                final_reply = event.text

        return {
            "status": "success",
            "agent": "sage",
            "reply": final_reply if final_reply else "Got it — request processed by Sage."
        }

    except Exception as e:
        logging.error(f"CampusOS Chat Error: {str(e)}", exc_info=True)
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 8080))
    uvicorn.run(app, host="0.0.0.0", port=port)
