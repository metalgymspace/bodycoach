"""Tests for the BodyCoach models."""

import unittest
from datetime import datetime
from app.models.athlete import Athlete
from app.models.exercise import Exercise, ExerciseCategory, ExerciseSet
from app.models.plan import WorkoutSession, TrainingPlan
from app.models.diet import Food, Meal, DietPlan


class TestAthleteModel(unittest.TestCase):
    """Test cases for the Athlete model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.athlete = Athlete(
            name="John Doe",
            email="john@example.com",
            age=30,
            weight=75.0,
            height=180.0
        )
    
    def test_athlete_creation(self):
        """Test creating an athlete."""
        self.assertEqual(self.athlete.name, "John Doe")
        self.assertEqual(self.athlete.email, "john@example.com")
        self.assertEqual(self.athlete.age, 30)
        self.assertEqual(self.athlete.weight, 75.0)
        self.assertEqual(self.athlete.height, 180.0)
    
    def test_calculate_bmi(self):
        """Test BMI calculation."""
        bmi = self.athlete.calculate_bmi()
        expected_bmi = 75.0 / ((180.0/100) * (180.0/100))
        self.assertAlmostEqual(bmi, expected_bmi, places=2)
    
    def test_get_age_group(self):
        """Test age group categorization."""
        self.assertEqual(self.athlete.get_age_group(), "Adult")
        
        young_athlete = Athlete(name="Jane", age=16)
        self.assertEqual(young_athlete.get_age_group(), "Youth")
        
        old_athlete = Athlete(name="Bob", age=65)
        self.assertEqual(old_athlete.get_age_group(), "Senior")
    
    def test_to_dict(self):
        """Test converting athlete to dictionary."""
        athlete_dict = self.athlete.to_dict()
        self.assertEqual(athlete_dict['name'], "John Doe")
        self.assertEqual(athlete_dict['email'], "john@example.com")
        self.assertEqual(athlete_dict['age'], 30)
    
    def test_from_dict(self):
        """Test creating athlete from dictionary."""
        athlete_dict = {
            'name': 'Jane Smith',
            'email': 'jane@example.com',
            'age': 25,
            'weight': 65.0,
            'height': 165.0
        }
        athlete = Athlete.from_dict(athlete_dict)
        self.assertEqual(athlete.name, 'Jane Smith')
        self.assertEqual(athlete.email, 'jane@example.com')
        self.assertEqual(athlete.age, 25)


class TestExerciseModel(unittest.TestCase):
    """Test cases for the Exercise model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.exercise = Exercise(
            name="Push-ups",
            category=ExerciseCategory.STRENGTH,
            description="Upper body exercise",
            difficulty_level="Intermediate",
            muscle_groups=["Chest", "Shoulders", "Triceps"]
        )
    
    def test_exercise_creation(self):
        """Test creating an exercise."""
        self.assertEqual(self.exercise.name, "Push-ups")
        self.assertEqual(self.exercise.category, ExerciseCategory.STRENGTH)
        self.assertEqual(self.exercise.description, "Upper body exercise")
        self.assertIn("Chest", self.exercise.muscle_groups)
    
    def test_add_muscle_group(self):
        """Test adding a muscle group."""
        self.exercise.add_muscle_group("Core")
        self.assertIn("Core", self.exercise.muscle_groups)
    
    def test_remove_muscle_group(self):
        """Test removing a muscle group."""
        self.exercise.remove_muscle_group("Triceps")
        self.assertNotIn("Triceps", self.exercise.muscle_groups)
    
    def test_to_dict(self):
        """Test converting exercise to dictionary."""
        exercise_dict = self.exercise.to_dict()
        self.assertEqual(exercise_dict['name'], "Push-ups")
        self.assertEqual(exercise_dict['category'], "Strength")
    
    def test_from_dict(self):
        """Test creating exercise from dictionary."""
        exercise_dict = {
            'name': 'Squats',
            'category': 'Strength',
            'description': 'Lower body exercise',
            'difficulty_level': 'Beginner',
            'muscle_groups': ['Quadriceps', 'Glutes']
        }
        exercise = Exercise.from_dict(exercise_dict)
        self.assertEqual(exercise.name, 'Squats')
        self.assertEqual(exercise.category, ExerciseCategory.STRENGTH)
        self.assertIn('Quadriceps', exercise.muscle_groups)


