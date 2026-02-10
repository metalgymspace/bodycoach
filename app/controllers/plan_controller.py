# Plan controller
from typing import List, Optional
from datetime import datetime
from ..models.plan import TrainingPlan, WorkoutSession, ExerciseSet
from ..repositories.plan_repo import PlanRepository
from ..services.export_service import ExportService


class PlanController:
    """Controller for handling training plan-related operations."""
    
    def __init__(self, repository: PlanRepository):
        self.repo = repository
        self.export_service = ExportService()
    
    def create_plan(self,
                   name: str,
                   description: str = "",
                   duration_weeks: int = 4,
                   athlete_id: int = None) -> TrainingPlan:
        """Create a new training plan."""
        plan = TrainingPlan(
            name=name,
            description=description,
            duration_weeks=duration_weeks,
            athlete_id=athlete_id
        )
        
        saved_plan = self.repo.save(plan)
        return saved_plan
    
    def get_plan(self, plan_id: int) -> Optional[TrainingPlan]:
        """Get a training plan by ID."""
        return self.repo.get_by_id(plan_id)
    
    def get_all_plans(self) -> List[TrainingPlan]:
        """Get all training plans."""
        return self.repo.get_all()
    
    def get_plans_by_athlete(self, athlete_id: int) -> List[TrainingPlan]:
        """Get all training plans for a specific athlete."""
        plans = self.repo.get_all()
        return [p for p in plans if p.athlete_id == athlete_id]
    
    def update_plan(self, plan: TrainingPlan) -> TrainingPlan:
        """Update an existing training plan."""
        return self.repo.save(plan)
    
    def delete_plan(self, plan_id: int) -> bool:
        """Delete a training plan by ID."""
        return self.repo.delete(plan_id)
    
    def add_session_to_plan(self, plan_id: int, session: WorkoutSession) -> bool:
        """Add a workout session to a training plan."""
        plan = self.repo.get_by_id(plan_id)
        if plan:
            plan.add_session(session)
            self.repo.save(plan)
            return True
        return False
    
    def remove_session_from_plan(self, plan_id: int, session_id: int) -> bool:
        """Remove a workout session from a training plan."""
        plan = self.repo.get_by_id(plan_id)
        if plan:
            plan.remove_session(session_id)
            self.repo.save(plan)
            return True
        return False
    
    def add_exercise_to_session(self, session: WorkoutSession, exercise_set: ExerciseSet) -> bool:
        """Add an exercise to a workout session."""
        session.add_exercise(exercise_set)
        return True
    
    def remove_exercise_from_session(self, session: WorkoutSession, exercise_id: int) -> bool:
        """Remove an exercise from a workout session."""
        session.remove_exercise(exercise_id)
        return True
    
    def get_active_plans(self) -> List[TrainingPlan]:
        """Get plans that are currently active."""
        # In a real implementation, this would check against start/end dates
        # For now, we'll return all plans
        return self.repo.get_all()
    
    def get_completed_plans(self) -> List[TrainingPlan]:
        """Get plans that have been completed."""
        # In a real implementation, this would check against completion status
        # For now, we'll return an empty list
        return []
    
    def get_overdue_plans(self) -> List[TrainingPlan]:
        """Get plans that are overdue."""
        # In a real implementation, this would check against due dates
        # For now, we'll return an empty list
        return []
    
    def duplicate_plan(self, plan_id: int, new_name: str = None) -> Optional[TrainingPlan]:
        """Duplicate an existing training plan."""
        original_plan = self.repo.get_by_id(plan_id)
        if not original_plan:
            return None
        
        # Create a new plan with the same properties
        new_plan = TrainingPlan(
            name=new_name or f"{original_plan.name} (Copy)",
            description=original_plan.description,
            duration_weeks=original_plan.duration_weeks,
            athlete_id=original_plan.athlete_id,
            sessions=[]  # Start with empty sessions, then copy them
        )
        
        # Copy all sessions and exercises
        for session in original_plan.sessions:
            new_session = WorkoutSession(
                name=session.name,
                description=session.description,
                duration_minutes=session.duration_minutes,
                day_of_week=session.day_of_week,
                exercises=[]  # Start with empty exercises, then copy them
            )
            
            # Copy all exercises in the session
            for exercise in session.exercises:
                new_exercise = ExerciseSet(
                    exercise_id=exercise.exercise_id,
                    sets=exercise.sets,
                    reps=exercise.reps,
                    weight=exercise.weight,
                    rest_time=exercise.rest_time,
                    notes=exercise.notes
                )
                new_session.add_exercise(new_exercise)
            
            new_plan.add_session(new_session)
        
        saved_plan = self.repo.save(new_plan)
        return saved_plan
    
    def export_plan_to_json(self, plan_id: int, file_path: str) -> bool:
        """Export a specific training plan to a JSON file."""
        plan = self.repo.get_by_id(plan_id)
        if plan:
            return self.export_service.export_training_plan_to_json(plan, file_path)
        return False
    
    def export_workout_log(self, plan_id: int, athlete_id: int, file_path: str) -> bool:
        """Export a workout log for a plan and athlete."""
        from ..controllers.athlete_controller import AthleteController
        from ..repositories.athlete_repo import AthleteRepository
        from ..models.athlete import Athlete
        
        # This would need access to athlete controller/repo
        # For this example, we'll create a dummy athlete
        athlete = Athlete(id=athlete_id, name="Dummy Athlete")
        
        plan = self.repo.get_by_id(plan_id)
        if plan:
            return self.export_service.export_workout_log(plan, athlete, file_path)
        return False
    
    def calculate_plan_statistics(self, plan_id: int) -> dict:
        """Calculate statistics for a specific training plan."""
        plan = self.repo.get_by_id(plan_id)
        
        if not plan:
            return {
                'exists': False,
                'total_sessions': 0,
                'total_exercises': 0,
                'total_sets': 0,
                'total_duration_minutes': 0,
                'exercises_per_session_avg': 0
            }
        
        total_exercises = sum(len(session.exercises) for session in plan.sessions)
        total_sets = sum(sum(ex.sets for ex in session.exercises) for session in plan.sessions)
        total_duration = sum(session.duration_minutes for session in plan.sessions)
        
        avg_exercises_per_session = total_exercises / len(plan.sessions) if plan.sessions else 0
        
        return {
            'exists': True,
            'total_sessions': len(plan.sessions),
            'total_exercises': total_exercises,
            'total_sets': total_sets,
            'total_duration_minutes': total_duration,
            'exercises_per_session_avg': round(avg_exercises_per_session, 2),
            'duration_weeks': plan.duration_weeks
        }
    
    def get_recommendations_for_athlete(self, athlete_id: int) -> List[TrainingPlan]:
        """Get plan recommendations for an athlete based on their profile."""
        # In a real implementation, this would use the athlete's profile
        # to recommend appropriate plans
        # For now, we'll return all plans
        return self.repo.get_all()
    
    def validate_plan(self, plan: TrainingPlan) -> List[str]:
        """Validate a training plan and return any issues."""
        issues = []
        
        if not plan.name.strip():
            issues.append("Plan name is required")
        
        if plan.duration_weeks <= 0:
            issues.append("Duration must be greater than 0 weeks")
        
        if len(plan.sessions) == 0:
            issues.append("Plan must contain at least one session")
        
        # Validate sessions
        for i, session in enumerate(plan.sessions):
            if not session.name.strip():
                issues.append(f"Session {i+1} must have a name")
            
            if len(session.exercises) == 0:
                issues.append(f"Session {i+1} must contain at least one exercise")
            
            if session.duration_minutes <= 0:
                issues.append(f"Session {i+1} duration must be greater than 0 minutes")
        
        return issues