from app import db

class Workout(db.Model):
    __tablename__ = 'workouts'
    id = db.mapped_column(db.Integer, primary_key=True)
    date = db.mapped_column(db.Date, nullable=False)
    workout_type = db.mapped_column(db.String(100), nullable=False)
    duration_mins = db.mapped_column(db.Integer, nullable=False)
    notes = db.Column(db.Text)
    exercises = db.relationship('Exercise', back_populates='workout', cascade='all, delete-orphan')

    def __repr__(self):
        return f'<Workout {self.workout_type}>'

class Exercise(db.Model):
    __tablename__ = 'exercises'
    id = db.mapped_column(db.Integer, primary_key=True)
    name = db.mapped_column(db.String(100), nullable=False)
    sets = db.mapped_column(db.Integer)
    reps = db.mapped_column(db.Integer)
    weight_kg = db.mapped_column(db.Float)
    workout_id = db.mapped_column(db.Integer, db.ForeignKey('workouts.id'), nullable=False)
    workout = db.relationship('Workout', back_populates='exercises')

    def __repr__(self):
        return f'<Exercise {self.name}>'