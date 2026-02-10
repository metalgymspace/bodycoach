# Synchronization service
import json
import requests
from typing import List, Dict, Any, Optional
from datetime import datetime
from pathlib import Path
from ..models.athlete import Athlete
from ..models.exercise import Exercise
from ..models.plan import TrainingPlan
from ..models.diet import Food, Meal, DietPlan


class SyncService:
    """Service for synchronizing data with cloud storage or other devices."""
    
    def __init__(self, api_base_url: str = None, api_key: str = None):
        self.api_base_url = api_base_url or "https://api.bodycoach.com/v1"
        self.api_key = api_key
        self.session = requests.Session()
        
        if self.api_key:
            self.session.headers.update({
                'Authorization': f'Bearer {self.api_key}',
                'Content-Type': 'application/json'
            })
    
    def authenticate(self, username: str, password: str) -> bool:
        """Authenticate with the sync service."""
        try:
            response = self.session.post(f"{self.api_base_url}/auth/login", json={
                'username': username,
                'password': password
            })
            
            if response.status_code == 200:
                token = response.json().get('token')
                if token:
                    self.session.headers.update({
                        'Authorization': f'Bearer {token}'
                    })
                    return True
            
            return False
        except Exception as e:
            print(f"Authentication error: {e}")
            return False
    
    def upload_athletes(self, athletes: List[Athlete]) -> bool:
        """Upload athletes to the sync service."""
        try:
            data = [athlete.to_dict() for athlete in athletes]
            
            response = self.session.post(f"{self.api_base_url}/athletes/batch", json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error uploading athletes: {e}")
            return False
    
    def download_athletes(self) -> List[Athlete]:
        """Download athletes from the sync service."""
        try:
            response = self.session.get(f"{self.api_base_url}/athletes")
            
            if response.status_code == 200:
                athletes_data = response.json()
                athletes = []
                
                for data in athletes_data:
                    athlete = Athlete.from_dict(data)
                    athletes.append(athlete)
                
                return athletes
            
            return []
        except Exception as e:
            print(f"Error downloading athletes: {e}")
            return []
    
    def upload_exercises(self, exercises: List[Exercise]) -> bool:
        """Upload exercises to the sync service."""
        try:
            data = [exercise.to_dict() for exercise in exercises]
            
            response = self.session.post(f"{self.api_base_url}/exercises/batch", json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error uploading exercises: {e}")
            return False
    
    def download_exercises(self) -> List[Exercise]:
        """Download exercises from the sync service."""
        try:
            response = self.session.get(f"{self.api_base_url}/exercises")
            
            if response.status_code == 200:
                exercises_data = response.json()
                exercises = []
                
                for data in exercises_data:
                    exercise = Exercise.from_dict(data)
                    exercises.append(exercise)
                
                return exercises
            
            return []
        except Exception as e:
            print(f"Error downloading exercises: {e}")
            return []
    
    def upload_training_plans(self, plans: List[TrainingPlan]) -> bool:
        """Upload training plans to the sync service."""
        try:
            # Convert plans to dictionaries
            data = []
            for plan in plans:
                plan_dict = plan.to_dict()
                # For simplicity, we're not including nested objects in this example
                # In a real implementation, you'd need to handle the full object graph
                data.append(plan_dict)
            
            response = self.session.post(f"{self.api_base_url}/plans/batch", json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error uploading training plans: {e}")
            return False
    
    def download_training_plans(self) -> List[TrainingPlan]:
        """Download training plans from the sync service."""
        try:
            response = self.session.get(f"{self.api_base_url}/plans")
            
            if response.status_code == 200:
                plans_data = response.json()
                plans = []
                
                for data in plans_data:
                    # This is a simplified reconstruction
                    # In a real implementation, you'd need to reconstruct the full object graph
                    plan = TrainingPlan(
                        id=data.get('id'),
                        name=data.get('name', ''),
                        description=data.get('description', ''),
                        duration_weeks=data.get('duration_weeks', 4),
                        athlete_id=data.get('athlete_id')
                    )
                    plans.append(plan)
                
                return plans
            
            return []
        except Exception as e:
            print(f"Error downloading training plans: {e}")
            return []
    
    def upload_diet_plans(self, diet_plans: List[DietPlan]) -> bool:
        """Upload diet plans to the sync service."""
        try:
            data = [diet_plan.to_dict() for diet_plan in diet_plans]
            
            response = self.session.post(f"{self.api_base_url}/diet-plans/batch", json=data)
            return response.status_code in [200, 201]
        except Exception as e:
            print(f"Error uploading diet plans: {e}")
            return False
    
    def download_diet_plans(self) -> List[DietPlan]:
        """Download diet plans from the sync service."""
        try:
            response = self.session.get(f"{self.api_base_url}/diet-plans")
            
            if response.status_code == 200:
                diet_plans_data = response.json()
                diet_plans = []
                
                for data in diet_plans_data:
                    # Simplified reconstruction
                    diet_plan = DietPlan(
                        id=data.get('id'),
                        name=data.get('name', ''),
                        description=data.get('description', ''),
                        target_calories=data.get('target_calories', 2000),
                        duration_days=data.get('duration_days', 7),
                        athlete_id=data.get('athlete_id')
                    )
                    diet_plans.append(diet_plan)
                
                return diet_plans
            
            return []
        except Exception as e:
            print(f"Error downloading diet plans: {e}")
            return []
    
    def sync_all_data(self, athletes: List[Athlete], exercises: List[Exercise], 
                     plans: List[TrainingPlan], diet_plans: List[DietPlan]) -> Dict[str, bool]:
        """Sync all data with the remote service."""
        results = {
            'athletes_synced': False,
            'exercises_synced': False,
            'plans_synced': False,
            'diet_plans_synced': False
        }
        
        try:
            results['athletes_synced'] = self.upload_athletes(athletes)
            results['exercises_synced'] = self.upload_exercises(exercises)
            results['plans_synced'] = self.upload_training_plans(plans)
            results['diet_plans_synced'] = self.upload_diet_plans(diet_plans)
        except Exception as e:
            print(f"Error during sync: {e}")
        
        return results
    
    def get_sync_status(self) -> Dict[str, Any]:
        """Get synchronization status and statistics."""
        try:
            response = self.session.get(f"{self.api_base_url}/sync/status")
            
            if response.status_code == 200:
                return response.json()
            
            return {
                'connected': False,
                'last_sync': None,
                'error': 'Could not retrieve status'
            }
        except Exception as e:
            return {
                'connected': False,
                'last_sync': None,
                'error': str(e)
            }
    
    def export_for_offline_sync(self, athletes: List[Athlete], exercises: List[Exercise], 
                               plans: List[TrainingPlan], file_path: str) -> bool:
        """Export data for offline synchronization."""
        try:
            sync_data = {
                'export_date': datetime.now().isoformat(),
                'version': '1.0',
                'data': {
                    'athletes': [a.to_dict() for a in athletes],
                    'exercises': [e.to_dict() for e in exercises],
                    'plans': [p.to_dict() for p in plans]
                }
            }
            
            with open(file_path, 'w', encoding='utf-8') as f:
                json.dump(sync_data, f, indent=2, ensure_ascii=False)
            
            return True
        except Exception as e:
            print(f"Error exporting for offline sync: {e}")
            return False
    
    def import_from_offline_sync(self, file_path: str) -> Dict[str, List]:
        """Import data from offline synchronization file."""
        try:
            with open(file_path, 'r', encoding='utf-8') as f:
                sync_data = json.load(f)
            
            result = {
                'athletes': [],
                'exercises': [],
                'plans': []
            }
            
            # Import athletes
            for athlete_data in sync_data.get('data', {}).get('athletes', []):
                athlete = Athlete.from_dict(athlete_data)
                result['athletes'].append(athlete)
            
            # Import exercises
            for exercise_data in sync_data.get('data', {}).get('exercises', []):
                exercise = Exercise.from_dict(exercise_data)
                result['exercises'].append(exercise)
            
            # Import plans
            for plan_data in sync_data.get('data', {}).get('plans', []):
                # Simplified reconstruction for this example
                plan = TrainingPlan(
                    id=plan_data.get('id'),
                    name=plan_data.get('name', ''),
                    description=plan_data.get('description', ''),
                    duration_weeks=plan_data.get('duration_weeks', 4),
                    athlete_id=plan_data.get('athlete_id')
                )
                result['plans'].append(plan)
            
            return result
        except Exception as e:
            print(f"Error importing from offline sync: {e}")
            return {
                'athletes': [],
                'exercises': [],
                'plans': []
            }