## Fitness Tracker
A database-driven web application built with Flask and PostgreSQL that allows users to log and manage their workout sessions and exercises.

## Live App
https://fitness-tracker-k8un.onrender.com

## Features
- Log workout sessions with date, type, duration and notes
- Add exercises to each workout (name, sets, reps, weight)
- View all workouts on the home page
- Full CRUD functionality — create, read, update and delete workouts and exercises
- Clean, responsive UI styled with CSS

## Tech Stack
- **Backend:** Python, Flask, Flask-SQLAlchemy
- **Database:** PostgreSQL (hosted on Neon)
- **Frontend:** HTML, CSS, Jinja2 templates
- **Deployment:** Render
- **Version Control:** GitHub

## Database Schema
Workouts

| Column | Type |
|--------|------|
| id | Integer (PK) |
| date | Date |
| workout_type | String |
| duration_mins | Integer |
| notes | Text |

Exercises

| Column | Type |
|--------|------|
| id | Integer (PK) |
| name | String |
| sets | Integer |
| reps | Integer |
| weight_kg | Float |
| workout_id | Integer (FK → workouts.id) |

## Running Locally
1. Clone the repository:
git clone https://github.com/LilianAtaide/Module4_Project.git cd Module4_Project


2. Create and activate a virtual environment:
uv venv source .venv/bin/activate


3. Install dependencies:
uv pip install flask flask-sqlalchemy psycopg2-binary python-dotenv "psycopg[binary]" gunicorn


4. Create a `.env` file in the project root:
DATABASE_URL=your_neon_connection_string_here


5. Run the app:
uv run flask --app app run --debug


6. Open your browser at http://127.0.0.1:5000
## Author
Lilian Ataide
