import os
from dotenv import load_dotenv
from google import genai

# Load env
load_dotenv()

# Initialize client
client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# Read tasks from file
def read_tasks(filepath):
    if not os.path.exists(filepath):
        print(f"'{filepath}' not found. Creating a sample file...")
        with open(filepath, "w") as f:
            f.write("""1. Fix critical login bug in production
2. Buy groceries
3. Reply to urgent client emails
4. Read a book
5. Schedule team meeting for next sprint
6. Water the plants
7. Submit tax documents before deadline
8. Clean the desk
9. Review pull requests from the team
10. Watch a tutorial video""")
        print(f"Sample 'tasks.txt' created!\n")

    with open(filepath, "r") as f:
        return f.read()

# Categorize tasks by priority using Gemini
def summarize_tasks(tasks):
    prompt = f"""You are a smart task manager agent.
Given a list of tasks, categorize them into 3 priority buckets:
- High Priority (urgent, deadline-driven, critical)
- Medium Priority (important but not urgent)
- Low Priority (can be done later, casual)

Tasks:
{tasks}

Return the response STRICTLY in this format:

High Priority:
- task 1
- task 2

Medium Priority:
- task 1
- task 2

Low Priority:
- task 1
- task 2

Only use the tasks provided. Do not add or invent new tasks.
"""
    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=prompt
    )
    return response.text

# Main
if __name__ == "__main__":
    tasks = read_tasks("task.txt")

    print("=" * 40)
    print("         TASK PRIORITIZER AGENT")
    print("=" * 40)
    print("\n📋 RAW TASKS:\n")
    print(tasks)

    print("\n" + "=" * 40)
    print("       AI PRIORITIZED TASK LIST")
    print("=" * 40 + "\n")

    result = summarize_tasks(tasks)
    print(result)