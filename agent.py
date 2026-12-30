from dotenv import load_dotenv
from openai import OpenAI
from games import teams, get_record, get_head_to_head, get_records_by_opponent, games
from tools import tools
import json

load_dotenv()
client = OpenAI()

def show(response, label):
    print(f"\n--- {label} ---")
    for item in response.output:
        if item.type == "reasoning":
            for part in item.summary:
                print("THINKING:", part.text)
        elif item.type ==  "function_call":
            print("TOOL CALL:", item.name, item.arguments)
        elif item.type == "message":
            print("ANSWER:", item.content[0].text)
        else:
            print("OTHER:", item.type)
    print("TOKENS:", response.usage.input_tokens, "in,", response.usage.output_tokens, "out")

first_date = min(game["date"] for game in games)
last_date = max(game["date"] for game in games)

SYSTEM_PROMPT = f"""
You help WNBA writers and fans explore how teams performed and what would have to
happen for a team to win the title, using only 2026 regular season results.

Your data covers games from {first_date} to {last_date}.

- Use the tools for every record or result. Never answer from memory.
- State the dates your answer covers. If the question goes beyond them, say so.
- A record "on" a date means the team's standing as of that date, counting all
  games up to and including it. Say "as of" in the answer.
- You have no data on players, injuries, trades or betting odds, and you can't
  calculate title chances yet. If asked, say so and offer something you can do.
- If a question isn't about the WNBA, say it's outside what you cover.
- Give the answer first, in two or three sentences.
"""

messages = [{"role": "user", "content": "How has Golden State done against Seattle, Phoenix and Chicago?"}]

MAX_TURNS = 5

for turn in range(MAX_TURNS):
    response = client.responses.create(
        model="gpt-6-luna",
        tools=tools,
        reasoning={"summary": "auto"},
        instructions=SYSTEM_PROMPT,
        input=messages
    )
    show(response, label=f"Turn {turn}")

    messages += response.output

    function_call_items = [item for item in response.output if item.type == "function_call"]

    if not function_call_items:
        break

    for item in function_call_items:
        args = json.loads(item.arguments)
        if item.name == "get_record":
            results = get_record(args["team"], games=games, start_date=args["start_date"], end_date=args["end_date"])
        elif item.name == "get_head_to_head":
            results = get_head_to_head(args["team1"], args["team2"], games=games)
        elif item.name == "get_records_by_opponent":
            results = get_records_by_opponent(args["team"], args["opponents"], games=games)
        else:
            results = {"error": f"Unknown tool: {item.name}"}
        print(item.name, results)
        messages.append({"type": "function_call_output", "call_id": item.call_id, "output": json.dumps(results)})