class TestExerciseSetModel(unittest.TestCase):
    """Test cases for the ExerciseSet model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.exercise_set = ExerciseSet(
            exercise_id=1,
            sets=3,
            reps=10,
            weight=50.0,
            rest_time=60
        )
    
    def test_exercise_set_creation(self):
        """Test creating an exercise set."""
        self.assertEqual(self.exercise_set.exercise_id, 1)
        self.assertEqual(self.exercise_set.sets, 3)
        self.assertEqual(self.exercise_set.reps, 10)
        self.assertEqual(self.exercise_set.weight, 50.0)
        self.assertEqual(self.exercise_set.rest_time, 60)
    
    def test_to_dict(self):
        """Test converting exercise set to dictionary."""
        exercise_set_dict = self.exercise_set.to_dict()
        self.assertEqual(exercise_set_dict['exercise_id'], 1)
        self.assertEqual(exercise_set_dict['sets'], 3)
        self.assertEqual(exercise_set_dict['reps'], 10)


class TestWorkoutSessionModel(unittest.TestCase):
    """Test cases for the WorkoutSession model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.session = WorkoutSession(
            name="Chest Day",
            description="Chest-focused workout",
            duration_minutes=60,
            day_of_week=0  # Monday
        )
    
    def test_workout_session_creation(self):
        """Test creating a workout session."""
        self.assertEqual(self.session.name, "Chest Day")
        self.assertEqual(self.session.description, "Chest-focused workout")
        self.assertEqual(self.session.duration_minutes, 60)
        self.assertEqual(self.session.day_of_week, 0)
    
    def test_add_and_remove_exercise(self):
        """Test adding and removing exercises from a session."""
        exercise_set = ExerciseSet(exercise_id=1, sets=3, reps=10)
        self.session.add_exercise(exercise_set)
        self.assertEqual(len(self.session.exercises), 1)
        
        self.session.remove_exercise(1)
        self.assertEqual(len(self.session.exercises), 0)
    
    def test_get_totals(self):
        """Test getting total exercises and sets."""
        self.session.add_exercise(ExerciseSet(exercise_id=1, sets=3, reps=10))
        self.session.add_exercise(ExerciseSet(exercise_id=2, sets=4, reps=8))
        
        self.assertEqual(self.session.get_total_exercises(), 2)
        self.assertEqual(self.session.get_total_sets(), 7)  # 3 + 4


class TestTrainingPlanModel(unittest.TestCase):
    """Test cases for the TrainingPlan model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.plan = TrainingPlan(
            name="4-Week Strength Program",
            description="A program to build strength",
            duration_weeks=4,
            athlete_id=1
        )
    
    def test_training_plan_creation(self):
        """Test creating a training plan."""
        self.assertEqual(self.plan.name, "4-Week Strength Program")
        self.assertEqual(self.plan.description, "A program to build strength")
        self.assertEqual(self.plan.duration_weeks, 4)
        self.assertEqual(self.plan.athlete_id, 1)
    
    def test_add_and_remove_session(self):
        """Test adding and removing sessions from a plan."""
        session = WorkoutSession(name="Session 1", day_of_week=0)
        self.plan.add_session(session)
        self.assertEqual(len(self.plan.sessions), 1)
        
        self.plan.remove_session(session.id)
        self.assertEqual(len(self.plan.sessions), 0)
    
    def test_get_totals(self):
        """Test getting total sessions."""
        session1 = WorkoutSession(name="Session 1", day_of_week=0)
        session2 = WorkoutSession(name="Session 2", day_of_week=2)
        self.plan.add_session(session1)
        self.plan.add_session(session2)
        
        self.assertEqual(self.plan.get_total_sessions(), 2)


class TestFoodModel(unittest.TestCase):
    """Test cases for the Food model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.food = Food(
            name="Grilled Chicken",
            calories=165.0,
            protein=31.0,
            carbs=0.0,
            fat=3.6,
            serving_size="100g",
            category="Protein"
        )
    
    def test_food_creation(self):
        """Test creating a food item."""
        self.assertEqual(self.food.name, "Grilled Chicken")
        self.assertEqual(self.food.calories, 165.0)
        self.assertEqual(self.food.protein, 31.0)
        self.assertEqual(self.food.carbs, 0.0)
        self.assertEqual(self.food.fat, 3.6)
    
    def test_calculate_macros_percentage(self):
        """Test calculating macronutrient percentages."""
        percentages = self.food.calculate_macros_percentage()
        # With 165 calories, 31g protein (124 cal), 0g carbs (0 cal), 3.6g fat (32.4 cal)
        # Total macro calories = 156.4 (close to 165, accounting for rounding)
        expected_protein_pct = round((31 * 4) / 165 * 100, 2)  # ~75.15%
        self.assertAlmostEqual(percentages["protein"], expected_protein_pct, places=1)


class TestMealModel(unittest.TestCase):
    """Test cases for the Meal model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.meal = Meal(
            name="Chicken Salad",
            meal_type="Lunch",
            foods=[
                {'food_id': 1, 'quantity': 150},  # 150g of food
                {'food_id': 2, 'quantity': 100}   # 100g of food
            ]
        )
    
    def test_meal_creation(self):
        """Test creating a meal."""
        self.assertEqual(self.meal.name, "Chicken Salad")
        self.assertEqual(self.meal.meal_type, "Lunch")
        self.assertEqual(len(self.meal.foods), 2)


class TestDietPlanModel(unittest.TestCase):
    """Test cases for the DietPlan model."""
    
    def setUp(self):
        """Set up test fixtures."""
        self.meal = Meal(name="Breakfast", meal_type="Breakfast")
        self.plan = DietPlan(
            name="High-Protein Diet",
            description="A diet plan focused on high protein intake",
            target_calories=2200,
            duration_days=7,
            athlete_id=1,
            meals=[self.meal]
        )
    
    def test_diet_plan_creation(self):
        """Test creating a diet plan."""
        self.assertEqual(self.plan.name, "High-Protein Diet")
        self.assertEqual(self.plan.description, "A diet plan focused on high protein intake")
        self.assertEqual(self.plan.target_calories, 2200)
        self.assertEqual(self.plan.duration_days, 7)
        self.assertEqual(len(self.plan.meals), 1)


if __name__ == '__main__':
    unittest.main()