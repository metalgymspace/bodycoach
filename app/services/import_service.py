# Import service
import json
import csv
from pathlib import Path
from typing import List, Dict, Any
from ..models.athlete import Athlete
from ..models.exercise import Exercise
from ..models.plan import TrainingPlan
from ..models.diet import Food, Meal, DietPlan


class ImportService:
    """Service for importing data into the BodyCoach application."""
    
    def __init__(self):
        pass
    
    def import_athletes_from_json(self, file_path: str) -> List[Athlete]:
        """Import athletes from a JSON file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            athletes = []
            for athlete_data in data:
                athlete = Athlete.from_dict(athlete_data)
                athletes.append(athlete)
            
            return athletes
        except Exception as e:
            print(f"Error importing athletes from JSON: {e}")
            return []
    
    def import_exercises_from_json(self, file_path: str) -> List[Exercise]:
        """Import exercises from a JSON file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            exercises = []
            for exercise_data in data:
                exercise = Exercise.from_dict(exercise_data)
                exercises.append(exercise)
            
            return exercises
        except Exception as e:
            print(f"Error importing exercises from JSON: {e}")
            return []
    
    def import_training_plan_from_json(self, file_path: str) -> TrainingPlan:
        """Import a training plan from a JSON file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                data = json.load(f)
            
            # This would need to reconstruct the TrainingPlan object
            # For now, returning a basic TrainingPlan
            plan = TrainingPlan(
                id=data.get('id'),
                name=data.get('name', ''),
                description=data.get('description', ''),
                duration_weeks=data.get('duration_weeks', 4),
                athlete_id=data.get('athlete_id')
            )
            
            # Reconstruct sessions
            for session_data in data.get('sessions', []):
                from ..models.plan import WorkoutSession, ExerciseSet
                session = WorkoutSession(
                    id=session_data.get('id'),
                    name=session_data.get('name', ''),
                    description=session_data.get('description', ''),
                    duration_minutes=session_data.get('duration_minutes', 60),
                    day_of_week=session_data.get('day_of_week', 0)
                )
                
                # Reconstruct exercises in session
                for exercise_data in session_data.get('exercises', []):
                    exercise_set = ExerciseSet(
                        exercise_id=exercise_data.get('exercise_id'),
                        sets=exercise_data.get('sets', 1),
                        reps=exercise_data.get('reps', 10),
                        weight=exercise_data.get('weight', 0.0),
                        rest_time=exercise_data.get('rest_time', 60),
                        notes=exercise_data.get('notes', '')
                    )
                    session.add_exercise(exercise_set)
                
                plan.add_session(session)
            
            return plan
        except Exception as e:
            print(f"Error importing training plan from JSON: {e}")
            return None
    
    def import_athletes_from_csv(self, file_path: str) -> List[Athlete]:
        """Import athletes from a CSV file."""
        try:
            athletes = []
            
            with open(file_path, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                
                for row in reader:
                    # Convert string fields to appropriate types
                    athlete = Athlete(
                        id=int(row['id']) if row['id'] else None,
                        name=row['name'],
                        email=row['email'],
                        phone=row['phone'],
                        age=int(row['age']) if row['age'] else 0,
                        gender=row['gender'],
                        weight=float(row['weight']) if row['weight'] else 0.0,
                        height=float(row['height']) if row['height'] else 0.0,
                        fitness_level=row['fitness_level'],
                        goals=row['goals'],
                        notes=row['notes']
                    )
                    athletes.append(athlete)
            
            return athletes
        except Exception as e:
            print(f"Error importing athletes from CSV: {e}")
            return []
    
    def import_exercises_from_csv(self, file_path: str) -> List[Exercise]:
        """Import exercises from a CSV file."""
        try:
            exercises = []
            
            with open(file_path, 'r', encoding='utf-8') as csvfile:
                reader = csv.DictReader(csvfile)
                
                for row in reader:
                    # Convert muscle_groups from string back to list
                    muscle_groups = row['muscle_groups'].split(';') if row['muscle_groups'] else []
                    
                    from ..models.exercise import ExerciseCategory
                    category = ExerciseCategory(row['category']) if row['category'] in [e.value for e in ExerciseCategory] else ExerciseCategory.STRENGTH
                    
                    exercise = Exercise(
                        id=int(row['id']) if row['id'] else None,
                        name=row['name'],
                        category=category,
                        description=row['description'],
                        equipment_needed=row['equipment_needed'],
                        difficulty_level=row['difficulty_level'],
                        muscle_groups=muscle_groups,
                        video_url=row['video_url']
                    )
                    exercises.append(exercise)
            
            return exercises
        except Exception as e:
            print(f"Error importing exercises from CSV: {e}")
            return []
    
    def import_seed_data(self, seed_dir: str) -> Dict[str, int]:
        """Import seed data from JSON files in a directory."""
        results = {
            'athletes_imported': 0,
            'exercises_imported': 0,
            'foods_imported': 0
        }
        
        try:
            # Import exercises
            exercises_file = Path(seed_dir) / "exercises.json"
            if exercises_file.exists():
                exercises = self.import_exercises_from_json(str(exercises_file))
                results['exercises_imported'] = len(exercises)
            
            # Import foods
            foods_file = Path(seed_dir) / "foods.json"
            if foods_file.exists():
                # For now, we'll just verify the file exists
                # Actual food import would be implemented here
                results['foods_imported'] = 0  # Placeholder
            
            return results
        except Exception as e:
            print(f"Error importing seed data: {e}")
            return results
    
    def validate_import_data(self, data_type: str, data: Any) -> bool:
        """Validate imported data before saving to database."""
        try:
            if data_type == 'athlete':
                if isinstance(data, Athlete):
                    return len(data.name.strip()) > 0
            elif data_type == 'exercise':
                if isinstance(data, Exercise):
                    return len(data.name.strip()) > 0
            elif data_type == 'plan':
                if isinstance(data, TrainingPlan):
                    return len(data.name.strip()) > 0 and len(data.sessions) > 0
            elif data_type == 'food':
                if isinstance(data, Food):
                    return len(data.name.strip()) > 0
            elif data_type == 'meal':
                if isinstance(data, Meal):
                    return len(data.name.strip()) > 0
            elif data_type == 'diet_plan':
                if isinstance(data, DietPlan):
                    return len(data.name.strip()) > 0
            
            return False
        except Exception:
            return False