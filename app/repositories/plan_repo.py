# Plan repository
from typing import List, Optional
from ..models.plan import TrainingPlan
from ..services.db import DatabaseService


class PlanRepository:
    """Repository for training plan data operations."""
    
    def __init__(self, db_service: DatabaseService):
        self.db = db_service
    
    def save(self, plan: TrainingPlan) -> TrainingPlan:
        """Save a training plan to the database."""
        plan_id = self.db.save_training_plan(plan)
        # Retrieve the plan again to ensure we have the latest version with ID
        return self.db.get_training_plan(plan_id)
    
    def get_by_id(self, plan_id: int) -> Optional[TrainingPlan]:
        """Get a training plan by ID."""
        return self.db.get_training_plan(plan_id)
    
    def get_all(self) -> List[TrainingPlan]:
        """Get all training plans."""
        return self.db.get_all_training_plans()
    
    def delete(self, plan_id: int) -> bool:
        """Delete a training plan by ID."""
        return self.db.delete_training_plan(plan_id)
    
    def get_by_athlete(self, athlete_id: int) -> List[TrainingPlan]:
        """Get all training plans for a specific athlete."""
        all_plans = self.get_all()
        return [p for p in all_plans if p.athlete_id == athlete_id]
    
    def get_active_for_athlete(self, athlete_id: int) -> List[TrainingPlan]:
        """Get active training plans for an athlete."""
        # In a real implementation, this would check against dates
        # For now, we'll return all plans for the athlete
        return self.get_by_athlete(athlete_id)
    
    def get_completed_for_athlete(self, athlete_id: int) -> List[TrainingPlan]:
        """Get completed training plans for an athlete."""
        # In a real implementation, this would check completion status
        # For now, we'll return an empty list
        return []
    
    def get_by_name(self, name: str) -> List[TrainingPlan]:
        """Get training plans by name (partial match)."""
        all_plans = self.get_all()
        return [p for p in all_plans if name.lower() in p.name.lower()]
    
    def search(self, query: str) -> List[TrainingPlan]:
        """Search training plans by name or description."""
        all_plans = self.get_all()
        
        query_lower = query.lower()
        results = []
        
        for plan in all_plans:
            if (query_lower in plan.name.lower() or 
                query_lower in plan.description.lower()):
                results.append(plan)
        
        return results