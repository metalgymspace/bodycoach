# Diet model
from datetime import datetime, date
from typing import List, Dict, Optional


class Food:
    """Represents a food item in the system."""
    
    def __init__(self,
                 id: Optional[int] = None,
                 name: str = "",
                 calories: float = 0.0,
                 protein: float = 0.0,  # in grams
                 carbs: float = 0.0,    # in grams
                 fat: float = 0.0,      # in grams
                 serving_size: str = "",  # e.g. "100g", "1 cup", "1 slice"
                 category: str = "",
                 created_at: datetime = None,
                 updated_at: datetime = None):
        
        self.id = id
        self.name = name
        self.calories = calories
        self.protein = protein
        self.carbs = carbs
        self.fat = fat
        self.serving_size = serving_size
        self.category = category
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def calculate_macros_percentage(self) -> Dict[str, float]:
        """Calculate macronutrient percentages based on calories."""
        if self.calories <= 0:
            return {"protein": 0, "carbs": 0, "fat": 0}
        
        protein_calories = self.protein * 4
        carb_calories = self.carbs * 4
        fat_calories = self.fat * 9
        
        total_macro_calories = protein_calories + carb_calories + fat_calories
        
        # If macro calories don't match total calories, scale them proportionally
        if total_macro_calories != self.calories:
            protein_pct = (protein_calories / self.calories) * 100
            carb_pct = (carb_calories / self.calories) * 100
            fat_pct = (fat_calories / self.calories) * 100
        else:
            protein_pct = (protein_calories / self.calories) * 100
            carb_pct = (carb_calories / self.calories) * 100
            fat_pct = (fat_calories / self.calories) * 100
        
        return {
            "protein": round(protein_pct, 2),
            "carbs": round(carb_pct, 2),
            "fat": round(fat_pct, 2)
        }
    
    def to_dict(self) -> dict:
        """Convert food to dictionary representation."""
        return {
            'id': self.id,
            'name': self.name,
            'calories': self.calories,
            'protein': self.protein,
            'carbs': self.carbs,
            'fat': self.fat,
            'serving_size': self.serving_size,
            'category': self.category,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'macros_percentage': self.calculate_macros_percentage()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create food from dictionary representation."""
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            calories=data.get('calories', 0.0),
            protein=data.get('protein', 0.0),
            carbs=data.get('carbs', 0.0),
            fat=data.get('fat', 0.0),
            serving_size=data.get('serving_size', ''),
            category=data.get('category', ''),
            created_at=datetime.fromisoformat(data.get('created_at')) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data.get('updated_at')) if data.get('updated_at') else datetime.now()
        )


class Meal:
    """Represents a meal in a diet plan."""
    
    def __init__(self,
                 id: Optional[int] = None,
                 name: str = "",
                 foods: List[Dict] = None,  # List of {'food_id': int, 'quantity': float}
                 meal_type: str = "Breakfast",  # Breakfast, Lunch, Dinner, Snack
                 created_at: datetime = None,
                 updated_at: datetime = None):
        
        self.id = id
        self.name = name
        self.foods = foods or []  # List of food items with quantities
        self.meal_type = meal_type
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def get_total_nutrition(self) -> Dict[str, float]:
        """Calculate total nutrition for the meal."""
        total_calories = 0
        total_protein = 0
        total_carbs = 0
        total_fat = 0
        
        # Assuming we have access to food repository to get food details
        # In a real implementation, we'd fetch food details by ID
        for food_item in self.foods:
            # This would normally come from the food repository
            # For now, we'll simulate with placeholder values
            # food = food_repo.get_by_id(food_item['food_id'])
            # quantity = food_item['quantity']
            # total_calories += food.calories * quantity
            # total_protein += food.protein * quantity
            # ...
            pass
        
        return {
            'calories': total_calories,
            'protein': total_protein,
            'carbs': total_carbs,
            'fat': total_fat
        }
    
    def to_dict(self) -> dict:
        """Convert meal to dictionary representation."""
        return {
            'id': self.id,
            'name': self.name,
            'foods': self.foods,
            'meal_type': self.meal_type,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'total_nutrition': self.get_total_nutrition()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create meal from dictionary representation."""
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            foods=data.get('foods', []),
            meal_type=data.get('meal_type', 'Breakfast'),
            created_at=datetime.fromisoformat(data.get('created_at')) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data.get('updated_at')) if data.get('updated_at') else datetime.now()
        )


class DietPlan:
    """Represents a complete diet plan."""
    
    def __init__(self,
                 id: Optional[int] = None,
                 name: str = "",
                 description: str = "",
                 meals: List[Meal] = None,
                 target_calories: float = 2000,
                 duration_days: int = 7,
                 athlete_id: int = None,
                 created_at: datetime = None,
                 updated_at: datetime = None):
        
        self.id = id
        self.name = name
        self.description = description
        self.meals = meals or []
        self.target_calories = target_calories
        self.duration_days = duration_days
        self.athlete_id = athlete_id
        self.created_at = created_at or datetime.now()
        self.updated_at = updated_at or datetime.now()
    
    def get_daily_average_nutrition(self) -> Dict[str, float]:
        """Calculate average daily nutrition for the plan."""
        # Calculate total nutrition across all meals
        total_calories = 0
        total_protein = 0
        total_carbs = 0
        total_fat = 0
        
        for meal in self.meals:
            nutrition = meal.get_total_nutrition()
            total_calories += nutrition['calories']
            total_protein += nutrition['protein']
            total_carbs += nutrition['carbs']
            total_fat += nutrition['fat']
        
        # Return daily averages
        if self.duration_days > 0:
            avg_calories = total_calories / self.duration_days
            avg_protein = total_protein / self.duration_days
            avg_carbs = total_carbs / self.duration_days
            avg_fat = total_fat / self.duration_days
        else:
            avg_calories = avg_protein = avg_carbs = avg_fat = 0
        
        return {
            'calories': round(avg_calories, 2),
            'protein': round(avg_protein, 2),
            'carbs': round(avg_carbs, 2),
            'fat': round(avg_fat, 2)
        }
    
    def to_dict(self) -> dict:
        """Convert diet plan to dictionary representation."""
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'meals': [meal.to_dict() for meal in self.meals],
            'target_calories': self.target_calories,
            'duration_days': self.duration_days,
            'athlete_id': self.athlete_id,
            'created_at': self.created_at.isoformat(),
            'updated_at': self.updated_at.isoformat(),
            'daily_average_nutrition': self.get_daily_average_nutrition()
        }
    
    @classmethod
    def from_dict(cls, data: dict):
        """Create diet plan from dictionary representation."""
        meals_data = data.get('meals', [])
        meals = [Meal.from_dict(meal_data) for meal_data in meals_data]
        
        return cls(
            id=data.get('id'),
            name=data.get('name', ''),
            description=data.get('description', ''),
            meals=meals,
            target_calories=data.get('target_calories', 2000),
            duration_days=data.get('duration_days', 7),
            athlete_id=data.get('athlete_id'),
            created_at=datetime.fromisoformat(data.get('created_at')) if data.get('created_at') else datetime.now(),
            updated_at=datetime.fromisoformat(data.get('updated_at')) if data.get('updated_at') else datetime.now()
        )