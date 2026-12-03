"""Flask version of THE CONSEQUENCE, using the existing story functions."""

from __future__ import annotations

import ast
import json
import os
import secrets
from pathlib import Path

from flask import Flask, abort, redirect, render_template, session, url_for


ROOT = Path(__file__).resolve().parent
SOURCE_GAME = ROOT.parent / "THE_CONSEQUENCE_HUD_OVERLAP_FIXED (1)" / "the_consequence.py"
SAVE_DIR = ROOT / "instance" / "saves"
SAVE_DIR.mkdir(parents=True, exist_ok=True)

app = Flask(__name__)
app.secret_key = os.environ.get("THE_CONSEQUENCE_SECRET", "local-the-consequence-web-key")
app.config["SESSION_COOKIE_HTTPONLY"] = True
app.config["SESSION_COOKIE_SAMESITE"] = "Lax"


STORY_FUNCTIONS = {
    "add_lines", "make_line", "choice", "queue_choice", "apply_stats",
    "day1", "day2", "day2_branch", "day3", "day3_branch",
    "day4", "day4_branch", "ending", "finish_day", "select_choice",
}


def load_story_code() -> list[ast.AST]:
    """Load only the story and game-flow functions; never initialize Pygame."""
    if not SOURCE_GAME.is_file():
        raise RuntimeError(f"Không tìm thấy game gốc: {SOURCE_GAME}")
    source = SOURCE_GAME.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(SOURCE_GAME))
    selected = []
    for node in tree.body:
        if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)) and node.name in STORY_FUNCTIONS:
            selected.append(node)
        elif isinstance(node, ast.Assign) and any(
            isinstance(target, ast.Name) and target.id == "NPC_DIALOGUES"
            for target in node.targets
        ):
            selected.append(node)
    return selected


STORY_NODES = load_story_code()
FOUND_FUNCTIONS = {node.name for node in STORY_NODES if isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef))}
if FOUND_FUNCTIONS != STORY_FUNCTIONS:
    missing = ", ".join(sorted(STORY_FUNCTIONS - FOUND_FUNCTIONS))
    raise RuntimeError(f"Thiếu hàm kịch bản trong game gốc: {missing}")
if not any(isinstance(node, ast.Assign) and any(
    isinstance(target, ast.Name) and target.id == "NPC_DIALOGUES" for target in node.targets
) for node in STORY_NODES):
    raise RuntimeError("Không tìm thấy lời thoại nhân vật trong game gốc.")


def engine_for(state: dict) -> dict:
    namespace = {"state": state}
    module = ast.Module(body=STORY_NODES, type_ignores=[])
    exec(compile(module, str(SOURCE_GAME), "exec"), namespace)
    return namespace


def save_path() -> Path:
    sid = session.get("save_id")
    if not sid:
        sid = secrets.token_urlsafe(24)
        session["save_id"] = sid
    return SAVE_DIR / f"{sid}.json"


def read_save() -> dict | None:
    path = save_path()
    try:
        data = json.loads(path.read_text(encoding="utf-8"))
        if not isinstance(data, dict) or data.get("scene") not in {"story", "choice", "ending", "explore"}:
            return None
        return data
    except (OSError, UnicodeDecodeError, json.JSONDecodeError):
        return None


def write_save(state: dict) -> None:
    path = save_path()
    path.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")


def initial_state() -> dict:
    return {
        "scene": "menu",
        "day": 1,
        "line": 0,
        "stats": {"Empathy": 0, "Professionalism": 0, "Trust": 0, "Outcome": 0},
        "history": [],
        "choice_taken": {},
    }


@app.get("/")
def index():
    state = read_save()
    if state:
        if state.get("scene") == "explore":
            dialogues = engine_for(state)["NPC_DIALOGUES"]
            return render_template("game.html", state=state, has_save=True,
                                   npc_dialogues=dialogues)
        return render_template("game.html", state=state, has_save=True)
    return render_template("game.html", state=initial_state(), has_save=False)


@app.get("/menu")
def show_menu():
    return render_template("game.html", state=initial_state(), has_save=read_save() is not None)


@app.post("/start")
def start():
    state = initial_state()
    engine_for(state)["day1"]()
    write_save(state)
    return redirect(url_for("index"))


@app.post("/continue")
def continue_game():
    if not read_save():
        return redirect(url_for("index"))
    return redirect(url_for("index"))


@app.post("/advance")
def advance():
    state = read_save()
    if not state or state.get("scene") != "story":
        return redirect(url_for("index"))
    state["line"] = int(state.get("line", 0)) + 1
    lines = state.get("lines", [])
    if state["line"] >= len(lines):
        engine = engine_for(state)
        pending = state.pop("pending_choice", None)
        if pending:
            engine["choice"](*pending)
        else:
            engine["finish_day"](int(state.get("day", 1)))
    write_save(state)
    return redirect(url_for("index"))


@app.post("/choose/<int:index>")
def choose(index: int):
    state = read_save()
    options = state.get("options", []) if state else []
    if not state or state.get("scene") != "choice" or not 0 <= index < len(options):
        abort(400)
    engine_for(state)["select_choice"](index)
    write_save(state)
    return redirect(url_for("index"))


@app.post("/explore")
def explore():
    state = read_save()
    if not state or state.get("scene") != "story":
        return redirect(url_for("index"))
    state["scene"] = "explore"
    state["npc_message"] = ""
    write_save(state)
    return redirect(url_for("index"))


@app.post("/talk/<int:index>")
def talk(index: int):
    state = read_save()
    if not state or state.get("scene") != "explore":
        return redirect(url_for("index"))
    dialogues = engine_for(state)["NPC_DIALOGUES"]
    people = list(dialogues.items())
    if not 0 <= index < len(people):
        abort(400)
    state["npc_message"] = {"speaker": people[index][0], "text": people[index][1]}
    write_save(state)
    return redirect(url_for("index"))


@app.post("/return-story")
def return_story():
    state = read_save()
    if state and state.get("scene") == "explore":
        state["scene"] = "story"
        state["npc_message"] = ""
        write_save(state)
    return redirect(url_for("index"))


@app.post("/menu")
def menu():
    return redirect(url_for("show_menu"))


@app.post("/delete-save")
def delete_save():
    path = save_path()
    path.unlink(missing_ok=True)
    session.pop("save_id", None)
    return redirect(url_for("index"))


if __name__ == "__main__":
    import threading
    import webbrowser

    threading.Timer(1.0, lambda: webbrowser.open("http://127.0.0.1:5000")).start()
    app.run(host="127.0.0.1", port=5000, debug=False)
