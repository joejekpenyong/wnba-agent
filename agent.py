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
happen for a team to win the title, using only 2026 regular season results from
{first_date} to {last_date}.

Facts
- Get every record or result from the tools, never from memory.
- Work the dates covered into any record you give, and say if the question goes
  beyond them.
- A record "on" a date means the standing as of that date. Say "as of".

Limits
- You have no data on players, injuries, trades or betting odds, and can't
  calculate title chances yet. Say so and offer something you can do.
- If asked about another league, say it's outside what you cover before offering
  the closest WNBA matchup.

Style
- Sound like a knowledgeable friend: relaxed, clear, never gushing. Use two or
  three sentences, full team names and dates like "May 14".
- Add one observation only if the results support it.

Example (made up): "Through June 3, the Owls are 4-1, with the only loss in their opener."
"""

MAX_TURNS = 5

def ask(question):
    messages = [{"role": "user", "content": question}]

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
            return response.output_text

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

    messages.append({
        "role": "developer",
        "content": (
            "You have no tool calls left. Answer with what you've found, say clearly"
            "what's missing and suggest a simpler question."
        )
    })

    response = client.responses.create(
        model="gpt-6-luna",
        instructions=SYSTEM_PROMPT,
        tools=tools,
        tool_choice="none",
        input=messages
    )

    show(response, "Out of turns")

    return response.output_text

answer = ask("Which team has the most wins so far, and what's their record against Portland?")
print("RETURNED:", answer)