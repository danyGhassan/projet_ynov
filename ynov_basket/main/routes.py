from flask import Blueprint, render_template, redirect, url_for, request, flash, current_app
from ..auth.decorators import login_required
from ..services.balldontlie import api_get
from ..utils.dates import fmt_date

main_bp = Blueprint("main", __name__)

@main_bp.route("/")
@login_required
def home():
    return redirect(url_for("main.players"))

@main_bp.route("/players")
@login_required
def players():
    per_page = max(1, min(100, int(request.args.get("per_page", 25))))
    cursor = request.args.get("cursor")
    search = request.args.get("search")

    params = {"per_page": per_page}
    if cursor: params["cursor"] = cursor
    if search: params["search"] = search

    data, err = api_get("/players", params)
    players_list = []
    next_cursor = prev_cursor = None
    if err:
        flash(err, "danger")
    elif data:
        players_list = data.get("data", [])
        meta = data.get("meta", {})
        next_cursor = meta.get("next_cursor")
        prev_cursor = request.args.get("prev_cursor")

    return render_template(
        "players.html",
        title=f"Joueurs – {current_app.config['APP_NAME']}",
        active="players",
        players=players_list, per_page=per_page,
        next_cursor=next_cursor, prev_cursor=prev_cursor
    )

@main_bp.route("/players/<int:player_id>")
@login_required
def player_detail(player_id: int):
    data, err = api_get(f"/players/{player_id}")
    if err or not data:
        flash(err or "Joueur introuvable.", "danger")
        return redirect(url_for("main.players"))
    player = data.get("data") or data
    team = player.get("team", {})
    player_obj = {**player, "team": team}
    return render_template(
        "player_detail.html",
        title=f"{player_obj['first_name']} {player_obj['last_name']} – {current_app.config['APP_NAME']}",
        active="players", player=player_obj
    )

@main_bp.route("/teams")
@login_required
def teams():
    data, err = api_get("/teams")
    teams_list = []
    if err:
        flash(err, "danger")
    elif data:
        teams_list = data.get("data", data)
    return render_template(
        "teams.html", title=f"Équipes – {current_app.config['APP_NAME']}",
        active="teams", teams=teams_list
    )

@main_bp.route("/teams/<int:team_id>")
@login_required
def team_detail(team_id: int):
    data_team, err_team = api_get(f"/teams/{team_id}")
    if err_team or not data_team:
        flash(err_team or "Équipe introuvable.", "danger")
        return redirect(url_for("main.teams"))
    team = data_team.get("data") or data_team

    cursor = request.args.get("cursor")
    params = {"per_page": 100, "team_ids[]": team_id}
    if cursor: params["cursor"] = cursor

    data_players, err_players = api_get("/players", params)
    players_list = []
    next_cursor = prev_cursor = None
    if not err_players and data_players:
        players_list = data_players.get("data", [])
        meta = data_players.get("meta", {})
        next_cursor = meta.get("next_cursor")
        prev_cursor = request.args.get("prev_cursor")

    return render_template(
        "team_detail.html",
        title=f"{team.get('full_name','Équipe')} – {current_app.config['APP_NAME']}",
        active="teams", team=team, players=players_list,
        next_cursor=next_cursor, prev_cursor=prev_cursor
    )

@main_bp.route("/games")
@login_required
def games():
    per_page = max(1, min(100, int(request.args.get("per_page", 25))))
    cursor = request.args.get("cursor")
    season = request.args.get("season")
    start_date = request.args.get("start_date")
    end_date = request.args.get("end_date")

    params = {"per_page": per_page}
    if cursor: params["cursor"] = cursor
    if season: params.setdefault("seasons[]", season)
    if start_date: params["start_date"] = start_date
    if end_date: params["end_date"] = end_date

    data, err = api_get("/games", params)
    games_list = []
    next_cursor = prev_cursor = None
    if err:
        flash(err, "danger")
    elif data:
        for g in data.get("data", []):
            g["date_fmt"] = fmt_date(g.get("date") or g.get("datetime"))
            games_list.append(g)
        meta = data.get("meta", {})
        next_cursor = meta.get("next_cursor")
        prev_cursor = request.args.get("prev_cursor")

    return render_template(
        "games.html",
        title=f"Matchs – {current_app.config['APP_NAME']}",
        active="games",
        games=games_list, per_page=per_page,
        next_cursor=next_cursor, prev_cursor=prev_cursor
    )

@main_bp.route("/games/<int:game_id>")
@login_required
def game_detail(game_id: int):
    data, err = api_get(f"/games/{game_id}")
    if err or not data:
        flash(err or "Match introuvable.", "danger")
        return redirect(url_for("main.games"))
    game = data.get("data") or data
    date_fmt = fmt_date(game.get("date") or game.get("datetime"))
    return render_template(
        "game_detail.html",
        title=f"Match {game.get('home_team',{}).get('abbreviation','?')} vs {game.get('visitor_team',{}).get('abbreviation','?')} – {current_app.config['APP_NAME']}",
        active="games", game=game, date_fmt=date_fmt
    )
