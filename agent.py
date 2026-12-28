from dotenv import load_dotenv
from openai import OpenAI
from games import teams, get_record, get_head_to_head, get_records_by_opponent, games
import json

load_dotenv()
client = OpenAI()

def show(response, label):
    print(f"\n--- {label} ---")
    for item in response.output:
        if item.type == "reasoning":
            for part in item.summary:
                print("THINKING:", part.text)
        if item.type ==  "function_call":
            print("TOOL CALL:", item.name, item.arguments)
        if item.type == "message":
            print("ANSWER:", item.content[0].text)
    print("TOKENS:", response.usage.input_tokens, "in,", response.usage.output_tokens, "out")

tools = [
    {
        "type": "function",
        "name": "get_head_to_head",
        "description": "Get the head-to-head records between two WNBA teams. To compute a single team's record, use get_record",
        "strict": True,
        "parameters": {
            "type": "object",
            "properties": {
                "team1": {
                    "type": "string",
                    "enum": teams,
                    "description": "The first team in the head-to-head comparison"
                },
                "team2": {
                    "type": "string",
                    "enum": teams,
                    "description": "The second team in the head-to-head comparison"
                },
            },
            "required": ["team1", 'team2'],
            "additionalProperties": False,
        },
    },
    {
            "type": "function",
            "name": "get_record",
            "description": (
                "Get one WNBA team's win-loss record, optionally limited by date. Both dates are included. "
                "Whole season: use null for both dates. "
                "Date range: set both dates. "
                "A single day's game: set start_date and end_date to the same day. "
                "Standing as of a date: use null for start_date and set end_date. "
                "For several separate days, call this once per day. "
                "Returns wins and losses only, not scores or opponents. "
                "For two teams against each other, use get_head_to_head."
            ),
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "team": {
                        "type": "string",
                        "enum": teams,
                        "description": "The team whose record is needed"
                    },
                    "start_date": {
                        "type": ["string", "null"],
                        "description": "First date to include as YYYY-MM-DD. Use null for no start limit."
                    },
                    "end_date": {
                        "type": ["string", "null"],
                        "description": "Last date to include as YYYY-MM-DD. Use null for no start limit."
                    },
                },
                "required": ["team", "start_date", "end_date"],
                "additionalProperties": False,
            },
        }
]

messages=[{"role": "user", "content": "What was the Golden State Valkyries' WNBA record on May 8 and May 10, 2026?"}]

response = client.responses.create(
    model="gpt-6-luna",
    tools=tools,
    reasoning={"summary": "auto"},
    input=messages
)
show(response, "Call 1")

messages += response.output

for item in response.output:
    if item.type == "function_call":
        args = json.loads(item.arguments)
        results = get_record(args["team"], games=games, start_date=args["start_date"], end_date=args["end_date"])
        print(results)
        messages.append({"type": "function_call_output", "call_id": item.call_id, "output": json.dumps(results)})

response = client.responses.create(
    model="gpt-6-luna",
    tools=tools,
    reasoning={"summary": "auto"},
    input=messages
)
show(response, "Call 2")