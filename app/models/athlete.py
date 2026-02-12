"""
Athlete model module for the BodyCoach application.

This module defines the Athlete class which represents an athlete
in the system with their personal information, fitness metrics,
and related calculations.
"""

from datetime import datetime
from typing import List, Optional


class Athlete:
    """
    Represents an athlete in the system.
    
    This class holds information about an athlete including personal
    details, fitness metrics, and provides utility methods for
    calculating fitness-related values.
    
    Attributes:
        id (Optional[int]): Unique identifier for the athlete
        name (str): Full name of the athlete
        email (str): Email address of the athlete
        phone (str): Phone number of the athlete
        age (int): Age of the athlete
        gender (str): Gender of the athlete
        weight (float): Weight of the athlete in kg
        height (float): Height of the athlete in cm
        fitness_level (str): Current fitness level of the athlete
        goals (str): Fitness goals of the athlete
        notes (str): Additional notes about the athlete
        created_at (datetime): Timestamp when the athlete was created
        updated_at (datetime): Timestamp when the athlete was last updated
    """
    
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
                 created_at: Optional[datetime] = None,
                 updated_at: Optional[datetime] = None):
        """
        Initialize an Athlete instance.
        
        Args:
            id (Optional[int], optional): Unique identifier for the athlete.
                Defaults to None.
            name (str, optional): Full name of the athlete. Defaults to "".
            email (str, optional): Email address of the athlete. Defaults to "".
            phone (str, optional): Phone number of the athlete. Defaults to "".
            age (int, optional): Age of the athlete. Defaults to 0.
            gender (str, optional): Gender of the athlete. Defaults to "".
            weight (float, optional): Weight of the athlete in kg. Defaults to 0.0.
            height (float, optional): Height of the athlete in cm. Defaults to 0.0.
            fitness_level (str, optional): Current fitness level. Defaults to "Beginner".
            goals (str, optional): Fitness goals of the athlete. Defaults to "".
            notes (str, optional): Additional notes about the athlete. Defaults to "".
            created_at (Optional[datetime], optional): Creation timestamp.
                Defaults to None which becomes current time.
            updated_at (Optional[datetime], optional): Last update timestamp.
                Defaults to None which becomes current time.
        """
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
        """
        Calculate BMI if height and weight are available.
        
        BMI is calculated as weight(kg) / height(m)^2
        
        Returns:
            float: Calculated BMI rounded to 2 decimal places, or 0.0 if
                height or weight are not positive values
        """
        if self.height > 0 and self.weight > 0:
            height_m = self.height / 100  # Convert cm to m
            return round(self.weight / (height_m * height_m), 2)
        return 0.0
    
    def get_age_group(self) -> str:
        """
        Categorize athlete by age group.
        
        Returns:
            str: Age group category - "Youth", "Adult", "Middle-aged", or "Senior"
        """
        if self.age < 18:
            return "Youth"
        elif self.age < 35:
            return "Adult"
        elif self.age < 55:
            return "Middle-aged"
        else:
            return "Senior"
    
    def to_dict(self) -> dict:
        """
        Convert athlete to dictionary representation.
        
        Returns:
            dict: Dictionary containing all athlete attributes with
                calculated values for BMI and age group
        """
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
        """
        Create athlete from dictionary representation.
        
        Args:
            data (dict): Dictionary containing athlete attributes
            
        Returns:
            Athlete: New Athlete instance populated with data from the dictionary
        """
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