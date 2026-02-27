# 🐳 Multi-Container App — Flask + MySQL + Docker Compose

A beginner-friendly project that connects a **Flask** web application to a **MySQL** database using **Docker Compose** — all running in isolated containers that communicate over a shared network.

---

## 📁 Project Structure

```
Multi-Container-App-Docker/
├── .gitignore            # Ensures .env is never committed
├── docker-compose.yml    # Defines all services
├── flask-app/
│   ├── app.py            # Flask application
│   ├── Dockerfile        # Flask container build instructions
│   └── requirements.txt  # Python dependencies
└── mysql-init/
    └── init.sql          # Auto-runs on first DB startup
```

---

## ⚙️ Technologies Used

| Technology | Purpose |
|---|---|
| Docker & Docker Compose | Containerization & orchestration |
| Flask (Python) | Web framework / API |
| MySQL 8.0 | Relational database |
| mysql-connector-python | Flask ↔ MySQL communication |

---

## 🚀 Getting Started

### Prerequisites
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) installed and running
- Git

### 1. Clone the repository
```bash
git clone https://github.com/ZainEntrepreneur/Multi-Container-App-Docker.git
cd Multi-Container-App-Docker
```

### 2. Create your `.env` file
Create a `.env` file in the root folder with your own credentials:
```dotenv
DB_HOST=db
DB_USER=root
DB_PASSWORD=yourpassword
DB_NAME=mydb
MYSQL_ROOT_PASSWORD=yourpassword
```

> ⚠️ Make sure `DB_PASSWORD` and `MYSQL_ROOT_PASSWORD` are identical.

### 3. Build and run
```bash
docker compose up --build
```

### 4. Open in your browser
| URL | Description |
|---|---|
| http://localhost:5000/ | Homepage |
| http://localhost:5000/users | Returns all users as JSON |

---

## 🔧 Useful Commands

```bash
# Start in background (detached mode)
docker compose up -d

# Stop all containers
docker compose down

# Stop and delete all data (resets database)
docker compose down -v

# View live logs
docker compose logs -f

# View Flask logs only
docker compose logs web

# Open MySQL shell inside the container
docker compose exec db mysql -u root -p mydb
```

---

## 🗄️ Database

The database is automatically initialized on first run using `mysql-init/init.sql`, which creates a `users` table and inserts sample data:

| id | name | email |
|---|---|---|
| 1 | Alice Smith | alice@example.com |
| 2 | Bob Jones | bob@example.com |
| 3 | Carol White | carol@example.com |

---

## 🔐 Environment Variables

| Variable | Description |
|---|---|
| `DB_HOST` | MySQL service hostname (must be `db`) |
| `DB_USER` | MySQL username |
| `DB_PASSWORD` | MySQL password |
| `DB_NAME` | Database name |
| `MYSQL_ROOT_PASSWORD` | Must match `DB_PASSWORD` |

> ⚠️ Never commit your `.env` file. It is listed in `.gitignore` for your protection.

---

## 📖 How It Works

1. `docker compose up` starts both the `web` (Flask) and `db` (MySQL) containers
2. Both containers join a shared Docker network called `app-network`
3. Flask connects to MySQL using the service name `db` as the hostname
4. MySQL runs `init.sql` automatically on first startup to seed the database
5. A healthcheck ensures Flask only starts **after** MySQL is fully ready

---

## 🧩 API Endpoints

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Homepage |
| GET | `/users` | Returns all users from the database as JSON |

---

## 💡 Next Steps

- [ ] Add a `POST /users` endpoint to insert new users
- [ ] Add a `DELETE /users/<id>` endpoint
- [ ] Add phpMyAdmin as a third service for a database GUI
- [ ] Replace Flask dev server with a production WSGI server (Gunicorn)
- [ ] Add a frontend HTML form to submit new users

---

## 📄 License

This project is open source and available under the [MIT License](LICENSE).