import os
import sqlite3
from flask import Flask, render_template, request, jsonify, g
from datetime import datetime
from uuid import uuid4

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, 'database.db')

app = Flask(__name__)

# -------------------------
# Database Helpers
# -------------------------

def get_db():
    if 'db' not in g:
        g.db = sqlite3.connect(
            DATABASE_PATH,
            detect_types=sqlite3.PARSE_DECLTYPES,
        )
        g.db.row_factory = sqlite3.Row
    return g.db

@app.teardown_appcontext
def close_db(exception):
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    db = sqlite3.connect(DATABASE_PATH)
    cur = db.cursor()
    cur.execute(
        '''
        CREATE TABLE IF NOT EXISTS results (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            player_name TEXT NOT NULL,
            game_name TEXT NOT NULL,
            score INTEGER NOT NULL,
            time_taken REAL NOT NULL,
            mistakes INTEGER NOT NULL,
            session_id TEXT,
            played_at TEXT NOT NULL DEFAULT (datetime('now'))
        );
        '''
    )
    cur.execute('CREATE INDEX IF NOT EXISTS idx_results_player ON results(player_name);')
    cur.execute('CREATE INDEX IF NOT EXISTS idx_results_session ON results(session_id);')
    db.commit()
    db.close()

# Ensure DB exists on startup
os.makedirs(BASE_DIR, exist_ok=True)
init_db()


# -------------------------
# Pages
# -------------------------

@app.route('/')
def index():
    return render_template('index.html')


@app.route('/modules')
def modules():
    return render_template('modules.html')


@app.route('/dyslexia/level1')
def dyslexia_level1():
    return render_template('dyslexia_level1.html')


@app.route('/dyslexia/level1/game1')
def dyslexia_game1():
    return render_template('game1.html')


@app.route('/dyslexia/level1/game2')
def dyslexia_game2():
    return render_template('game2.html')


@app.route('/dyslexia/level1/game3')
def dyslexia_game3():
    return render_template('game3.html')


@app.route('/dyslexia/level1/summary')
def dyslexia_summary():
    return render_template('summary.html')


# -------------------------
# API Endpoints
# -------------------------

@app.post('/submit_result')
def submit_result():
    data = request.get_json(silent=True) or {}
    required = ['player_name', 'game_name', 'score', 'time_taken', 'mistakes']
    missing = [k for k in required if k not in data]
    if missing:
        return jsonify({'ok': False, 'error': f'Missing fields: {", ".join(missing)}'}), 400

    player_name = str(data['player_name']).strip()
    game_name = str(data['game_name']).strip()
    try:
        score = int(data['score'])
        mistakes = int(data['mistakes'])
        time_taken = float(data['time_taken'])
    except (ValueError, TypeError):
        return jsonify({'ok': False, 'error': 'Invalid numeric values'}), 400

    session_id = str(data.get('session_id') or uuid4())

    db = get_db()
    db.execute(
        'INSERT INTO results (player_name, game_name, score, time_taken, mistakes, session_id, played_at)\n         VALUES (?, ?, ?, ?, ?, ?, ?)',
        (player_name, game_name, score, time_taken, mistakes, session_id, datetime.utcnow().isoformat()),
    )
    db.commit()

    # Return simple cumulative snapshot
    cur = db.execute(
        'SELECT COUNT(*) AS games, SUM(score) AS total_score,\n                SUM(time_taken) AS total_time, SUM(mistakes) AS total_mistakes\n         FROM results WHERE player_name = ?',
        (player_name,),
    )
    row = cur.fetchone()
    return jsonify({
        'ok': True,
        'session_id': session_id,
        'player_name': player_name,
        'games_played': int(row['games'] or 0),
        'total_score': int(row['total_score'] or 0),
        'total_time': float(row['total_time'] or 0.0),
        'total_mistakes': int(row['total_mistakes'] or 0),
    })


