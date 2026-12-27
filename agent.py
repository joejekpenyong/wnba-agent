from dotenv import load_dotenv
from openai import OpenAI
from games import teams, get_record, get_head_to_head, get_records_by_opponent, games
import json

load_dotenv()
client = OpenAI()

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
            "description": "Get a WNBA team's win-loss records across all games played. Use this for a single team. To get head-to-head records between two teams, use get_head_to_head",
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "team": {
                        "type": "string",
                        "enum": teams,
                        "description": "The team whose record is needed"
                    },
                },
                "required": ["team"],
                "additionalProperties": False,
            },
        }
]

messages=[{"role": "user", "content": "What was the Golden State Valkyries' WNBA record from May 8 to May 14, 2026?"}]

response = client.responses.create(
    model="gpt-6-luna",
    tools=tools,
    reasoning={"summary": "auto"},
    input=messages
)

messages += response.output

for item in response.output:
    if item.type == "function_call":
        args = json.loads(item.arguments)
        results = get_record(args["team"], games=games)
        print(results)
        messages.append({"type": "function_call_output", "call_id": item.call_id, "output": json.dumps(results)})

response = client.responses.create(
    model="gpt-6-luna",
    tools=tools,
    reasoning={"summary": "auto"},
    input=messages
)

print(response.model_dump_json(indent=2))