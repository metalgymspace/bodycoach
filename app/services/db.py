"""
Database service module for the BodyCoach application.

This module provides a DatabaseService class that handles all database operations
for the BodyCoach application, including CRUD operations for athletes, exercises,
training plans, and diet plans.
"""

import sqlite3
import os
import logging
from typing import List, Dict, Any, Optional, Union
from ..models.athlete import Athlete
from ..models.exercise import Exercise, ExerciseSet, ExerciseCategory
from ..models.plan import TrainingPlan, WorkoutSession
from ..models.diet import Food, Meal, DietPlan
from ..settings import Settings


class DatabaseService:
    """
    Database service for the BodyCoach application.
    
    This class manages all database operations including creating tables,
    inserting, updating, retrieving, and deleting records for various entities
    in the BodyCoach application.
    
    Attributes:
        db_path (str): Path to the SQLite database file
        settings (Settings): Application settings instance
    """
    
    def __init__(self, db_path: Optional[str] = None):
        """
        Initialize the DatabaseService.
        
        Args:
            db_path (Optional[str], optional): Path to the database file. 
                If not provided, uses the path from Settings. Defaults to None.
        
        Raises:
            sqlite3.Error: If there's an issue connecting to the database
        """
        self.settings = Settings()
        self.db_path = db_path or self.settings.db_path
        try:
            self.init_database()
        except sqlite3.Error as e:
            logging.error(f"Failed to initialize database: {e}")
            raise
    
    def init_database(self) -> None:
        """
        Initialize the database with required tables.
        
        Creates all necessary tables if they don't exist, including:
        - athletes: Stores athlete information
        - exercises: Stores exercise definitions
        - plans: Stores training plans
        - plan_sessions: Stores workout sessions within plans
        - session_exercises: Stores exercises within sessions
        - foods: Stores food items
        - meals: Stores meal definitions
        - meal_foods: Junction table for meals and foods
        - diet_plans: Stores diet plans
        - diet_plan_meals: Junction table for diet plans and meals
        
        Raises:
            sqlite3.Error: If there's an issue creating the tables
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            # Create athletes table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS athletes (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    email TEXT UNIQUE,
                    phone TEXT,
                    age INTEGER,
                    gender TEXT,
                    weight REAL,
                    height REAL,
                    fitness_level TEXT DEFAULT 'Beginner',
                    goals TEXT,
                    notes TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create exercises table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS exercises (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    category TEXT NOT NULL,
                    description TEXT,
                    equipment_needed TEXT,
                    difficulty_level TEXT DEFAULT 'Beginner',
                    muscle_groups TEXT,
                    video_url TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create plans table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS plans (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    description TEXT,
                    duration_weeks INTEGER DEFAULT 4,
                    athlete_id INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (athlete_id) REFERENCES athletes (id)
                )
            ''')
            
            # Create plan_sessions table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS plan_sessions (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    plan_id INTEGER,
                    name TEXT NOT NULL,
                    description TEXT,
                    duration_minutes INTEGER DEFAULT 60,
                    day_of_week INTEGER DEFAULT 0,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (plan_id) REFERENCES plans (id)
                )
            ''')
            
            # Create session_exercises table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS session_exercises (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    session_id INTEGER,
                    exercise_id INTEGER,
                    sets INTEGER DEFAULT 1,
                    reps INTEGER DEFAULT 10,
                    weight REAL DEFAULT 0.0,
                    rest_time INTEGER DEFAULT 60,
                    notes TEXT,
                    FOREIGN KEY (session_id) REFERENCES plan_sessions (id),
                    FOREIGN KEY (exercise_id) REFERENCES exercises (id)
                )
            ''')
            
            # Create foods table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS foods (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    calories REAL DEFAULT 0.0,
                    protein REAL DEFAULT 0.0,
                    carbs REAL DEFAULT 0.0,
                    fat REAL DEFAULT 0.0,
                    serving_size TEXT,
                    category TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create meals table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS meals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    meal_type TEXT DEFAULT 'Breakfast',
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
                )
            ''')
            
            # Create meal_foods table (many-to-many relationship)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS meal_foods (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    meal_id INTEGER,
                    food_id INTEGER,
                    quantity REAL DEFAULT 1.0,
                    FOREIGN KEY (meal_id) REFERENCES meals (id),
                    FOREIGN KEY (food_id) REFERENCES foods (id)
                )
            ''')
            
            # Create diet_plans table
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS diet_plans (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    name TEXT NOT NULL,
                    description TEXT,
                    target_calories REAL DEFAULT 2000.0,
                    duration_days INTEGER DEFAULT 7,
                    athlete_id INTEGER,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    FOREIGN KEY (athlete_id) REFERENCES athletes (id)
                )
            ''')
            
            # Create diet_plan_meals table (many-to-many relationship)
            cursor.execute('''
                CREATE TABLE IF NOT EXISTS diet_plan_meals (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    diet_plan_id INTEGER,
                    meal_id INTEGER,
                    day_number INTEGER,
                    meal_time TEXT,
                    FOREIGN KEY (diet_plan_id) REFERENCES diet_plans (id),
                    FOREIGN KEY (meal_id) REFERENCES meals (id)
                )
            ''')
            
            conn.commit()
            conn.close()
        except sqlite3.Error as e:
            logging.error(f"Error initializing database: {e}")
            raise
    
    def save_athlete(self, athlete: Athlete) -> int:
        """
        Save an athlete to the database.
        
        Inserts a new athlete if the athlete.id is None, otherwise updates the existing athlete.
        
        Args:
            athlete (Athlete): The athlete object to save
            
        Returns:
            int: The ID of the saved athlete
            
        Raises:
            sqlite3.Error: If there's an issue with the database operation
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            if athlete.id is None:
                # Insert new athlete
                cursor.execute('''
                    INSERT INTO athletes (name, email, phone, age, gender, weight, height, 
                                          fitness_level, goals, notes)
                    VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
                ''', (athlete.name, athlete.email, athlete.phone, athlete.age, athlete.gender,
                      athlete.weight, athlete.height, athlete.fitness_level, athlete.goals, athlete.notes))
                athlete.id = cursor.lastrowid
            else:
                # Update existing athlete
                cursor.execute('''
                    UPDATE athletes SET name=?, email=?, phone=?, age=?, gender=?, weight=?, height=?,
                                      fitness_level=?, goals=?, notes=?, updated_at=CURRENT_TIMESTAMP
                    WHERE id=?
                ''', (athlete.name, athlete.email, athlete.phone, athlete.age, athlete.gender,
                      athlete.weight, athlete.height, athlete.fitness_level, athlete.goals, 
                      athlete.notes, athlete.id))
            
            conn.commit()
            conn.close()
            return athlete.id
        except sqlite3.Error as e:
            logging.error(f"Error saving athlete: {e}")
            raise
    
    def get_athlete(self, athlete_id: int) -> Optional[Athlete]:
        """
        Get an athlete by ID.
        
        Args:
            athlete_id (int): The ID of the athlete to retrieve
            
        Returns:
            Optional[Athlete]: The athlete object if found, None otherwise
            
        Raises:
            sqlite3.Error: If there's an issue with the database operation
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM athletes WHERE id = ?', (athlete_id,))
            row = cursor.fetchone()
            
            conn.close()
            
            if row:
                return Athlete(
                    id=row[0], name=row[1], email=row[2], phone=row[3], age=row[4],
                    gender=row[5], weight=row[6], height=row[7], fitness_level=row[8],
                    goals=row[9], notes=row[10], created_at=row[11], updated_at=row[12]
                )
            return None
        except sqlite3.Error as e:
            logging.error(f"Error getting athlete: {e}")
            raise
    
    def get_all_athletes(self) -> List[Athlete]:
        """
        Get all athletes from the database.
        
        Returns:
            List[Athlete]: A list of all athlete objects in the database
            
        Raises:
            sqlite3.Error: If there's an issue with the database operation
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('SELECT * FROM athletes ORDER BY name')
            rows = cursor.fetchall()
            
            athletes = []
            for row in rows:
                athletes.append(Athlete(
                    id=row[0], name=row[1], email=row[2], phone=row[3], age=row[4],
                    gender=row[5], weight=row[6], height=row[7], fitness_level=row[8],
                    goals=row[9], notes=row[10], created_at=row[11], updated_at=row[12]
                ))
            
            conn.close()
            return athletes
        except sqlite3.Error as e:
            logging.error(f"Error getting all athletes: {e}")
            raise
    
    def delete_athlete(self, athlete_id: int) -> bool:
        """
        Delete an athlete by ID.
        
        Args:
            athlete_id (int): The ID of the athlete to delete
            
        Returns:
            bool: True if the athlete was successfully deleted, False otherwise
            
        Raises:
            sqlite3.Error: If there's an issue with the database operation
        """
        try:
            conn = sqlite3.connect(self.db_path)
            cursor = conn.cursor()
            
            cursor.execute('DELETE FROM athletes WHERE id = ?', (athlete_id,))
            deleted = cursor.rowcount > 0
            
            conn.commit()
            conn.close()
            return deleted
        except sqlite3.Error as e:
            logging.error(f"Error deleting athlete: {e}")
            raise
    
    def save_exercise(self, exercise: Exercise) -> int:
        """Save an exercise to the database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        muscle_groups_str = ','.join(exercise.muscle_groups) if exercise.muscle_groups else ''
        
        if exercise.id is None:
            # Insert new exercise
            cursor.execute('''
                INSERT INTO exercises (name, category, description, equipment_needed, 
                                       difficulty_level, muscle_groups, video_url)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (exercise.name, exercise.category.value, exercise.description, 
                  exercise.equipment_needed, exercise.difficulty_level, 
                  muscle_groups_str, exercise.video_url))
            exercise.id = cursor.lastrowid
        else:
            # Update existing exercise
            cursor.execute('''
                UPDATE exercises SET name=?, category=?, description=?, equipment_needed=?,
                                   difficulty_level=?, muscle_groups=?, video_url=?,
                                   updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (exercise.name, exercise.category.value, exercise.description, 
                  exercise.equipment_needed, exercise.difficulty_level, 
                  muscle_groups_str, exercise.video_url, exercise.id))
        
        conn.commit()
        conn.close()
        return exercise.id
    
    def get_exercise(self, exercise_id: int) -> Optional[Exercise]:
        """Get an exercise by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM exercises WHERE id = ?', (exercise_id,))
        row = cursor.fetchone()
        
        conn.close()
        
        if row:
            muscle_groups = row[6].split(',') if row[6] else []
            # Convert category string back to enum
            try:
                category_enum = ExerciseCategory(row[2])
            except ValueError:
                category_enum = ExerciseCategory.STRENGTH  # default fallback
                
            return Exercise(
                id=row[0], name=row[1], category=category_enum, description=row[3],
                equipment_needed=row[4], difficulty_level=row[5], 
                muscle_groups=muscle_groups, video_url=row[7], 
                created_at=row[8], updated_at=row[9]
            )
        return None
    
    def get_all_exercises(self) -> List[Exercise]:
        """Get all exercises."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM exercises ORDER BY name')
        rows = cursor.fetchall()
        
        exercises = []
        for row in rows:
            muscle_groups = row[6].split(',') if row[6] else []
            # Convert category string back to enum
            try:
                category_enum = ExerciseCategory(row[2])
            except ValueError:
                category_enum = ExerciseCategory.STRENGTH  # default fallback
                
            exercises.append(Exercise(
                id=row[0], name=row[1], category=category_enum, description=row[3],
                equipment_needed=row[4], difficulty_level=row[5], 
                muscle_groups=muscle_groups, video_url=row[7], 
                created_at=row[8], updated_at=row[9]
            ))
        
        conn.close()
        return exercises
    
    def delete_exercise(self, exercise_id: int) -> bool:
        """Delete an exercise by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('DELETE FROM exercises WHERE id = ?', (exercise_id,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        return deleted
    
    def save_training_plan(self, plan: TrainingPlan) -> int:
        """Save a training plan to the database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if plan.id is None:
            # Insert new plan
            cursor.execute('''
                INSERT INTO plans (name, description, duration_weeks, athlete_id)
                VALUES (?, ?, ?, ?)
            ''', (plan.name, plan.description, plan.duration_weeks, plan.athlete_id))
            plan.id = cursor.lastrowid
        else:
            # Update existing plan
            cursor.execute('''
                UPDATE plans SET name=?, description=?, duration_weeks=?, athlete_id=?,
                                 updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (plan.name, plan.description, plan.duration_weeks, plan.athlete_id, plan.id))
        
        # Save sessions associated with this plan
        for session in plan.sessions:
            if session.id is None:
                # Insert new session
                cursor.execute('''
                    INSERT INTO plan_sessions (plan_id, name, description, duration_minutes, day_of_week)
                    VALUES (?, ?, ?, ?, ?)
                ''', (plan.id, session.name, session.description, session.duration_minutes, session.day_of_week))
                session.id = cursor.lastrowid
            else:
                # Update existing session
                cursor.execute('''
                    UPDATE plan_sessions SET name=?, description=?, duration_minutes=?, day_of_week=?,
                                          updated_at=CURRENT_TIMESTAMP
                    WHERE id=?
                ''', (session.name, session.description, session.duration_minutes, 
                      session.day_of_week, session.id))
            
            # Save exercises for this session
            for exercise in session.exercises:
                # Check if this exercise set already exists
                cursor.execute('''
                    SELECT id FROM session_exercises 
                    WHERE session_id=? AND exercise_id=?
                ''', (session.id, exercise.exercise_id))
                
                existing_row = cursor.fetchone()
                if existing_row:
                    # Update existing exercise in session
                    cursor.execute('''
                        UPDATE session_exercises SET sets=?, reps=?, weight=?, rest_time=?, notes=?
                        WHERE id=?
                    ''', (exercise.sets, exercise.reps, exercise.weight, 
                          exercise.rest_time, exercise.notes, existing_row[0]))
                else:
                    # Insert new exercise in session
                    cursor.execute('''
                        INSERT INTO session_exercises (session_id, exercise_id, sets, reps, weight, rest_time, notes)
                        VALUES (?, ?, ?, ?, ?, ?, ?)
                    ''', (session.id, exercise.exercise_id, exercise.sets, exercise.reps, 
                          exercise.weight, exercise.rest_time, exercise.notes))
        
        conn.commit()
        conn.close()
        return plan.id
    
    def get_training_plan(self, plan_id: int) -> Optional[TrainingPlan]:
        """Get a training plan by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get the plan
        cursor.execute('SELECT * FROM plans WHERE id = ?', (plan_id,))
        plan_row = cursor.fetchone()
        
        if not plan_row:
            conn.close()
            return None
        
        # Get all sessions for this plan
        cursor.execute('SELECT * FROM plan_sessions WHERE plan_id = ?', (plan_id,))
        session_rows = cursor.fetchall()
        
        sessions = []
        for session_row in session_rows:
            # Get all exercises for this session
            cursor.execute('''
                SELECT * FROM session_exercises WHERE session_id = ?
            ''', (session_row[0],))  # session_row[0] is the session ID
            exercise_rows = cursor.fetchall()
            
            exercises = []
            for exercise_row in exercise_rows:
                exercises.append(ExerciseSet(
                    exercise_id=exercise_row[2],  # exercise_id
                    sets=exercise_row[3],         # sets
                    reps=exercise_row[4],         # reps
                    weight=exercise_row[5],       # weight
                    rest_time=exercise_row[6],    # rest_time
                    notes=exercise_row[7]         # notes
                ))
            
            sessions.append(WorkoutSession(
                id=session_row[0],              # id
                name=session_row[2],            # name
                description=session_row[3],     # description
                duration_minutes=session_row[4], # duration_minutes
                day_of_week=session_row[5],     # day_of_week
                exercises=exercises
            ))
        
        plan = TrainingPlan(
            id=plan_row[0],                   # id
            name=plan_row[1],                 # name
            description=plan_row[2],          # description
            duration_weeks=plan_row[3],       # duration_weeks
            athlete_id=plan_row[4],           # athlete_id
            sessions=sessions
        )
        
        conn.close()
        return plan
    
    def get_all_training_plans(self) -> List[TrainingPlan]:
        """Get all training plans."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM plans ORDER BY name')
        plan_rows = cursor.fetchall()
        
        plans = []
        for plan_row in plan_rows:
            # Get all sessions for this plan
            cursor.execute('SELECT * FROM plan_sessions WHERE plan_id = ?', (plan_row[0],))
            session_rows = cursor.fetchall()
            
            sessions = []
            for session_row in session_rows:
                # Get all exercises for this session
                cursor.execute('''
                    SELECT * FROM session_exercises WHERE session_id = ?
                ''', (session_row[0],))
                exercise_rows = cursor.fetchall()
                
                exercises = []
                for exercise_row in exercise_rows:
                    exercises.append(ExerciseSet(
                        exercise_id=exercise_row[2],
                        sets=exercise_row[3],
                        reps=exercise_row[4],
                        weight=exercise_row[5],
                        rest_time=exercise_row[6],
                        notes=exercise_row[7]
                    ))
                
                sessions.append(WorkoutSession(
                    id=session_row[0],
                    name=session_row[2],
                    description=session_row[3],
                    duration_minutes=session_row[4],
                    day_of_week=session_row[5],
                    exercises=exercises
                ))
            
            plans.append(TrainingPlan(
                id=plan_row[0],
                name=plan_row[1],
                description=plan_row[2],
                duration_weeks=plan_row[3],
                athlete_id=plan_row[4],
                sessions=sessions
            ))
        
        conn.close()
        return plans
    
    def delete_training_plan(self, plan_id: int) -> bool:
        """Delete a training plan by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Delete associated sessions and exercises first
        cursor.execute('DELETE FROM session_exercises WHERE session_id IN (SELECT id FROM plan_sessions WHERE plan_id = ?)', (plan_id,))
        cursor.execute('DELETE FROM plan_sessions WHERE plan_id = ?', (plan_id,))
        
        # Then delete the plan itself
        cursor.execute('DELETE FROM plans WHERE id = ?', (plan_id,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        return deleted
    
    def save_food(self, food: Food) -> int:
        """Save a food item to the database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if food.id is None:
            # Insert new food
            cursor.execute('''
                INSERT INTO foods (name, calories, protein, carbs, fat, serving_size, category)
                VALUES (?, ?, ?, ?, ?, ?, ?)
            ''', (food.name, food.calories, food.protein, food.carbs, food.fat, 
                  food.serving_size, food.category))
            food.id = cursor.lastrowid
        else:
            # Update existing food
            cursor.execute('''
                UPDATE foods SET name=?, calories=?, protein=?, carbs=?, fat=?, 
                                serving_size=?, category=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (food.name, food.calories, food.protein, food.carbs, food.fat, 
                  food.serving_size, food.category, food.id))
        
        conn.commit()
        conn.close()
        return food.id
    
    def save_meal(self, meal: Meal) -> int:
        """Save a meal to the database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if meal.id is None:
            # Insert new meal
            cursor.execute('''
                INSERT INTO meals (name, meal_type)
                VALUES (?, ?)
            ''', (meal.name, meal.meal_type))
            meal.id = cursor.lastrowid
        else:
            # Update existing meal
            cursor.execute('''
                UPDATE meals SET name=?, meal_type=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (meal.name, meal.meal_type, meal.id))
        
        # Remove existing food associations for this meal
        cursor.execute('DELETE FROM meal_foods WHERE meal_id = ?', (meal.id,))
        
        # Add new food associations
        for food_item in meal.foods:
            cursor.execute('''
                INSERT INTO meal_foods (meal_id, food_id, quantity)
                VALUES (?, ?, ?)
            ''', (meal.id, food_item['food_id'], food_item['quantity']))
        
        conn.commit()
        conn.close()
        return meal.id
    
    def save_diet_plan(self, diet_plan: DietPlan) -> int:
        """Save a diet plan to the database."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        if diet_plan.id is None:
            # Insert new diet plan
            cursor.execute('''
                INSERT INTO diet_plans (name, description, target_calories, duration_days, athlete_id)
                VALUES (?, ?, ?, ?, ?)
            ''', (diet_plan.name, diet_plan.description, diet_plan.target_calories, 
                  diet_plan.duration_days, diet_plan.athlete_id))
            diet_plan.id = cursor.lastrowid
        else:
            # Update existing diet plan
            cursor.execute('''
                UPDATE diet_plans SET name=?, description=?, target_calories=?, 
                                    duration_days=?, athlete_id=?, updated_at=CURRENT_TIMESTAMP
                WHERE id=?
            ''', (diet_plan.name, diet_plan.description, diet_plan.target_calories, 
                  diet_plan.duration_days, diet_plan.athlete_id, diet_plan.id))
        
        # Remove existing meal associations for this diet plan
        cursor.execute('DELETE FROM diet_plan_meals WHERE diet_plan_id = ?', (diet_plan.id,))
        
        # Add new meal associations
        for meal in diet_plan.meals:
            cursor.execute('''
                INSERT INTO diet_plan_meals (diet_plan_id, meal_id, day_number, meal_time)
                VALUES (?, ?, ?, ?)
            ''', (diet_plan.id, meal.id, getattr(meal, 'day_number', 1), getattr(meal, 'meal_time', '08:00')))
        
        conn.commit()
        conn.close()
        return diet_plan.id
    
    def get_food(self, food_id: int) -> Optional[Food]:
        """Get a food item by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM foods WHERE id = ?', (food_id,))
        row = cursor.fetchone()
        
        conn.close()
        
        if row:
            return Food(
                id=row[0], name=row[1], calories=row[2], protein=row[3],
                carbs=row[4], fat=row[5], serving_size=row[6], category=row[7],
                created_at=row[8], updated_at=row[9]
            )
        return None
    
    def get_all_foods(self) -> List[Food]:
        """Get all food items."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM foods ORDER BY name')
        rows = cursor.fetchall()
        
        foods = []
        for row in rows:
            foods.append(Food(
                id=row[0], name=row[1], calories=row[2], protein=row[3],
                carbs=row[4], fat=row[5], serving_size=row[6], category=row[7],
                created_at=row[8], updated_at=row[9]
            ))
        
        conn.close()
        return foods
    
    def delete_food(self, food_id: int) -> bool:
        """Delete a food item by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # First remove any associations in meal_foods table
        cursor.execute('DELETE FROM meal_foods WHERE food_id = ?', (food_id,))
        
        # Then delete the food itself
        cursor.execute('DELETE FROM foods WHERE id = ?', (food_id,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        return deleted
    
    def get_meal(self, meal_id: int) -> Optional[Meal]:
        """Get a meal by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM meals WHERE id = ?', (meal_id,))
        row = cursor.fetchone()
        
        if row:
            # Get all foods associated with this meal
            cursor.execute('''
                SELECT f.*, mf.quantity 
                FROM foods f 
                JOIN meal_foods mf ON f.id = mf.food_id 
                WHERE mf.meal_id = ?
            ''', (meal_id,))
            food_rows = cursor.fetchall()
            
            foods = []
            for food_row in food_rows:
                foods.append({
                    'food_id': food_row[0],
                    'quantity': next((fr[8] for fr in food_rows if fr[0] == food_row[0]), 1.0)
                })
            
            meal = Meal(
                id=row[0], name=row[1], meal_type=row[2],
                created_at=row[3], updated_at=row[4], foods=foods
            )
        else:
            meal = None
        
        conn.close()
        return meal
    
    def get_all_meals(self) -> List[Meal]:
        """Get all meals."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM meals ORDER BY name')
        rows = cursor.fetchall()
        
        meals = []
        for row in rows:
            # Get all foods associated with this meal
            cursor.execute('''
                SELECT f.*, mf.quantity 
                FROM foods f 
                JOIN meal_foods mf ON f.id = mf.food_id 
                WHERE mf.meal_id = ?
            ''', (row[0],))
            food_rows = cursor.fetchall()
            
            foods = []
            for food_row in food_rows:
                foods.append({
                    'food_id': food_row[0],
                    'quantity': next((fr[8] for fr in food_rows if fr[0] == food_row[0]), 1.0)
                })
            
            meals.append(Meal(
                id=row[0], name=row[1], meal_type=row[2],
                created_at=row[3], updated_at=row[4], foods=foods
            ))
        
        conn.close()
        return meals
    
    def delete_meal(self, meal_id: int) -> bool:
        """Delete a meal by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Remove any associations in diet_plan_meals table
        cursor.execute('DELETE FROM diet_plan_meals WHERE meal_id = ?', (meal_id,))
        
        # Remove any associations in meal_foods table
        cursor.execute('DELETE FROM meal_foods WHERE meal_id = ?', (meal_id,))
        
        # Delete the meal itself
        cursor.execute('DELETE FROM meals WHERE id = ?', (meal_id,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        return deleted
    
    def get_diet_plan(self, diet_plan_id: int) -> Optional[DietPlan]:
        """Get a diet plan by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Get the diet plan
        cursor.execute('SELECT * FROM diet_plans WHERE id = ?', (diet_plan_id,))
        plan_row = cursor.fetchone()
        
        if not plan_row:
            conn.close()
            return None
        
        # Get all meals for this diet plan
        cursor.execute('''
            SELECT m.*, dpm.day_number, dpm.meal_time
            FROM meals m
            JOIN diet_plan_meals dpm ON m.id = dpm.meal_id
            WHERE dpm.diet_plan_id = ?
            ORDER BY dpm.day_number, dpm.meal_time
        ''', (diet_plan_id,))
        meal_rows = cursor.fetchall()
        
        meals = []
        for meal_row in meal_rows:
            # Get all foods associated with this meal
            cursor.execute('''
                SELECT f.*, mf.quantity 
                FROM foods f 
                JOIN meal_foods mf ON f.id = mf.food_id 
                WHERE mf.meal_id = ?
            ''', (meal_row[0],))
            food_rows = cursor.fetchall()
            
            foods = []
            for food_row in food_rows:
                foods.append({
                    'food_id': food_row[0],
                    'quantity': next((fr[8] for fr in food_rows if fr[0] == food_row[0]), 1.0)
                })
            
            meal = Meal(
                id=meal_row[0], name=meal_row[1], meal_type=meal_row[2],
                created_at=meal_row[3], updated_at=meal_row[4], foods=foods
            )
            # Add day_number and meal_time attributes if needed
            setattr(meal, 'day_number', meal_row[5] if len(meal_row) > 5 else 1)
            setattr(meal, 'meal_time', meal_row[6] if len(meal_row) > 6 else '08:00')
            
            meals.append(meal)
        
        diet_plan = DietPlan(
            id=plan_row[0], name=plan_row[1], description=plan_row[2],
            target_calories=plan_row[3], duration_days=plan_row[4], 
            athlete_id=plan_row[5], meals=meals,
            created_at=plan_row[6], updated_at=plan_row[7]
        )
        
        conn.close()
        return diet_plan
    
    def get_all_diet_plans(self) -> List[DietPlan]:
        """Get all diet plans."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        cursor.execute('SELECT * FROM diet_plans ORDER BY name')
        plan_rows = cursor.fetchall()
        
        diet_plans = []
        for plan_row in plan_rows:
            # Get all meals for this diet plan
            cursor.execute('''
                SELECT m.*, dpm.day_number, dpm.meal_time
                FROM meals m
                JOIN diet_plan_meals dpm ON m.id = dpm.meal_id
                WHERE dpm.diet_plan_id = ?
                ORDER BY dpm.day_number, dpm.meal_time
            ''', (plan_row[0],))
            meal_rows = cursor.fetchall()
            
            meals = []
            for meal_row in meal_rows:
                # Get all foods associated with this meal
                cursor.execute('''
                    SELECT f.*, mf.quantity 
                    FROM foods f 
                    JOIN meal_foods mf ON f.id = mf.food_id 
                    WHERE mf.meal_id = ?
                ''', (meal_row[0],))
                food_rows = cursor.fetchall()
                
                foods = []
                for food_row in food_rows:
                    foods.append({
                        'food_id': food_row[0],
                        'quantity': next((fr[8] for fr in food_rows if fr[0] == food_row[0]), 1.0)
                    })
                
                meal = Meal(
                    id=meal_row[0], name=meal_row[1], meal_type=meal_row[2],
                    created_at=meal_row[3], updated_at=meal_row[4], foods=foods
                )
                # Add day_number and meal_time attributes if needed
                setattr(meal, 'day_number', meal_row[5] if len(meal_row) > 5 else 1)
                setattr(meal, 'meal_time', meal_row[6] if len(meal_row) > 6 else '08:00')
                
                meals.append(meal)
            
            diet_plans.append(DietPlan(
                id=plan_row[0], name=plan_row[1], description=plan_row[2],
                target_calories=plan_row[3], duration_days=plan_row[4], 
                athlete_id=plan_row[5], meals=meals,
                created_at=plan_row[6], updated_at=plan_row[7]
            ))
        
        conn.close()
        return diet_plans
    
    def delete_diet_plan(self, diet_plan_id: int) -> bool:
        """Delete a diet plan by ID."""
        conn = sqlite3.connect(self.db_path)
        cursor = conn.cursor()
        
        # Remove any associations in diet_plan_meals table
        cursor.execute('DELETE FROM diet_plan_meals WHERE diet_plan_id = ?', (diet_plan_id,))
        
        # Delete the diet plan itself
        cursor.execute('DELETE FROM diet_plans WHERE id = ?', (diet_plan_id,))
        deleted = cursor.rowcount > 0
        
        conn.commit()
        conn.close()
        return deleted