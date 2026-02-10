# Exercise controller
from typing import List, Optional
from ..models.exercise import Exercise, ExerciseCategory
from ..repositories.exercise_repo import ExerciseRepository
from ..services.export_service import ExportService


class ExerciseController:
    """Controller for handling exercise-related operations."""
    
    def __init__(self, repository: ExerciseRepository):
        self.repo = repository
        self.export_service = ExportService()
    
    def create_exercise(self,
                       name: str,
                       category: ExerciseCategory,
                       description: str = "",
                       equipment_needed: str = "",
                       difficulty_level: str = "Beginner",
                       muscle_groups: List[str] = None,
                       video_url: str = "") -> Exercise:
        """Create a new exercise."""
        exercise = Exercise(
            name=name,
            category=category,
            description=description,
            equipment_needed=equipment_needed,
            difficulty_level=difficulty_level,
            muscle_groups=muscle_groups or [],
            video_url=video_url
        )
        
        saved_exercise = self.repo.save(exercise)
        return saved_exercise
    
    def get_exercise(self, exercise_id: int) -> Optional[Exercise]:
        """Get an exercise by ID."""
        return self.repo.get_by_id(exercise_id)
    
    def get_all_exercises(self) -> List[Exercise]:
        """Get all exercises."""
        return self.repo.get_all()
    
    def update_exercise(self, exercise: Exercise) -> Exercise:
        """Update an existing exercise."""
        return self.repo.save(exercise)
    
    def delete_exercise(self, exercise_id: int) -> bool:
        """Delete an exercise by ID."""
        return self.repo.delete(exercise_id)
    
    def search_exercises(self, query: str) -> List[Exercise]:
        """Search exercises by name or description."""
        return self.repo.search(query)
    
    def get_exercises_by_category(self, category: ExerciseCategory) -> List[Exercise]:
        """Get exercises filtered by category."""
        exercises = self.repo.get_all()
        return [e for e in exercises if e.category == category]
    
    def get_exercises_by_difficulty(self, difficulty: str) -> List[Exercise]:
        """Get exercises filtered by difficulty level."""
        exercises = self.repo.get_all()
        return [e for e in exercises if e.difficulty_level.lower() == difficulty.lower()]
    
    def get_exercises_by_muscle_group(self, muscle_group: str) -> List[Exercise]:
        """Get exercises that target a specific muscle group."""
        exercises = self.repo.get_all()
        return [e for e in exercises if muscle_group.lower() in [mg.lower() for mg in e.muscle_groups]]
    
    def add_muscle_group_to_exercise(self, exercise_id: int, muscle_group: str) -> bool:
        """Add a muscle group to an exercise."""
        exercise = self.repo.get_by_id(exercise_id)
        if exercise:
            exercise.add_muscle_group(muscle_group)
            self.repo.save(exercise)
            return True
        return False
    
    def remove_muscle_group_from_exercise(self, exercise_id: int, muscle_group: str) -> bool:
        """Remove a muscle group from an exercise."""
        exercise = self.repo.get_by_id(exercise_id)
        if exercise:
            exercise.remove_muscle_group(muscle_group)
            self.repo.save(exercise)
            return True
        return False
    
    def export_exercises_to_json(self, file_path: str) -> bool:
        """Export all exercises to a JSON file."""
        exercises = self.repo.get_all()
        return self.export_service.export_exercises_to_json(exercises, file_path)
    
    def export_exercises_to_csv(self, file_path: str) -> bool:
        """Export all exercises to a CSV file."""
        exercises = self.repo.get_all()
        return self.export_service.export_exercises_to_csv(exercises, file_path)
    
    def calculate_statistics(self) -> dict:
        """Calculate statistics about exercises."""
        exercises = self.repo.get_all()
        
        if not exercises:
            return {
                'total_count': 0,
                'category_distribution': {},
                'difficulty_distribution': {},
                'muscle_groups_count': 0,
                'unique_muscle_groups': []
            }
        
        category_dist = {}
        difficulty_dist = {}
        all_muscle_groups = set()
        
        for exercise in exercises:
            # Category distribution
            cat = exercise.category.value
            category_dist[cat] = category_dist.get(cat, 0) + 1
            
            # Difficulty distribution
            diff = exercise.difficulty_level
            difficulty_dist[diff] = difficulty_dist.get(diff, 0) + 1
            
            # Collect all muscle groups
            for mg in exercise.muscle_groups:
                all_muscle_groups.add(mg.lower())
        
        return {
            'total_count': len(exercises),
            'category_distribution': category_dist,
            'difficulty_distribution': difficulty_dist,
            'muscle_groups_count': len(all_muscle_groups),
            'unique_muscle_groups': sorted(list(all_muscle_groups))
        }
    
    def get_popular_exercises(self, limit: int = 10) -> List[Exercise]:
        """Get popular exercises (this would typically come from usage data)."""
        # For now, return all exercises sorted by some criteria
        # In a real app, this would use actual usage statistics
        exercises = self.repo.get_all()
        # Sort by some popularity metric (in this case, just by ID descending)
        return sorted(exercises, key=lambda e: e.id or 0, reverse=True)[:limit]