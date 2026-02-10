# Athlete controller
from typing import List, Optional
from ..models.athlete import Athlete
from ..repositories.athlete_repo import AthleteRepository
from ..services.export_service import ExportService


class AthleteController:
    """Controller for handling athlete-related operations."""
    
    def __init__(self, repository: AthleteRepository):
        self.repo = repository
        self.export_service = ExportService()
    
    def create_athlete(self, 
                      name: str, 
                      email: str = "",
                      phone: str = "",
                      age: int = 0,
                      gender: str = "",
                      weight: float = 0.0,
                      height: float = 0.0,
                      fitness_level: str = "Beginner",
                      goals: str = "",
                      notes: str = "") -> Athlete:
        """Create a new athlete."""
        athlete = Athlete(
            name=name,
            email=email,
            phone=phone,
            age=age,
            gender=gender,
            weight=weight,
            height=height,
            fitness_level=fitness_level,
            goals=goals,
            notes=notes
        )
        
        saved_athlete = self.repo.save(athlete)
        return saved_athlete
    
    def get_athlete(self, athlete_id: int) -> Optional[Athlete]:
        """Get an athlete by ID."""
        return self.repo.get_by_id(athlete_id)
    
    def get_all_athletes(self) -> List[Athlete]:
        """Get all athletes."""
        return self.repo.get_all()
    
    def update_athlete(self, athlete: Athlete) -> Athlete:
        """Update an existing athlete."""
        return self.repo.save(athlete)
    
    def delete_athlete(self, athlete_id: int) -> bool:
        """Delete an athlete by ID."""
        return self.repo.delete(athlete_id)
    
    def search_athletes(self, query: str) -> List[Athlete]:
        """Search athletes by name or other criteria."""
        return self.repo.search(query)
    
    def get_athletes_by_fitness_level(self, fitness_level: str) -> List[Athlete]:
        """Get athletes filtered by fitness level."""
        athletes = self.repo.get_all()
        return [a for a in athletes if a.fitness_level.lower() == fitness_level.lower()]
    
    def get_athletes_by_age_group(self, age_group: str) -> List[Athlete]:
        """Get athletes filtered by age group."""
        athletes = self.repo.get_all()
        return [a for a in athletes if a.get_age_group().lower() == age_group.lower()]
    
    def export_athletes_to_json(self, file_path: str) -> bool:
        """Export all athletes to a JSON file."""
        athletes = self.repo.get_all()
        return self.export_service.export_athletes_to_json(athletes, file_path)
    
    def export_athletes_to_csv(self, file_path: str) -> bool:
        """Export all athletes to a CSV file."""
        athletes = self.repo.get_all()
        return self.export_service.export_athletes_to_csv(athletes, file_path)
    
    def calculate_statistics(self) -> dict:
        """Calculate statistics about athletes."""
        athletes = self.repo.get_all()
        
        if not athletes:
            return {
                'total_count': 0,
                'average_age': 0,
                'average_weight': 0,
                'average_height': 0,
                'average_bmi': 0,
                'fitness_level_distribution': {},
                'gender_distribution': {}
            }
        
        total_age = sum(a.age for a in athletes)
        total_weight = sum(a.weight for a in athletes if a.weight > 0)
        total_height = sum(a.height for a in athletes if a.height > 0)
        total_bmi = sum(a.calculate_bmi() for a in athletes)
        
        fitness_dist = {}
        gender_dist = {}
        
        for athlete in athletes:
            # Fitness level distribution
            fl = athlete.fitness_level
            fitness_dist[fl] = fitness_dist.get(fl, 0) + 1
            
            # Gender distribution
            g = athlete.gender
            if g:  # Only count if gender is specified
                gender_dist[g] = gender_dist.get(g, 0) + 1
        
        return {
            'total_count': len(athletes),
            'average_age': round(total_age / len(athletes), 2) if athletes else 0,
            'average_weight': round(total_weight / len([a for a in athletes if a.weight > 0]), 2),
            'average_height': round(total_height / len([a for a in athletes if a.height > 0]), 2),
            'average_bmi': round(total_bmi / len(athletes), 2) if athletes else 0,
            'fitness_level_distribution': fitness_dist,
            'gender_distribution': gender_dist
        }
    
    def get_athletes_needing_attention(self) -> List[Athlete]:
        """Get athletes that might need attention based on various criteria."""
        athletes = self.repo.get_all()
        needing_attention = []
        
        for athlete in athletes:
            # Criteria for needing attention:
            # - BMI outside healthy range (18.5-24.9)
            # - Very recent registration (less than 7 days ago)
            # - No goals specified
            bmi = athlete.calculate_bmi()
            if bmi < 18.5 or bmi > 24.9:
                needing_attention.append(athlete)
            elif not athlete.goals.strip():
                needing_attention.append(athlete)
        
        return needing_attention