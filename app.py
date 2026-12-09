import os
import sqlite3
from flask import Flask, jsonify, redirect, render_template, request, url_for


def create_app(database=None):
    app = Flask(__name__)
    app.config['DATABASE'] = database or os.getenv('DATABASE_PATH', 'leave.db')

    def connect():
        db = sqlite3.connect(app.config['DATABASE'])
        db.row_factory = sqlite3.Row
        return db

    with connect() as db:
        db.execute('''CREATE TABLE IF NOT EXISTS leaves (
            id INTEGER PRIMARY KEY, employee TEXT NOT NULL,
            reason TEXT NOT NULL, days INTEGER NOT NULL,
            status TEXT DEFAULT 'Pending')''')

    @app.get('/')
    def index():
        with connect() as db:
            leaves = db.execute('SELECT * FROM leaves ORDER BY id DESC').fetchall()
        return render_template('index.html', leaves=leaves)

    @app.post('/leave')
    def submit():
        employee = request.form.get('employee', '').strip()
        reason = request.form.get('reason', '').strip()
        days = request.form.get('days', type=int)
        if not employee or not reason or days is None or not 1 <= days <= 30:
            return 'Invalid leave request', 400
        with connect() as db:
            db.execute('INSERT INTO leaves (employee, reason, days) VALUES (?, ?, ?)',
                       (employee, reason, days))
        return redirect(url_for('index'))

    @app.post('/leave/<int:leave_id>/<status>')
    def update(leave_id, status):
        if status not in ('Approved', 'Rejected'):
            return 'Invalid status', 400
        with connect() as db:
            result = db.execute('UPDATE leaves SET status=? WHERE id=?',
                                (status, leave_id))
            if not result.rowcount:
                return 'Not found', 404
        return redirect(url_for('index'))

    @app.get('/health')
    def health():
        try:
            with connect() as db:
                db.execute('SELECT 1 FROM leaves LIMIT 1').fetchone()
            return jsonify(status='healthy')
        except sqlite3.Error:
            return jsonify(status='unhealthy'), 503

    @app.get('/version')
    def version():
        return jsonify(version='1.0.0')

    return app


if __name__ == '__main__':
    create_app().run(host='0.0.0.0', port=8002)
