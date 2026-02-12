"""
QML loader module for the BodyCoach application.

This module handles the loading and registration of QML components
and provides access to controllers for the QML interface.
"""

from PySide6.QtQml import qmlRegisterType
from PySide6.QtCore import QObject
import os
from typing import TYPE_CHECKING, Any

# Import the models and controllers we need to expose to QML
from ..models.athlete import Athlete
from ..models.exercise import Exercise
from ..models.plan import TrainingPlan, WorkoutSession, ExerciseSet
from ..models.diet import Food, Meal, DietPlan
from ..controllers.athlete_controller import AthleteController
from ..controllers.exercise_controller import ExerciseController
from ..controllers.plan_controller import PlanController
from ..repositories.athlete_repo import AthleteRepository
from ..repositories.exercise_repo import ExerciseRepository
from ..repositories.plan_repo import PlanRepository
from ..services.db import DatabaseService
from ..settings import Settings

if TYPE_CHECKING:
    from ..controllers.athlete_controller import AthleteController
    from ..controllers.exercise_controller import ExerciseController
    from ..controllers.plan_controller import PlanController


class QMLLoader(QObject):
    """
    Class responsible for loading and managing QML components.
    
    This class handles the initialization of database connections,
    repositories, and controllers needed by the QML interface.
    
    Attributes:
        db_service (DatabaseService): Service for database operations
        athlete_repo (AthleteRepository): Repository for athlete data
        exercise_repo (ExerciseRepository): Repository for exercise data
        plan_repo (PlanRepository): Repository for training plan data
        athlete_controller (AthleteController): Controller for athlete operations
        exercise_controller (ExerciseController): Controller for exercise operations
        plan_controller (PlanController): Controller for plan operations
    """
    
    def __init__(self) -> None:
        """
        Initialize the QMLLoader with necessary services and controllers.
        
        Sets up the database service, repositories, and controllers
        required by the QML interface.
        """
        super().__init__()
        self.db_service = DatabaseService()
        self.athlete_repo = AthleteRepository(self.db_service)
        self.exercise_repo = ExerciseRepository(self.db_service)
        self.plan_repo = PlanRepository(self.db_service)
        self.athlete_controller: AthleteController = AthleteController(self.athlete_repo)
        self.exercise_controller: ExerciseController = ExerciseController(self.exercise_repo)
        self.plan_controller: PlanController = PlanController(self.plan_repo)
    
    def register_types(self) -> None:
        """
        Register Python classes for use in QML.
        
        This method registers custom components for use in QML files.
        Currently, it's a placeholder that passes without registering anything.
        """
        # Register custom components here
        # Example: qmlRegisterType(YourCustomClass, "YourModule", 1, 0, "YourClass")
        pass
    
    def get_athlete_controller(self) -> "AthleteController":
        """
        Return the athlete controller for QML access.
        
        Returns:
            AthleteController: The controller for athlete operations
        """
        return self.athlete_controller
    
    def get_exercise_controller(self) -> "ExerciseController":
        """
        Return the exercise controller for QML access.
        
        Returns:
            ExerciseController: The controller for exercise operations
        """
        return self.exercise_controller
    
    def get_plan_controller(self) -> "PlanController":
        """
        Return the plan controller for QML access.
        
        Returns:
            PlanController: The controller for plan operations
        """
        return self.plan_controller
    
    def get_main_qml(self) -> str:
        """
        Return the path to the main QML file.
        
        Searches in multiple possible locations for the MainWindow.qml file
        and returns the first one found.
        
        Returns:
            str: Absolute path to the main QML file, or None if not found
        """
        # Handle both relative imports (when used as a module) and absolute imports (when run directly)
        try:
            from ..settings import Settings
        except ImportError:
            # When run as a script, use absolute imports
            from app.settings import Settings
            
        settings = Settings()
        
        # Try different possible locations for the QML file
        possible_paths = [
            os.path.join(os.path.dirname(__file__), "..", "qml", "MainWindow.qml"),
            os.path.join(os.path.dirname(__file__), "qml", "MainWindow.qml"),
            os.path.join(settings.resources_dir, "qml", "MainWindow.qml")
        ]
        
        for path in possible_paths:
            abs_path = os.path.abspath(path)
            if os.path.exists(abs_path):
                return abs_path
        
        # Return None if no path was found
        return ""
        