@app.get('/get_progress')
def get_progress():
    player_name = request.args.get('player_name', '').strip()
    if not player_name:
        return jsonify({'ok': False, 'error': 'player_name is required'}), 400

    db = get_db()
    # Summary
    cur = db.execute(
        'SELECT COUNT(*) AS games, SUM(score) AS total_score,\n                SUM(time_taken) AS total_time, SUM(mistakes) AS total_mistakes\n         FROM results WHERE player_name = ?',
        (player_name,),
    )
    summary = cur.fetchone()

    # Per-game breakdown ordered by most recent
    cur = db.execute(
        'SELECT game_name, score, time_taken, mistakes, played_at, session_id\n         FROM results WHERE player_name = ? ORDER BY played_at DESC',
        (player_name,),
    )
    rows = [dict(r) for r in cur.fetchall()]

    total_score = int(summary['total_score'] or 0)
    games_played = int(summary['games'] or 0)

    # Simple star calculation: 1 star per 5 points, max 5
    stars = min(5, total_score // 5)

    return jsonify({
        'ok': True,
        'player_name': player_name,
        'games_played': games_played,
        'total_score': total_score,
        'total_time': float(summary['total_time'] or 0.0),
        'total_mistakes': int(summary['total_mistakes'] or 0),
        'stars': stars,
        'entries': rows,
    })


@app.post('/reset_progress')
def reset_progress():
    data = request.get_json(silent=True) or {}
    player_name = str(data.get('player_name', '')).strip()
    if not player_name:
        return jsonify({'ok': False, 'error': 'player_name is required'}), 400

    db = get_db()
    db.execute('DELETE FROM results WHERE player_name = ?', (player_name,))
    db.commit()

    return jsonify({'ok': True, 'message': f'Progress reset for {player_name}'})


# -------------------------
# Analytics Placeholders (pandas/matplotlib)
# -------------------------

def analyze_scores(player_name: str):
    """Placeholder: Analyze scores with pandas. Returns dict summary.
    This is not used yet but ready for future integration."""
    try:
        import pandas as pd
    except Exception:
        return {'ok': False, 'error': 'pandas not installed'}

    db = sqlite3.connect(DATABASE_PATH)
    df = pd.read_sql_query(
        'SELECT player_name, game_name, score, time_taken, mistakes, played_at FROM results WHERE player_name = ?',
        db,
        params=(player_name,),
    )
    db.close()
    if df.empty:
        return {'ok': True, 'message': 'No data for player', 'summary': {}}
    summary = {
        'avg_score': float(df['score'].mean()),
        'median_score': float(df['score'].median()),
        'avg_time': float(df['time_taken'].mean()),
        'avg_mistakes': float(df['mistakes'].mean()),
        'games': int(len(df)),
    }
    return {'ok': True, 'summary': summary}


def generate_progress_chart(player_name: str):
    """Placeholder: Generate a simple progress chart with matplotlib.
    Saves to static/images/progress_<player>.png and returns relative path."""
    try:
        import pandas as pd
        import matplotlib.pyplot as plt
    except Exception:
        return None

    db = sqlite3.connect(DATABASE_PATH)
    df = pd.read_sql_query(
        'SELECT played_at, score FROM results WHERE player_name = ? ORDER BY played_at ASC',
        db,
        params=(player_name,),
    )
    db.close()
    if df.empty:
        return None

    try:
        plt.figure(figsize=(6, 3))
        plt.plot(pd.to_datetime(df['played_at']), df['score'], marker='o')
        plt.title(f'Score Trend for {player_name}')
        plt.xlabel('Session Time')
        plt.ylabel('Score')
        plt.tight_layout()
        os.makedirs(os.path.join(BASE_DIR, 'static', 'images'), exist_ok=True)
        filename = f'progress_{player_name.replace(" ", "_")}.png'
        out_path = os.path.join('static', 'images', filename)
        plt.savefig(os.path.join(BASE_DIR, out_path))
        plt.close()
        return '/' + out_path
    except Exception:
        return None


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)
