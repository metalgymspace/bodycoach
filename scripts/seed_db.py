#!/usr/bin/env python3
"""Script to seed the database with initial data."""

import os
import sys
import json
from pathlib import Path

# Add the app directory to the path so we can import our modules
sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..'))

from app.services.db import DatabaseService
from app.models.exercise import Exercise, ExerciseCategory
from app.models.diet import Food
from app.services.import_service import ImportService


def seed_database(db_path=None):
    """Seed the database with initial data."""
    print("Seeding database...")
    
    # Initialize database service
    db_service = DatabaseService(db_path)
    
    # Get the path to seed data
    seed_dir = Path(__file__).parent.parent / "data" / "seed"
    
    if not seed_dir.exists():
        print(f"Seed data directory does not exist: {seed_dir}")
        return False
    
    import_service = ImportService()
    results = {
        'exercises_added': 0,
        'foods_added': 0
    }
    
    # Seed exercises
    exercises_file = seed_dir / "exercises.json"
    if exercises_file.exists():
        print("Adding exercises...")
        exercises = import_service.import_exercises_from_json(str(exercises_file))
        
        for exercise in exercises:
            # Validate and save each exercise
            if import_service.validate_import_data('exercise', exercise):
                db_service.save_exercise(exercise)
                results['exercises_added'] += 1
        
        print(f"Added {results['exercises_added']} exercises")
    
    # Seed foods
    foods_file = seed_dir / "foods.json"
    if foods_file.exists():
        print("Adding foods...")
        with open(foods_file, 'r', encoding='utf-8') as f:
            foods_data = json.load(f)
        
        for food_data in foods_data:
            food = Food(
                id=food_data.get('id'),
                name=food_data.get('name', ''),
                calories=food_data.get('calories', 0.0),
                protein=food_data.get('protein', 0.0),
                carbs=food_data.get('carbs', 0.0),
                fat=food_data.get('fat', 0.0),
                serving_size=food_data.get('serving_size', ''),
                category=food_data.get('category', '')
            )
            
            # Save food to database
            db_service.save_food(food)
            results['foods_added'] += 1
        
        print(f"Added {results['foods_added']} foods")
    
    print("Database seeding completed!")
    print(f"Total exercises added: {results['exercises_added']}")
    print(f"Total foods added: {results['foods_added']}")
    
    return True


def main():
    """Main function to run the seeding script."""
    # Allow specifying a custom database path as an argument
    db_path = sys.argv[1] if len(sys.argv) > 1 else None
    
    success = seed_database(db_path)
    
    if success:
        print("\n✓ Database seeded successfully!")
        return 0
    else:
        print("\n✗ Error occurred while seeding database.")
        return 1


if __name__ == "__main__":
    sys.exit(main())