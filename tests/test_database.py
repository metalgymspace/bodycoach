"""Tests for the database service and repositories."""
import os
import tempfile
import unittest
from datetime import datetime
from app.services.db import DatabaseService
from app.models.athlete import Athlete
from app.models.exercise import Exercise, ExerciseCategory
from app.models.plan import TrainingPlan, WorkoutSession, ExerciseSet
from app.models.diet import Food, Meal, DietPlan
from app.repositories.athlete_repo import AthleteRepository
from app.repositories.exercise_repo import ExerciseRepository
from app.repositories.plan_repo import PlanRepository
from app.repositories.diet_repo import FoodRepository, MealRepository, DietPlanRepository


class TestDatabaseService(unittest.TestCase):
    """Test cases for DatabaseService."""
    
    def setUp(self):
        """Set up test database."""
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        self.db_service = DatabaseService(db_path=self.temp_db.name)
    
    def tearDown(self):
        """Clean up test database."""
        os.unlink(self.temp_db.name)
    
    def test_save_and_get_athlete(self):
        """Test saving and retrieving an athlete."""
        athlete = Athlete(name="John Doe", email="john@example.com", age=30, weight=75.0, height=180.0)
        saved_id = self.db_service.save_athlete(athlete)
        
        retrieved_athlete = self.db_service.get_athlete(saved_id)
        self.assertIsNotNone(retrieved_athlete)
        self.assertEqual(retrieved_athlete.name, "John Doe")
        self.assertEqual(retrieved_athlete.email, "john@example.com")
    
    def test_update_athlete(self):
        """Test updating an existing athlete."""
        athlete = Athlete(name="John Doe", email="john@example.com", age=30, weight=75.0, height=180.0)
        saved_id = self.db_service.save_athlete(athlete)
        
        # Update the athlete
        athlete.name = "Jane Doe"
        updated_id = self.db_service.save_athlete(athlete)
        
        self.assertEqual(saved_id, updated_id)
        
        retrieved_athlete = self.db_service.get_athlete(updated_id)
        self.assertEqual(retrieved_athlete.name, "Jane Doe")
    
    def test_delete_athlete(self):
        """Test deleting an athlete."""
        athlete = Athlete(name="John Doe", email="john@example.com", age=30, weight=75.0, height=180.0)
        saved_id = self.db_service.save_athlete(athlete)
        
        # Verify athlete exists
        retrieved_athlete = self.db_service.get_athlete(saved_id)
        self.assertIsNotNone(retrieved_athlete)
        
        # Delete the athlete
        deleted = self.db_service.delete_athlete(saved_id)
        self.assertTrue(deleted)
        
        # Verify athlete no longer exists
        retrieved_athlete = self.db_service.get_athlete(saved_id)
        self.assertIsNone(retrieved_athlete)
    
    def test_save_and_get_exercise(self):
        """Test saving and retrieving an exercise."""
        exercise = Exercise(
            name="Push-ups",
            category=ExerciseCategory.STRENGTH,
            description="Standard push-ups",
            equipment_needed="None",
            difficulty_level="Intermediate",
            muscle_groups=["Chest", "Triceps", "Shoulders"]
        )
        saved_id = self.db_service.save_exercise(exercise)
        
        retrieved_exercise = self.db_service.get_exercise(saved_id)
        self.assertIsNotNone(retrieved_exercise)
        self.assertEqual(retrieved_exercise.name, "Push-ups")
        self.assertIn("Chest", retrieved_exercise.muscle_groups)
    
    def test_save_and_get_training_plan(self):
        """Test saving and retrieving a training plan."""
        plan = TrainingPlan(
            name="Beginner Plan",
            description="A simple beginner plan",
            duration_weeks=4,
            athlete_id=1
        )
        
        session = WorkoutSession(
            name="Chest Day",
            description="Focus on chest exercises",
            day_of_week=1
        )
        
        exercise_set = ExerciseSet(
            exercise_id=1,
            sets=3,
            reps=10,
            weight=50.0
        )
        session.add_exercise(exercise_set)
        plan.add_session(session)
        
        saved_id = self.db_service.save_training_plan(plan)
        
        retrieved_plan = self.db_service.get_training_plan(saved_id)
        self.assertIsNotNone(retrieved_plan)
        self.assertEqual(retrieved_plan.name, "Beginner Plan")
        self.assertEqual(len(retrieved_plan.sessions), 1)
        self.assertEqual(len(retrieved_plan.sessions[0].exercises), 1)
    
    def test_save_and_get_food(self):
        """Test saving and retrieving a food item."""
        food = Food(
            name="Apple",
            calories=95.0,
            protein=0.5,
            carbs=25.0,
            fat=0.3,
            serving_size="1 medium",
            category="Fruit"
        )
        saved_id = self.db_service.save_food(food)
        
        retrieved_food = self.db_service.get_food(saved_id)
        self.assertIsNotNone(retrieved_food)
        self.assertEqual(retrieved_food.name, "Apple")
        self.assertEqual(retrieved_food.calories, 95.0)
    
    def test_save_and_get_meal(self):
        """Test saving and retrieving a meal."""
        meal = Meal(
            name="Apple Snack",
            meal_type="Snack"
        )
        meal.foods = [{'food_id': 1, 'quantity': 1.0}]  # Link to food with ID 1
        
        # First save a food item
        food = Food(name="Apple", calories=95.0, protein=0.5, carbs=25.0, fat=0.3, 
                   serving_size="1 medium", category="Fruit")
        food_id = self.db_service.save_food(food)
        
        # Update meal food reference
        meal.foods = [{'food_id': food_id, 'quantity': 1.0}]
        
        saved_id = self.db_service.save_meal(meal)
        
        retrieved_meal = self.db_service.get_meal(saved_id)
        self.assertIsNotNone(retrieved_meal)
        self.assertEqual(retrieved_meal.name, "Apple Snack")
        self.assertEqual(len(retrieved_meal.foods), 1)
    
    def test_save_and_get_diet_plan(self):
        """Test saving and retrieving a diet plan."""
        # Create and save food and meal first
        food = Food(name="Apple", calories=95.0, protein=0.5, carbs=25.0, fat=0.3, 
                   serving_size="1 medium", category="Fruit")
        food_id = self.db_service.save_food(food)
        
        meal = Meal(name="Apple Snack", meal_type="Snack")
        meal.foods = [{'food_id': food_id, 'quantity': 1.0}]
        meal_id = self.db_service.save_meal(meal)
        
        # Create diet plan with the meal
        diet_plan = DietPlan(
            name="Simple Diet Plan",
            description="A simple diet plan",
            target_calories=2000.0,
            duration_days=7,
            athlete_id=1
        )
        # For now, we'll add the meal ID directly since the DietPlan model might need adjustment
        saved_id = self.db_service.save_diet_plan(diet_plan)
        
        retrieved_plan = self.db_service.get_diet_plan(saved_id)
        self.assertIsNotNone(retrieved_plan)
        self.assertEqual(retrieved_plan.name, "Simple Diet Plan")


