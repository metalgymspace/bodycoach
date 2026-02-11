# Diet repository
from typing import List, Optional
from ..models.diet import Food, Meal, DietPlan
from ..services.db import DatabaseService


class FoodRepository:
    """Repository for food data operations."""

    def __init__(self, db_service: DatabaseService):
        self.db = db_service

    def save(self, food: Food) -> Food:
        """Save a food item to the database."""
        food_id = self.db.save_food(food)
        # Retrieve the food again to ensure we have the latest version with ID
        return self.db.get_food(food_id)

    def get_by_id(self, food_id: int) -> Optional[Food]:
        """Get a food item by ID."""
        return self.db.get_food(food_id)

    def get_all(self) -> List[Food]:
        """Get all food items."""
        return self.db.get_all_foods()

    def delete(self, food_id: int) -> bool:
        """Delete a food item by ID."""
        return self.db.delete_food(food_id)

    def search(self, query: str) -> List[Food]:
        """Search foods by name or other criteria."""
        all_foods = self.get_all()

        # Simple search implementation - in a real app, this would be done at the DB level
        query_lower = query.lower()
        results = []

        for food in all_foods:
            if (query_lower in food.name.lower() or
                query_lower in food.category.lower()):
                results.append(food)

        return results

    def get_by_category(self, category: str) -> List[Food]:
        """Get foods by category."""
        all_foods = self.get_all()
        return [f for f in all_foods if f.category.lower() == category.lower()]

    def get_by_calories_range(self, min_calories: float, max_calories: float) -> List[Food]:
        """Get foods within a calorie range per serving."""
        all_foods = self.get_all()
        return [f for f in all_foods if min_calories <= f.calories <= max_calories]


class MealRepository:
    """Repository for meal data operations."""

    def __init__(self, db_service: DatabaseService):
        self.db = db_service

    def save(self, meal: Meal) -> Meal:
        """Save a meal to the database."""
        meal_id = self.db.save_meal(meal)
        # Retrieve the meal again to ensure we have the latest version with ID
        return self.db.get_meal(meal_id)

    def get_by_id(self, meal_id: int) -> Optional[Meal]:
        """Get a meal by ID."""
        return self.db.get_meal(meal_id)

    def get_all(self) -> List[Meal]:
        """Get all meals."""
        return self.db.get_all_meals()

    def delete(self, meal_id: int) -> bool:
        """Delete a meal by ID."""
        return self.db.delete_meal(meal_id)

    def search(self, query: str) -> List[Meal]:
        """Search meals by name or other criteria."""
        all_meals = self.get_all()

        # Simple search implementation - in a real app, this would be done at the DB level
        query_lower = query.lower()
        results = []

        for meal in all_meals:
            if (query_lower in meal.name.lower() or
                query_lower in meal.meal_type.lower()):
                results.append(meal)

        return results

    def get_by_meal_type(self, meal_type: str) -> List[Meal]:
        """Get meals by type (Breakfast, Lunch, Dinner, Snack)."""
        all_meals = self.get_all()
        return [m for m in all_meals if m.meal_type.lower() == meal_type.lower()]

    def get_by_athlete(self, athlete_id: int) -> List[Meal]:
        """Get meals associated with a specific athlete through diet plans."""
        # This would involve checking all diet plans for the athlete and getting their meals
        # For now, returning all meals
        return self.get_all()


class DietPlanRepository:
    """Repository for diet plan data operations."""

    def __init__(self, db_service: DatabaseService):
        self.db = db_service

    def save(self, diet_plan: DietPlan) -> DietPlan:
        """Save a diet plan to the database."""
        diet_plan_id = self.db.save_diet_plan(diet_plan)
        # Retrieve the diet plan again to ensure we have the latest version with ID
        return self.db.get_diet_plan(diet_plan_id)

    def get_by_id(self, diet_plan_id: int) -> Optional[DietPlan]:
        """Get a diet plan by ID."""
        return self.db.get_diet_plan(diet_plan_id)

    def get_all(self) -> List[DietPlan]:
        """Get all diet plans."""
        return self.db.get_all_diet_plans()

    def delete(self, diet_plan_id: int) -> bool:
        """Delete a diet plan by ID."""
        return self.db.delete_diet_plan(diet_plan_id)

    def get_by_athlete(self, athlete_id: int) -> List[DietPlan]:
        """Get all diet plans for a specific athlete."""
        all_diet_plans = self.get_all()
        return [dp for dp in all_diet_plans if dp.athlete_id == athlete_id]

    def get_active_for_athlete(self, athlete_id: int) -> List[DietPlan]:
        """Get active diet plans for an athlete."""
        # In a real implementation, this would check against dates
        # For now, we'll return all plans for the athlete
        return self.get_by_athlete(athlete_id)

    def get_completed_for_athlete(self, athlete_id: int) -> List[DietPlan]:
        """Get completed diet plans for an athlete."""
        # In a real implementation, this would check completion status
        # For now, we'll return an empty list
        return []

    def get_by_name(self, name: str) -> List[DietPlan]:
        """Get diet plans by name (partial match)."""
        all_diet_plans = self.get_all()
        return [dp for dp in all_diet_plans if name.lower() in dp.name.lower()]

    def search(self, query: str) -> List[DietPlan]:
        """Search diet plans by name or description."""
        all_diet_plans = self.get_all()

        query_lower = query.lower()
        results = []

        for plan in all_diet_plans:
            if (query_lower in plan.name.lower() or
                query_lower in plan.description.lower()):
                results.append(plan)

        return results