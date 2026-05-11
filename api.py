import requests

BASE_URL = "https://api.mygameinteractive.com/api/specialforce"

def create_session():

    session = requests.Session()

    headers = {
        "User-Agent": "PostmanRuntime/7.43.0",
        "Accept": "application/json",
        "Connection": "keep-alive",
        "X-Requested-With": "XMLHttpRequest",
        "Referer": "https://api.mygameinteractive.com/",
        "Origin": "https://api.mygameinteractive.com",
    }

    # Refresh token/cookies
    session.get(
        f"{BASE_URL}/get_rank_token",
        headers=headers
    )

    return session, headers

# -----------------------------------
# DAILY RANK
# -----------------------------------

def get_daily_rank():

    session, headers = create_session()

    response = session.get(
        f"{BASE_URL}/clan_rank/daily",
        headers=headers
    )

    return response.json()

# -----------------------------------
# WEEKLY RANK
# -----------------------------------

def get_weekly_rank():

    session, headers = create_session()

    response = session.get(
        f"{BASE_URL}/clan_rank/weekly",
        headers=headers
    )

    return response.json()

# -----------------------------------
# MONTHLY RANK
# -----------------------------------

def get_monthly_rank():

    session, headers = create_session()

    response = session.get(
        f"{BASE_URL}/clan_rank/monthly",
        headers=headers
    )

    return response.json()

# -----------------------------------
# CUMULATIVE RANK
# -----------------------------------

def get_cumulative_rank():

    session, headers = create_session()

    response = session.get(
        f"{BASE_URL}/clan_rank/cumulative",
        headers=headers
    )

    return response.json()


# -----------------------------------
# DIFF RANK
# -----------------------------------
def get_clan_points():

    data = get_cumulative_rank()

    rankings = data["data"]["cumulative_data"]
    game_date = data["data"]["game_date"]

    clans = {}

    target_clans = [
        "TRGPH",
        "SEMPITERNITY",
        "eSport-PH"
    ]

    for clan in rankings:

        if clan["clan_name"] in target_clans:

            clans[clan["clan_name"]] = clan["clan_points"]

    return {
        "game_date": game_date,
        "clans": clans
    }