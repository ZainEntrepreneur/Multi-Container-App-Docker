from flask import Flask, jsonify
import mysql.connector
from mysql.connector import Error
import os
import time

app = Flask(__name__)

def get_db_connection():
    retries = 5
    while retries > 0:
        try:
            conn = mysql.connector.connect(
                host=os.environ.get('DB_HOST', 'db'),
                user=os.environ.get('DB_USER', 'root'),
                password=os.environ.get('DB_PASSWORD', 'password'),
                database=os.environ.get('DB_NAME', 'mydb')
            )
            if conn.is_connected():
                return conn
        except Error as e:
            retries -= 1
            time.sleep(3)
    return None

@app.route('/')
def index():
    return '''
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>Flask + MySQL | Docker Compose</title>
        <style>
            * { margin: 0; padding: 0; box-sizing: border-box; }

            body {
                font-family: 'Segoe UI', sans-serif;
                background: linear-gradient(135deg, #1a1a2e, #16213e, #0f3460);
                min-height: 100vh;
                display: flex;
                align-items: center;
                justify-content: center;
                color: white;
            }

            .card {
                background: rgba(255, 255, 255, 0.05);
                border: 1px solid rgba(255, 255, 255, 0.1);
                backdrop-filter: blur(10px);
                border-radius: 20px;
                padding: 50px 60px;
                max-width: 680px;
                width: 90%;
                text-align: center;
                box-shadow: 0 25px 50px rgba(0, 0, 0, 0.4);
            }

            h1 {
                font-size: 2.4rem;
                font-weight: 700;
                margin-bottom: 16px;
                background: linear-gradient(90deg, #63b3ed, #b794f4);
                -webkit-background-clip: text;
                -webkit-text-fill-color: transparent;
            }

            .description {
                font-size: 1rem;
                color: rgba(255,255,255,0.65);
                line-height: 1.8;
                margin-bottom: 36px;
            }

            .tags {
                display: flex;
                justify-content: center;
                gap: 10px;
                flex-wrap: wrap;
                margin-bottom: 36px;
            }

            .tag {
                background: rgba(255,255,255,0.08);
                border: 1px solid rgba(255,255,255,0.15);
                padding: 6px 16px;
                border-radius: 20px;
                font-size: 13px;
                color: rgba(255,255,255,0.75);
            }

            .btn {
                display: inline-block;
                background: linear-gradient(90deg, #4299e1, #805ad5);
                color: white;
                text-decoration: none;
                padding: 14px 36px;
                border-radius: 50px;
                font-size: 15px;
                font-weight: 600;
                letter-spacing: 0.5px;
                transition: opacity 0.2s, transform 0.2s;
                box-shadow: 0 8px 20px rgba(66, 153, 225, 0.35);
            }

            .btn:hover {
                opacity: 0.88;
                transform: translateY(-2px);
            }

            .footer {
                margin-top: 36px;
                font-size: 12px;
                color: rgba(255,255,255,0.3);
            }
        </style>
    </head>
    <body>
        <div class="card">
            <h1>Multi-Container App</h1>
            <p class="description">
                A beginner-friendly project that connects a <strong style="color:#63b3ed">Flask</strong> web application
                to a <strong style="color:#b794f4">MySQL</strong> database using
                <strong style="color:#68d391">Docker Compose</strong> — all running in isolated containers
                that communicate over a shared network.
            </p>
            <div class="tags">
                <span class="tag">🐳 Docker Compose</span>
                <span class="tag">🐍 Flask</span>
                <span class="tag">🗄️ MySQL</span>
                <span class="tag">🔰 Beginner</span>
            </div>
            <a href="/users" class="btn">View Users from Database →</a>
            <div class="footer">Running inside Docker · Flask + MySQL · Multi-Container</div>
            <div class="footer">#ZainEntrepreneur</div>
        </div>
    </body>
    </html>
    '''

@app.route('/users')
def get_users():
    conn = get_db_connection()
    if conn is None:
        return jsonify({"error": "Could not connect to the database. Please try again."}), 500
    try:
        cursor = conn.cursor(dictionary=True)
        cursor.execute('SELECT * FROM users')
        users = cursor.fetchall()
        return jsonify(users)
    except Error as e:
        return jsonify({"error": str(e)}), 500
    finally:
        conn.close()

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000, debug=True)