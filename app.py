from flask import Flask, render_template, request, redirect, url_for
import os
from dotenv import load_dotenv
from flask_sqlalchemy import SQLAlchemy

load_dotenv()

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = os.environ.get('DATABASE_URL', 'sqlite:///workouts.db')
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

from models import Workout, Exercise

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    # Display all workouts ordered by date, most recent first.
    workouts = Workout.query.all()
    return render_template('index.html', workouts=workouts)

@app.route('/add', methods=['GET', 'POST'])
def add_workout():
    # Handle GET to show the form, POST to save a new workout to the database.
    if request.method == 'POST':
        date = request.form['date']
        workout_type = request.form['workout_type']
        duration_mins = int(request.form['duration_mins'])
        notes = request.form['notes']

        new_workout = Workout(
            date=date,
            workout_type=workout_type,
            duration_mins=duration_mins,
            notes=notes
        )
        db.session.add(new_workout)
        db.session.commit()
        return redirect(url_for('home'))

    return render_template('add_workout.html')

@app.route('/workout/<int:id>')
def view_workout(id):
    # Fetch a single workout by ID and display it with its exercises.
    workout = Workout.query.get_or_404(id)
    return render_template('view_workout.html', workout=workout)

@app.route('/edit/<int:id>', methods=['GET', 'POST'])
def edit_workout(id):
    # GET loads the workout into the edit form. POST updates the record and redirects home.
    workout = Workout.query.get_or_404(id)
    if request.method == 'POST':
        workout.workout_type = request.form['workout_type']
        workout.date = request.form['date']
        workout.duration_mins = int(request.form['duration_mins'])
        workout.notes = request.form['notes']
        db.session.commit()
        return redirect(url_for('home'))
    return render_template('edit_workout.html', workout=workout)

@app.route('/delete/<int:id>', methods=['POST'])
def delete_workout(id):
    # Delete the workout and all its linked exercises, then redirect home.
    workout = Workout.query.get_or_404(id)
    db.session.delete(workout)
    db.session.commit()
    return redirect(url_for('home'))

@app.route('/workout/<int:workout_id>/add_exercise', methods=['POST'])
def add_exercise(workout_id):
    # Add a new exercise to the specified workout and redirect back to the workout page.
    workout = Workout.query.get_or_404(workout_id)
    name = request.form['name']
    sets = int(request.form['sets']) if request.form['sets'] else None
    reps = int(request.form['reps']) if request.form['reps'] else None
    weight_kg = float(request.form['weight_kg']) if request.form['weight_kg'] else None

    new_exercise = Exercise(
        name=name,
        sets=sets,
        reps=reps,
        weight_kg=weight_kg,
        workout_id=workout.id
    )
    db.session.add(new_exercise)
    db.session.commit()
    return redirect(url_for('view_workout', id=workout_id))

@app.route('/exercise/delete/<int:exercise_id>', methods=['POST'])
def delete_exercise(exercise_id):
    # Delete a single exercise and redirect back to its parent workout page.
    exercise = Exercise.query.get_or_404(exercise_id)
    workout_id = exercise.workout_id
    db.session.delete(exercise)
    db.session.commit()
    return redirect(url_for('view_workout', id=workout_id))