class TestRepositories(unittest.TestCase):
    """Test cases for repositories."""
    
    def setUp(self):
        """Set up test database and repositories."""
        self.temp_db = tempfile.NamedTemporaryFile(delete=False, suffix='.db')
        self.temp_db.close()
        self.db_service = DatabaseService(db_path=self.temp_db.name)
        
        # Initialize repositories
        self.athlete_repo = AthleteRepository(self.db_service)
        self.exercise_repo = ExerciseRepository(self.db_service)
        self.plan_repo = PlanRepository(self.db_service)
        self.food_repo = FoodRepository(self.db_service)
        self.meal_repo = MealRepository(self.db_service)
        self.diet_plan_repo = DietPlanRepository(self.db_service)
    
    def tearDown(self):
        """Clean up test database."""
        os.unlink(self.temp_db.name)
    
    def test_athlete_repository(self):
        """Test athlete repository operations."""
        athlete = Athlete(name="John Doe", email="john@example.com", age=30, weight=75.0, height=180.0)
        
        # Save athlete
        saved_athlete = self.athlete_repo.save(athlete)
        self.assertIsNotNone(saved_athlete.id)
        self.assertEqual(saved_athlete.name, "John Doe")
        
        # Get athlete by ID
        retrieved_athlete = self.athlete_repo.get_by_id(saved_athlete.id)
        self.assertEqual(retrieved_athlete.name, "John Doe")
        
        # Get all athletes
        all_athletes = self.athlete_repo.get_all()
        self.assertEqual(len(all_athletes), 1)
        
        # Search athletes
        search_results = self.athlete_repo.search("John")
        self.assertEqual(len(search_results), 1)
        
        # Delete athlete
        deleted = self.athlete_repo.delete(saved_athlete.id)
        self.assertTrue(deleted)
        
        # Verify deletion
        all_athletes = self.athlete_repo.get_all()
        self.assertEqual(len(all_athletes), 0)
    
    def test_exercise_repository(self):
        """Test exercise repository operations."""
        exercise = Exercise(
            name="Push-ups",
            category=ExerciseCategory.STRENGTH,
            description="Standard push-ups",
            equipment_needed="None",
            difficulty_level="Intermediate",
            muscle_groups=["Chest", "Triceps", "Shoulders"]
        )
        
        # Save exercise
        saved_exercise = self.exercise_repo.save(exercise)
        self.assertIsNotNone(saved_exercise.id)
        self.assertEqual(saved_exercise.name, "Push-ups")
        
        # Get exercise by ID
        retrieved_exercise = self.exercise_repo.get_by_id(saved_exercise.id)
        self.assertEqual(retrieved_exercise.name, "Push-ups")
        
        # Get all exercises
        all_exercises = self.exercise_repo.get_all()
        self.assertEqual(len(all_exercises), 1)
        
        # Search exercises
        search_results = self.exercise_repo.search("Push")
        self.assertEqual(len(search_results), 1)
        
        # Get by category
        chest_exercises = self.exercise_repo.get_by_category(ExerciseCategory.STRENGTH)
        self.assertEqual(len(chest_exercises), 1)
        
        # Delete exercise
        deleted = self.exercise_repo.delete(saved_exercise.id)
        self.assertTrue(deleted)
        
        # Verify deletion
        all_exercises = self.exercise_repo.get_all()
        self.assertEqual(len(all_exercises), 0)
    
    def test_food_repository(self):
        """Test food repository operations."""
        food = Food(
            name="Apple",
            calories=95.0,
            protein=0.5,
            carbs=25.0,
            fat=0.3,
            serving_size="1 medium",
            category="Fruit"
        )
        
        # Save food
        saved_food = self.food_repo.save(food)
        self.assertIsNotNone(saved_food.id)
        self.assertEqual(saved_food.name, "Apple")
        
        # Get food by ID
        retrieved_food = self.food_repo.get_by_id(saved_food.id)
        self.assertEqual(retrieved_food.name, "Apple")
        
        # Get all foods
        all_foods = self.food_repo.get_all()
        self.assertEqual(len(all_foods), 1)
        
        # Search foods
        search_results = self.food_repo.search("Apple")
        self.assertEqual(len(search_results), 1)
        
        # Get by category
        fruit_foods = self.food_repo.get_by_category("Fruit")
        self.assertEqual(len(fruit_foods), 1)
        
        # Delete food
        deleted = self.food_repo.delete(saved_food.id)
        self.assertTrue(deleted)
        
        # Verify deletion
        all_foods = self.food_repo.get_all()
        self.assertEqual(len(all_foods), 0)
    
    def test_meal_repository(self):
        """Test meal repository operations."""
        meal = Meal(
            name="Apple Snack",
            meal_type="Snack"
        )
        
        # Save meal
        saved_meal = self.meal_repo.save(meal)
        self.assertIsNotNone(saved_meal.id)
        self.assertEqual(saved_meal.name, "Apple Snack")
        
        # Get meal by ID
        retrieved_meal = self.meal_repo.get_by_id(saved_meal.id)
        self.assertEqual(retrieved_meal.name, "Apple Snack")
        
        # Get all meals
        all_meals = self.meal_repo.get_all()
        self.assertEqual(len(all_meals), 1)
        
        # Search meals
        search_results = self.meal_repo.search("Snack")
        self.assertEqual(len(search_results), 1)
        
        # Get by meal type
        snacks = self.meal_repo.get_by_meal_type("Snack")
        self.assertEqual(len(snacks), 1)
        
        # Delete meal
        deleted = self.meal_repo.delete(saved_meal.id)
        self.assertTrue(deleted)
        
        # Verify deletion
        all_meals = self.meal_repo.get_all()
        self.assertEqual(len(all_meals), 0)
    
    def test_diet_plan_repository(self):
        """Test diet plan repository operations."""
        diet_plan = DietPlan(
            name="Simple Diet Plan",
            description="A simple diet plan",
            target_calories=2000.0,
            duration_days=7,
            athlete_id=1
        )
        
        # Save diet plan
        saved_plan = self.diet_plan_repo.save(diet_plan)
        self.assertIsNotNone(saved_plan.id)
        self.assertEqual(saved_plan.name, "Simple Diet Plan")
        
        # Get diet plan by ID
        retrieved_plan = self.diet_plan_repo.get_by_id(saved_plan.id)
        self.assertEqual(retrieved_plan.name, "Simple Diet Plan")
        
        # Get all diet plans
        all_plans = self.diet_plan_repo.get_all()
        self.assertEqual(len(all_plans), 1)
        
        # Search diet plans
        search_results = self.diet_plan_repo.search("Simple")
        self.assertEqual(len(search_results), 1)
        
        # Get by athlete
        athlete_plans = self.diet_plan_repo.get_by_athlete(1)
        self.assertEqual(len(athlete_plans), 1)
        
        # Delete diet plan
        deleted = self.diet_plan_repo.delete(saved_plan.id)
        self.assertTrue(deleted)
        
        # Verify deletion
        all_plans = self.diet_plan_repo.get_all()
        self.assertEqual(len(all_plans), 0)


if __name__ == '__main__':
    unittest.main()