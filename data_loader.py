import pandas as pd
def get_historical_data():
    return pd.read_csv('data/HistoricalEsportData.csv',parse_dates=[0])
def get_general_data():
    df=pd.read_csv('data/GeneralEsportData.csv')
    df['Genre'] = df['Genre'].str.replace('Game', '')
    df['Genre'] = df['Genre'].str.replace('Multiplayer Online Battle Arena', 'MOBA')
    df['Genre'] = df['Genre'].str.replace('First-Person Shooter', 'FPS')
    return df
descriptions_gen = {
    "Game": "Nazwa gry",
    "ReleaseDate": "Data wydania gry",
    "Genre": "Gatunek",
    "TotalEarnings": "Łączna suma nagród",
    "OfflineEarnings": "Suma nagród na eventach offline/lan",
    "PercentOffline": "Procent nagród z eventów offline",
    "TotalPlayers": "Liczba graczy, którzy otrzymali nagrodę",
    "TotalTournaments": "Liczba turniejów",
}
descriptions_hist = {
    'Date':"Data",
    "Game": "Nazwa gry",
    "Earnings": "Łączne nagrody w danym miesiącu",
    "Players": "Liczba graczy, którzy otrzymali nagrodę",
    "Tournaments": "Liczba turniejów",
}