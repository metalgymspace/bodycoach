# Exercise model
from datetime import datetime
from enum import Enum
from typing import List, Optional


class ExerciseCategory(Enum):
    STRENGTH = "Strength"
    CARDIO = "Cardio"
    FLEXIBILITY = "Flexibility"
    CORE = "Core"
    PLYOMETRICS = "Plyometrics"
    BALANCE = "Balance"


class Exercise:
    """Represents an exercise in the system."""
    
    def __init__(self, 
                 id: Optional[int] = None,
                 name: str = "",
                 category: ExerciseCategory = ExerciseCategory.STRENGTH,
                 description: str = "",
                 equipment_needed: str = "",
                 difficulty_level: str = "Beginner",
                 muscle_groups: List[str] = None,
                 video_url: str = "",
                 created_at: datetime = None,
                 updated_at: datetime = None):
        
        self.id = id
        self.name = name
        self.category = category
        self.description = description
        self.equipment_needed = equipment_needed
        self.difficulty_level = difficulty_level
        self.muscle_groups = muscle_groups or []
        self.video_url = video_url
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def add_muscle_group(self, muscle_group: str):
        """Add a muscle group to the exercise."""
        if muscle_group not in self.muscle_groups:
            self.muscle_groups.append(muscle_group)
    
    def remove_muscle_group(self, muscle_group: str):
        """Remove a muscle group from the exercise."""
        if muscle_group in self.muscle_groups:
            self.muscle_groups.remove(muscle_group)
    
    def to_dict(self) -> dict:
        """Convert exercise to dictionary representation."""
        return {
            'id': self.id,
            'name': self.name,
            'category': self.category.value,
            'description': self.description,
            'equipment_needed': self.equipment_needed,
            'difficulty_level': self.difficulty_level,
            'muscle_groups': self.muscle_groups,
            'video_url': self.video_url,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create exercise from dictionary representation."""
        category_value = data.get('category', 'Strength')
        category = ExerciseCategory(category_value) if category_value in [e.value for e in ExerciseCategory] else ExerciseCategory.STRENGTH
        
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            category=category,
            description=data.get('description', ''),
            equipment_needed=data.get('equipment_needed', ''),
            difficulty_level=data.get('difficulty_level', 'Beginner'),
            muscle_groups=data.get('muscle_groups', []),
            video_url=data.get('video_url', ''),
            created_at=datetime.fromisoformat(data.get('created_at')) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data.get('updated_at')) if data.get('updated_at') else datetime.now()
        )


class ExerciseSet:
    """Represents a set of an exercise in a workout plan."""
    
    def __init__(self,
                 exercise_id: int,
                 sets: int = 1,
                 reps: int = 10,
                 weight: float = 0.0,
                 rest_time: int = 60,  # in seconds
                 notes: str = ""):
        
        self.exercise_id = exercise_id
        self.sets = sets
        self.reps = reps
        self.weight = weight
        self.rest_time = rest_time
        self.notes = notes
    
    def to_dict(self) -> dict:
        """Convert exercise set to dictionary representation."""
        return {
            'exercise_id': self.exercise_id,
            'sets': self.sets,
            'reps': self.reps,
            'weight': self.weight,
            'rest_time': self.rest_time,
            'notes': self.notes
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create exercise set from dictionary representation."""
        return cls(
            exercise_id=data.get('exercise_id'),
            sets=data.get('sets', 1),
            reps=data.get('reps', 10),
            weight=data.get('weight', 0.0),
            rest_time=data.get('rest_time', 60),
            notes=data.get('notes', '')
        )