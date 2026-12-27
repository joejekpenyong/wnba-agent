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

def get_record(team, games):
    if team not in teams:
        return {'error': f"Invalid team code: {team}. Valid team codes: {teams}"}
    wins = 0
    losses = 0
    for game in games:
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
assert get_record('CON', games) == {'wins': 0, 'losses': 2}
assert 'error' in get_record('XYZ', games).keys()
print("All tests passed!")

result = get_record('XYZ', games)
print(type(result))
print(result['error'])




# first find the games the team played in
    # that can be home or away
# if team is home, a win is home_score>away_score, and loss is away_score>home_score
# if team is away, a win is away_score>home_score, and loss is home_score>away_score
# add up wins and losses
# return wins and losses as a dict

