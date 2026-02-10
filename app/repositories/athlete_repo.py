# Athlete repository
from typing import List, Optional
from ..models.athlete import Athlete
from ..services.db import DatabaseService


class AthleteRepository:
    """Repository for athlete data operations."""
    
    def __init__(self, db_service: DatabaseService):
        self.db = db_service
    
    def save(self, athlete: Athlete) -> Athlete:
        """Save an athlete to the database."""
        athlete_id = self.db.save_athlete(athlete)
        # Retrieve the athlete again to ensure we have the latest version with ID
        return self.db.get_athlete(athlete_id)
    
    def get_by_id(self, athlete_id: int) -> Optional[Athlete]:
        """Get an athlete by ID."""
        return self.db.get_athlete(athlete_id)
    
    def get_all(self) -> List[Athlete]:
        """Get all athletes."""
        return self.db.get_all_athletes()
    
    def delete(self, athlete_id: int) -> bool:
        """Delete an athlete by ID."""
        return self.db.delete_athlete(athlete_id)
    
    def search(self, query: str) -> List[Athlete]:
        """Search athletes by name or other criteria."""
        all_athletes = self.get_all()
        
        # Simple search implementation - in a real app, this would be done at the DB level
        query_lower = query.lower()
        results = []
        
        for athlete in all_athletes:
            if (query_lower in athlete.name.lower() or 
                query_lower in athlete.email.lower() or
                query_lower in athlete.goals.lower()):
                results.append(athlete)
        
        return results
    
    def get_by_email(self, email: str) -> Optional[Athlete]:
        """Get an athlete by email."""
        all_athletes = self.get_all()
        for athlete in all_athletes:
            if athlete.email.lower() == email.lower():
                return athlete
        return None
    
    def get_athletes_by_fitness_level(self, fitness_level: str) -> List[Athlete]:
        """Get athletes by fitness level."""
        all_athletes = self.get_all()
        return [a for a in all_athletes if a.fitness_level.lower() == fitness_level.lower()]
    
    def get_athletes_by_age_range(self, min_age: int, max_age: int) -> List[Athlete]:
        """Get athletes within an age range."""
        all_athletes = self.get_all()
        return [a for a in all_athletes if min_age <= a.age <= max_age]
    
    def get_athletes_by_gender(self, gender: str) -> List[Athlete]:
        """Get athletes by gender."""
        all_athletes = self.get_all()
        return [a for a in all_athletes if a.gender.lower() == gender.lower()]