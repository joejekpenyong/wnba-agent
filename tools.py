from games import teams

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
                        "description": "Last date to include as YYYY-MM-DD. Use null for no end limit."
                    },
                },
                "required": ["team", "start_date", "end_date"],
                "additionalProperties": False,
            },
        },
        {
            "type": "function",
            "name": "get_records_by_opponent",
            "description": (
                "Get one WNBA team's head-to-head record against each of several opponents, listed separately. "
                "Use this for three or more teams, such as a team's record against every playoff team. "
                "For just two teams, use get_head_to_head. For one team's overall record, use get_record. "
                "Covers all loaded games and can't filter by date."
            ),
            "strict": True,
            "parameters": {
                "type": "object",
                "properties": {
                    "team": {
                        "type": "string",
                        "enum": teams,
                        "description": "The main team"
                    },
                    "opponents": {
                        "type": "array",
                        "items": {"type": "string", "enum": teams},
                        "description": "The opponents to compare against, not including the main team"
                    },
                },
                "required": ["team", "opponents"],
                "additionalProperties": False,
            },
        },
]
