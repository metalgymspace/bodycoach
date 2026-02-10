# Export service
import json
import csv
from datetime import datetime
from typing import List, Dict, Any
from pathlib import Path
from ..models.athlete import Athlete
from ..models.exercise import Exercise
from ..models.plan import TrainingPlan
from ..models.diet import DietPlan


class ExportService:
    """Service for exporting data from the BodyCoach application."""
    
    def __init__(self):
        pass
    
    def export_athletes_to_json(self, athletes: List[Athlete], file_path: str) -> bool:
        """Export athletes to a JSON file."""
        try:
            data = [athlete.to_dict() for athlete in athletes]
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error exporting athletes to JSON: {e}")
            return False
    
    def export_exercises_to_json(self, exercises: List[Exercise], file_path: str) -> bool:
        """Export exercises to a JSON file."""
        try:
            data = [exercise.to_dict() for exercise in exercises]
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error exporting exercises to JSON: {e}")
            return False
    
    def export_training_plan_to_json(self, plan: TrainingPlan, file_path: str) -> bool:
        """Export a training plan to a JSON file."""
        try:
            data = plan.to_dict()
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error exporting training plan to JSON: {e}")
            return False
    
    def export_athletes_to_csv(self, athletes: List[Athlete], file_path: str) -> bool:
        """Export athletes to a CSV file."""
        try:
            fieldnames = [
                'id', 'name', 'email', 'phone', 'age', 'gender', 'weight', 'height',
                'fitness_level', 'goals', 'notes', 'created_at', 'updated_at', 'bmi', 'age_group'
            ]
            
            with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for athlete in athletes:
                    athlete_dict = athlete.to_dict()
                    writer.writerow(athlete_dict)
            
            return True
        except Exception as e:
            print(f"Error exporting athletes to CSV: {e}")
            return False
    
    def export_exercises_to_csv(self, exercises: List[Exercise], file_path: str) -> bool:
        """Export exercises to a CSV file."""
        try:
            fieldnames = [
                'id', 'name', 'category', 'description', 'equipment_needed', 
                'difficulty_level', 'muscle_groups', 'video_url', 'created_at', 'updated_at'
            ]
            
            with open(file_path, 'w', newline='', encoding='utf-8') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fieldnames)
                writer.writeheader()
                
                for exercise in exercises:
                    exercise_dict = exercise.to_dict()
                    # Convert muscle_groups list to string for CSV
                    exercise_dict['muscle_groups'] = ';'.join(exercise_dict['muscle_groups'])
                    writer.writerow(exercise_dict)
            
            return True
        except Exception as e:
            print(f"Error exporting exercises to CSV: {e}")
            return False
    
    def export_workout_log(self, plan: TrainingPlan, athlete: Athlete, file_path: str) -> bool:
        """Export a workout log for an athlete's training plan."""
        try:
            log_data = {
                'export_date': datetime.now().isoformat(),
                'athlete': athlete.to_dict(),
                'plan': plan.to_dict(),
                'summary': {
                    'total_sessions': len(plan.sessions),
                    'total_duration': sum(s.duration_minutes for s in plan.sessions),
                    'total_exercises': sum(len(s.exercises) for s in plan.sessions),
                    'weeks_duration': plan.duration_weeks
                }
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(log_data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error exporting workout log: {e}")
            return False
    
    def export_complete_athlete_profile(self, athlete: Athlete, plans: List[TrainingPlan], 
                                      diet_plans: List[DietPlan], file_path: str) -> bool:
        """Export a complete athlete profile including plans and diet."""
        try:
            profile_data = {
                'export_date': datetime.now().isoformat(),
                'athlete': athlete.to_dict(),
                'training_plans': [plan.to_dict() for plan in plans],
                'diet_plans': [diet_plan.to_dict() for diet_plan in diet_plans],
                'summary': {
                    'total_training_plans': len(plans),
                    'total_diet_plans': len(diet_plans),
                    'profile_age_days': (datetime.now() - athlete.created_at).days
                }
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(profile_data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error exporting complete athlete profile: {e}")
            return False
    
    def create_backup(self, athletes: List[Athlete], exercises: List[Exercise], 
                     plans: List[TrainingPlan], file_path: str) -> bool:
        """Create a complete backup of the application data."""
        try:
            backup_data = {
                'backup_date': datetime.now().isoformat(),
                'version': '1.0',
                'data': {
                    'athletes': [a.to_dict() for a in athletes],
                    'exercises': [e.to_dict() for e in exercises],
                    'plans': [p.to_dict() for p in plans]
                }
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(backup_data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error creating backup: {e}")
            return False