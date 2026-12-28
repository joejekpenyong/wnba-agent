games = [
    {'away': 'CON', 'home': 'NYL', 'away_score': 75, 'home_score': 106, 'date': '2026-05-08'},
    {'away': 'GSV', 'home': 'SEA', 'away_score': 91, 'home_score': 80, 'date': '2026-05-08'},
    {'away': 'WAS', 'home': 'TOR', 'away_score': 68, 'home_score': 65, 'date': '2026-05-08'},
    {'away': 'DAL', 'home': 'IND', 'away_score': 107, 'home_score': 104, 'date': '2026-05-09'},
    {'away': 'PHX', 'home': 'LVA', 'away_score': 99, 'home_score': 66, 'date': '2026-05-09'},
    {'away': 'ATL', 'home': 'MIN', 'away_score': 91, 'home_score': 90, 'date': '2026-05-09'},
    {'away': 'CHI', 'home': 'POR', 'away_score': 98, 'home_score': 83, 'date': '2026-05-09'},
    {'away': 'PHX', 'home': 'GSV', 'away_score': 79, 'home_score': 95, 'date': '2026-05-10'},
    {'away': 'LVA', 'home': 'LAS', 'away_score': 105, 'home_score': 78, 'date': '2026-05-10'},
    {'away': 'NYL', 'home': 'WAS', 'away_score': 98, 'home_score': 93, 'date': '2026-05-10'},
    {'away': 'ATL', 'home': 'DAL', 'away_score': 77, 'home_score': 72, 'date': '2026-05-12'},
    {'away': 'MIN', 'home': 'PHX', 'away_score': 88, 'home_score': 84, 'date': '2026-05-12'},
    {'away': 'NYL', 'home': 'POR', 'away_score': 96, 'home_score': 98, 'date': '2026-05-12'},
    {'away': 'LVA', 'home': 'CON', 'away_score': 98, 'home_score': 69, 'date': '2026-05-13'},
    {'away': 'CHI', 'home': 'GSV', 'away_score': 69, 'home_score': 63, 'date': '2026-05-13'},
    {'away': 'IND', 'home': 'LAS', 'away_score': 87, 'home_score': 78, 'date': '2026-05-13'},
    {'away': 'SEA', 'home': 'TOR', 'away_score': 73, 'home_score': 86, 'date': '2026-05-13'},
    {'away': 'MIN', 'home': 'DAL', 'away_score': 90, 'home_score': 86, 'date': '2026-05-14'},
    {'away': 'NYL', 'home': 'POR', 'away_score': 100, 'home_score': 82, 'date': '2026-05-14'}
]

teams = ['CON', 'NYL', 'GSV', 'SEA', 'WAS', 'TOR', 'DAL', 'IND', 'PHX', 'LVA', 'ATL', 'MIN', 'CHI', 'POR', 'LAS']

def get_record(team, games, start_date=None, end_date=None):
    if team not in teams:
        return {'error': f"Unknown team name: {team}. Valid team names: {teams}"}
    wins = 0
    losses = 0
    for game in games:
        if start_date is not None and game['date'] < start_date:
            continue
        if end_date is not None and game['date'] > end_date:
            continue
        if game['home'] == team:
            if game['home_score'] > game['away_score']:
                wins += 1
            elif game['away_score'] > game['home_score']:
                losses += 1
        if game['away'] == team:
            if game['away_score'] > game['home_score']:
                wins += 1
            elif game['home_score'] > game['away_score']:
                losses += 1
    return {'wins': wins, 'losses': losses}

assert get_record('GSV', games) == {'wins': 2, 'losses': 1}
assert 'error' in get_record('XYZ', games).keys()
assert get_record('GSV', games, start_date="2026-05-08", end_date="2026-05-10") == {"wins": 2, "losses": 0}
assert get_record('GSV', games, start_date="2026-05-13", end_date="2026-05-13") == {"wins": 0, "losses": 1}
print("All tests passed!")

def get_head_to_head(team1, team2, games):
    unknown = [team for team in [team1, team2] if team not in teams]
    if unknown:
        return {'error': f"Unknown team name(s): {unknown}. Valid team names: {teams}"}
    if team1 == team2:
            return {'error': f"team1 and team2 must be different, but both were '{team1}'. For one team's overall record, use get_record."}
    head_to_head_games = [game for game in games if (game['away'] == team1 and game['home'] == team2) or (game['away'] == team2 and game['home'] == team1)]
    wins_team1 = 0
    wins_team2 = 0
    for game in head_to_head_games:
        if game['away'] == team1 and game['away_score'] > game['home_score']:
            wins_team1 += 1
        elif game['home'] == team1 and game['home_score'] > game['away_score']:
            wins_team1 += 1
        elif game['away'] == team2 and game['away_score'] > game['home_score']:
            wins_team2 += 1
        elif game['home'] == team2 and game['home_score'] > game['away_score']:
            wins_team2 += 1

    return {team1: wins_team1, team2: wins_team2}

assert get_head_to_head('GSV', 'SEA', games) == {'GSV': 1, 'SEA': 0}
assert 'error' in get_head_to_head('XYZ', 'SEA', games).keys()
assert get_head_to_head('GSV', 'MIN', games) == {'GSV': 0, 'MIN': 0}
assert get_head_to_head('GSV', 'CHI', games) == {'GSV': 0, 'CHI': 1}
assert 'error' in get_head_to_head('GSV', 'GSV', games).keys()
assert 'Unknown' in get_head_to_head('GST', 'GST', games)['error']
print("All tests passed!")


def get_records_by_opponent(team, opponents, games):
    if team not in teams:
        return {'error': f"Unknown team name: {team}. Valid team names: {teams}"}
    records = {}
    for opponent in opponents:
        if opponent == team:
            continue
        records[opponent] = get_head_to_head(team, opponent, games)
    return records

assert get_records_by_opponent('GSV', ['SEA', 'PHX', 'CHI', 'MIN'], games) == {'SEA': {'GSV': 1, 'SEA': 0}, 'PHX': {'GSV': 1, 'PHX': 0}, 'CHI': {'GSV': 0, 'CHI': 1}, 'MIN': {'GSV': 0, 'MIN': 0}}
assert get_records_by_opponent('GSV', ['SEA', 'XYZ', 'CHI'], games) == {'SEA': {'GSV': 1, 'SEA': 0}, 'XYZ': {'error': "Unknown team name(s): ['XYZ']. Valid team names: ['CON', 'NYL', 'GSV', 'SEA', 'WAS', 'TOR', 'DAL', 'IND', 'PHX', 'LVA', 'ATL', 'MIN', 'CHI', 'POR', 'LAS']"}, 'CHI': {'GSV': 0, 'CHI': 1}}
assert get_records_by_opponent('XYZ', ['SEA', 'PHX', 'CHI'], games) == {'error': "Unknown team name: XYZ. Valid team names: ['CON', 'NYL', 'GSV', 'SEA', 'WAS', 'TOR', 'DAL', 'IND', 'PHX', 'LVA', 'ATL', 'MIN', 'CHI', 'POR', 'LAS']"}
assert get_records_by_opponent('GSV', ['MIN', 'GSV', 'SEA'], games) == {'MIN': {'GSV': 0, 'MIN': 0}, 'SEA': {'GSV': 1, 'SEA': 0}}
print("All tests passed!")