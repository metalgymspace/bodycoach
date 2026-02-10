"""Tests for the export functionality."""

import unittest
import tempfile
import os
from datetime import datetime
from app.models.athlete import Athlete
from app.models.exercise import Exercise, ExerciseCategory
from app.models.plan import TrainingPlan, WorkoutSession
from app.services.export_service import ExportService


class TestExportService(unittest.TestCase):
    """Test cases for the ExportService."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.export_service = ExportService()
        self.temp_dir = tempfile.mkdtemp()
    
    def tearDown(self):
        """Clean up temporary files."""
        for file in os.listdir(self.temp_dir):
            os.remove(os.path.join(self.temp_dir, file))
        os.rmdir(self.temp_dir)
    
    def test_export_single_athlete_to_json(self):
        """Test exporting a single athlete to JSON."""
        athlete = Athlete(
            name="John Doe",
            email="john@example.com",
            age=30,
            weight=75.0,
            height=180.0
        )
        
        file_path = os.path.join(self.temp_dir, "athlete.json")
        result = self.export_service.export_athletes_to_json([athlete], file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains the athlete data
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("John Doe", content)
            self.assertIn("john@example.com", content)
    
    def test_export_multiple_athletes_to_json(self):
        """Test exporting multiple athletes to JSON."""
        athletes = [
            Athlete(name="John Doe", email="john@example.com", age=30),
            Athlete(name="Jane Smith", email="jane@example.com", age=25)
        ]
        
        file_path = os.path.join(self.temp_dir, "athletes.json")
        result = self.export_service.export_athletes_to_json(athletes, file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains both athletes
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("John Doe", content)
            self.assertIn("Jane Smith", content)
    
    def test_export_single_exercise_to_json(self):
        """Test exporting a single exercise to JSON."""
        exercise = Exercise(
            name="Push-ups",
            category=ExerciseCategory.STRENGTH,
            description="Upper body exercise"
        )
        
        file_path = os.path.join(self.temp_dir, "exercise.json")
        result = self.export_service.export_exercises_to_json([exercise], file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains the exercise data
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("Push-ups", content)
            self.assertIn("Strength", content)
    
    def test_export_multiple_exercises_to_json(self):
        """Test exporting multiple exercises to JSON."""
        exercises = [
            Exercise(name="Push-ups", category=ExerciseCategory.STRENGTH),
            Exercise(name="Running", category=ExerciseCategory.CARDIO)
        ]
        
        file_path = os.path.join(self.temp_dir, "exercises.json")
        result = self.export_service.export_exercises_to_json(exercises, file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains both exercises
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("Push-ups", content)
            self.assertIn("Running", content)
    
    def test_export_training_plan_to_json(self):
        """Test exporting a training plan to JSON."""
        plan = TrainingPlan(
            name="Strength Program",
            description="4-week strength program",
            duration_weeks=4
        )
        
        # Add a session to the plan
        session = WorkoutSession(name="Chest Day", day_of_week=0)
        plan.add_session(session)
        
        file_path = os.path.join(self.temp_dir, "plan.json")
        result = self.export_service.export_training_plan_to_json(plan, file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains the plan data
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("Strength Program", content)
            self.assertIn("4-week strength program", content)
    
    def test_export_athletes_to_csv(self):
        """Test exporting athletes to CSV."""
        athletes = [
            Athlete(name="John Doe", email="john@example.com", age=30, weight=75.0, height=180.0),
            Athlete(name="Jane Smith", email="jane@example.com", age=25, weight=65.0, height=165.0)
        ]
        
        file_path = os.path.join(self.temp_dir, "athletes.csv")
        result = self.export_service.export_athletes_to_csv(athletes, file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains CSV headers and data
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("name,email,phone,age,", content)  # CSV headers
            self.assertIn("John Doe,john@example.com,", content)  # First athlete
            self.assertIn("Jane Smith,jane@example.com,", content)  # Second athlete
    
    def test_export_exercises_to_csv(self):
        """Test exporting exercises to CSV."""
        exercises = [
            Exercise(name="Push-ups", category=ExerciseCategory.STRENGTH, muscle_groups=["Chest", "Shoulders"]),
            Exercise(name="Squats", category=ExerciseCategory.STRENGTH, muscle_groups=["Quadriceps", "Glutes"])
        ]
        
        file_path = os.path.join(self.temp_dir, "exercises.csv")
        result = self.export_service.export_exercises_to_csv(exercises, file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains CSV headers and data
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("name,category,description,equipment_needed,", content)  # CSV headers
            self.assertIn("Push-ups,Strength,", content)  # First exercise
            self.assertIn("Squats,Strength,", content)  # Second exercise
    
    def test_export_workout_log(self):
        """Test exporting a workout log."""
        athlete = Athlete(name="John Doe", email="john@example.com", age=30)
        plan = TrainingPlan(name="Strength Program", duration_weeks=4)
        
        file_path = os.path.join(self.temp_dir, "workout_log.json")
        result = self.export_service.export_workout_log(plan, athlete, file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains both athlete and plan data
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("John Doe", content)  # Athlete name
            self.assertIn("Strength Program", content)  # Plan name
    
    def test_create_backup(self):
        """Test creating a backup."""
        athletes = [Athlete(name="John Doe", email="john@example.com", age=30)]
        exercises = [Exercise(name="Push-ups", category=ExerciseCategory.STRENGTH)]
        plans = [TrainingPlan(name="Program", duration_weeks=4)]
        
        file_path = os.path.join(self.temp_dir, "backup.json")
        result = self.export_service.create_backup(athletes, exercises, plans, file_path)
        
        self.assertTrue(result)
        self.assertTrue(os.path.exists(file_path))
        
        # Verify the file contains backup structure
        with open(file_path, 'r') as f:
            content = f.read()
            self.assertIn("backup_date", content)
            self.assertIn("data", content)
            self.assertIn("athletes", content)
            self.assertIn("exercises", content)
            self.assertIn("plans", content)
    
    def test_invalid_file_path_handling(self):
        """Test handling of invalid file paths."""
        athlete = Athlete(name="John Doe", email="john@example.com", age=30)
        
        # Try to export to an invalid path
        result = self.export_service.export_athletes_to_json([athlete], "/invalid/path/file.json")
        self.assertFalse(result)
        
        # Try to export to a directory that doesn't exist
        result = self.export_service.export_athletes_to_csv([athlete], "/nonexistent/dir/file.csv")
        self.assertFalse(result)


if __name__ == '__main__':
    unittest.main()