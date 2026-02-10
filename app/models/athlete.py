# Athlete model
from datetime import datetime
from typing import List, Optional


class Athlete:
    """Represents an athlete in the system."""
    
    def __init__(self, 
                 id: Optional[int] = None,
                 name: str = "",
                 email: str = "",
                 phone: str = "",
                 age: int = 0,
                 gender: str = "",
                 weight: float = 0.0,
                 height: float = 0.0,
                 fitness_level: str = "Beginner",
                 goals: str = "",
                 notes: str = "",
                 created_at: datetime = None,
                 updated_at: datetime = None):
        
        self.id = id
        self.name = name
        self.email = email
        self.phone = phone
        self.age = age
        self.gender = gender
        self.weight = weight
        self.height = height
        self.fitness_level = fitness_level
        self.goals = goals
        self.notes = notes
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def calculate_bmi(self) -> float:
        """Calculate BMI if height and weight are available."""
        if self.height > 0 and self.weight > 0:
            height_m = self.height / 100  # Convert cm to m
            return round(self.weight / (height_m * height_m), 2)
        return 0.0
    
    def get_age_group(self) -> str:
        """Categorize athlete by age group."""
        if self.age < 18:
            return "Youth"
        elif self.age < 35:
            return "Adult"
        elif self.age < 55:
            return "Middle-aged"
        else:
            return "Senior"
    
    def to_dict(self) -> dict:
        """Convert athlete to dictionary representation."""
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'phone': self.phone,
            'age': self.age,
            'gender': self.gender,
            'weight': self.weight,
            'height': self.height,
            'fitness_level': self.fitness_level,
            'goals': self.goals,
            'notes': self.notes,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'bmi': self.calculate_bmi(),
            'age_group': self.get_age_group()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create athlete from dictionary representation."""
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            email=data.get('email', ''),
            phone=data.get('phone', ''),
            age=data.get('age', 0),
            gender=data.get('gender', ''),
            weight=data.get('weight', 0.0),
            height=data.get('height', 0.0),
            fitness_level=data.get('fitness_level', 'Beginner'),
            goals=data.get('goals', ''),
            notes=data.get('notes', ''),
            created_at=datetime.fromisoformat(data.get('created_at')) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data.get('updated_at')) if data.get('updated_at') else datetime.now()
        )