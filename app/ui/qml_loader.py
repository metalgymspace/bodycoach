# QML loader module
from PySide6.QtQml import qmlRegisterType
from PySide6.QtCore import QObject
import os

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


class QMLLoader(QObject):
    """Class responsible for loading and managing QML components."""
    
    def __init__(self):
        super().__init__()
        self.db_service = DatabaseService()
        self.athlete_repo = AthleteRepository(self.db_service)
        self.exercise_repo = ExerciseRepository(self.db_service)
        self.plan_repo = PlanRepository(self.db_service)
        self.athlete_controller = AthleteController(self.athlete_repo)
        self.exercise_controller = ExerciseController(self.exercise_repo)
        self.plan_controller = PlanController(self.plan_repo)
    
    def register_types(self):
        """Register Python classes for use in QML."""
        # Register custom components here
        # Example: qmlRegisterType(YourCustomClass, "YourModule", 1, 0, "YourClass")
        pass
    
    def get_athlete_controller(self):
        """Return the athlete controller for QML access."""
        return self.athlete_controller
    
    def get_exercise_controller(self):
        """Return the exercise controller for QML access."""
        return self.exercise_controller
    
    def get_plan_controller(self):
        """Return the plan controller for QML access."""
        return self.plan_controller
    
    def get_main_qml(self):
        """Return the path to the main QML file."""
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
        
