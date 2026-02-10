# Training plan model
from datetime import datetime, timedelta
from typing import List, Dict, Optional
from .exercise import ExerciseSet


class WorkoutSession:
    """Represents a single workout session in a training plan."""
    
    def __init__(self,
                 id: Optional[int] = None,
                 name: str = "",
                 description: str = "",
                 exercises: List[ExerciseSet] = None,
                 duration_minutes: int = 60,
                 day_of_week: int = 0,  # 0=Monday, 6=Sunday
                 created_at: datetime = None,
                 updated_at: datetime = None):
        
        self.id = id
        self.name = name
        self.description = description
        self.exercises = exercises or []
        self.duration_minutes = duration_minutes
        self.day_of_week = day_of_week  # 0=Monday, 6=Sunday
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def add_exercise(self, exercise_set: ExerciseSet):
        """Add an exercise to the workout session."""
        self.exercises.append(exercise_set)
    
    def remove_exercise(self, exercise_id: int):
        """Remove an exercise from the workout session by its exercise ID."""
        self.exercises = [ex for ex in self.exercises if ex.exercise_id != exercise_id]
    
    def get_total_exercises(self) -> int:
        """Get the total number of exercises in the session."""
        return len(self.exercises)
    
    def get_total_sets(self) -> int:
        """Get the total number of sets in the session."""
        return sum(ex.sets for ex in self.exercises)
    
    def to_dict(self) -> dict:
        """Convert workout session to dictionary representation."""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'exercises': [ex.to_dict() for ex in self.exercises],
            'duration_minutes': self.duration_minutes,
            'day_of_week': self.day_of_week,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'total_exercises': self.get_total_exercises(),
            'total_sets': self.get_total_sets()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create workout session from dictionary representation."""
        exercises_data = data.get('exercises', [])
        exercises = [ExerciseSet.from_dict(ex_data) for ex_data in exercises_data]
        
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            description=data.get('description', ''),
            exercises=exercises,
            duration_minutes=data.get('duration_minutes', 60),
            day_of_week=data.get('day_of_week', 0),
            created_at=datetime.fromisoformat(data.get('created_at')) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data.get('updated_at')) if data.get('updated_at') else datetime.now()
        )


class TrainingPlan:
    """Represents a complete training plan."""
    
    def __init__(self,
                 id: Optional[int] = None,
                 name: str = "",
                 description: str = "",
                 sessions: List[WorkoutSession] = None,
                 duration_weeks: int = 4,
                 athlete_id: int = None,
                 created_at: datetime = None,
                 updated_at: datetime = None):
        
        self.id = id
        self.name = name
        self.description = description
        self.sessions = sessions or []
        self.duration_weeks = duration_weeks
        self.athlete_id = athlete_id
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def add_session(self, session: WorkoutSession):
        """Add a workout session to the training plan."""
        self.sessions.append(session)
    
    def remove_session(self, session_id: int):
        """Remove a workout session from the training plan."""
        self.sessions = [s for s in self.sessions if s.id != session_id]
    
    def get_total_sessions(self) -> int:
        """Get the total number of sessions in the plan."""
        return len(self.sessions)
    
    def get_total_workout_days_per_week(self) -> int:
        """Get the average number of workout days per week."""
        if not self.sessions:
            return 0
        
        # Count unique days of the week that have workouts
        days_with_workouts = set(session.day_of_week for session in self.sessions)
        return len(days_with_workouts)
    
    def get_start_date(self) -> datetime:
        """Get the calculated start date for the plan."""
        # Assuming plan starts today
        return datetime.now().date()
    
    def get_end_date(self) -> datetime:
        """Get the calculated end date for the plan."""
        start_date = self.get_start_date()
        end_date = start_date + timedelta(weeks=self.duration_weeks)
        return end_date
    
    def to_dict(self) -> dict:
        """Convert training plan to dictionary representation."""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'sessions': [session.to_dict() for session in self.sessions],
            'duration_weeks': self.duration_weeks,
            'athlete_id': self.athlete_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'total_sessions': self.get_total_sessions(),
            'workout_days_per_week': self.get_total_workout_days_per_week(),
            'start_date': self.get_start_date().isoformat(),
            'end_date': self.get_end_date().isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create training plan from dictionary representation."""
        sessions_data = data.get('sessions', [])
        sessions = [WorkoutSession.from_dict(sess_data) for sess_data in sessions_data]
        
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            description=data.get('description', ''),
            sessions=sessions,
            duration_weeks=data.get('duration_weeks', 4),
            athlete_id=data.get('athlete_id'),
            created_at=datetime.fromisoformat(data.get('created_at')) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data.get('updated_at')) if data.get('updated_at') else datetime.now()
        )