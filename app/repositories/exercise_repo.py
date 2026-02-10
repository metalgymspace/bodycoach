# Exercise repository
from typing import List, Optional
from ..models.exercise import Exercise, ExerciseCategory
from ..services.db import DatabaseService


class ExerciseRepository:
    """Repository for exercise data operations."""
    
    def __init__(self, db_service: DatabaseService):
        self.db = db_service
    
    def save(self, exercise: Exercise) -> Exercise:
        """Save an exercise to the database."""
        exercise_id = self.db.save_exercise(exercise)
        # Retrieve the exercise again to ensure we have the latest version with ID
        return self.db.get_exercise(exercise_id)
    
    def get_by_id(self, exercise_id: int) -> Optional[Exercise]:
        """Get an exercise by ID."""
        return self.db.get_exercise(exercise_id)
    
    def get_all(self) -> List[Exercise]:
        """Get all exercises."""
        return self.db.get_all_exercises()
    
    def delete(self, exercise_id: int) -> bool:
        """Delete an exercise by ID."""
        return self.db.delete_exercise(exercise_id)
    
    def search(self, query: str) -> List[Exercise]:
        """Search exercises by name or description."""
        all_exercises = self.get_all()
        
        # Simple search implementation - in a real app, this would be done at the DB level
        query_lower = query.lower()
        results = []
        
        for exercise in all_exercises:
            if (query_lower in exercise.name.lower() or 
                query_lower in exercise.description.lower() or
                query_lower in exercise.equipment_needed.lower()):
                results.append(exercise)
        
        return results
    
    def get_by_category(self, category: ExerciseCategory) -> List[Exercise]:
        """Get exercises by category."""
        all_exercises = self.get_all()
        return [e for e in all_exercises if e.category == category]
    
    def get_by_difficulty(self, difficulty: str) -> List[Exercise]:
        """Get exercises by difficulty level."""
        all_exercises = self.get_all()
        return [e for e in all_exercises if e.difficulty_level.lower() == difficulty.lower()]
    
    def get_by_muscle_group(self, muscle_group: str) -> List[Exercise]:
        """Get exercises by muscle group."""
        all_exercises = self.get_all()
        return [e for e in all_exercises if muscle_group.lower() in [mg.lower() for mg in e.muscle_groups]]
    
    def get_exercises_by_equipment(self, equipment: str) -> List[Exercise]:
        """Get exercises by required equipment."""
        all_exercises = self.get_all()
        return [e for e in all_exercises if equipment.lower() in e.equipment_needed.lower()]