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
        self.engine = None
    
    def register_types(self):
        """Register Python classes for use in QML."""
        # Register custom components here
        # Example: qmlRegisterType(YourCustomClass, "YourModule", 1, 0, "YourClass")
        
        # Register our model classes for QML access
        qmlRegisterType(Athlete, "BodyCoach.Models", 1, 0, "Athlete")
        qmlRegisterType(Exercise, "BodyCoach.Models", 1, 0, "Exercise")
        qmlRegisterType(TrainingPlan, "BodyCoach.Models", 1, 0, "TrainingPlan")
        qmlRegisterType(WorkoutSession, "BodyCoach.Models", 1, 0, "WorkoutSession")
        qmlRegisterType(ExerciseSet, "BodyCoach.Models", 1, 0, "ExerciseSet")
        qmlRegisterType(Food, "BodyCoach.Models", 1, 0, "Food")
        qmlRegisterType(Meal, "BodyCoach.Models", 1, 0, "Meal")
        qmlRegisterType(DietPlan, "BodyCoach.Models", 1, 0, "DietPlan")
        
        # Make controllers available as context properties
        self.engine.rootContext().setContextProperty("athleteController", self.athlete_controller)
        self.engine.rootContext().setContextProperty("exerciseController", self.exercise_controller)
        self.engine.rootContext().setContextProperty("planController", self.plan_controller)
    
    def get_athlete_controller(self):
        """Return the athlete controller for QML access."""
        return self.athlete_controller
    
    def get_exercise_controller(self):
        """Return the exercise controller for QML access."""
        return self.exercise_controller
    
    def get_plan_controller(self):
        """Return the plan controller for QML access."""
        return self.plan_controller
    
    def load_qml(self, engine):
        """Load QML into the provided engine and register types."""
        self.engine = engine
        self.register_types()
        engine.load(self.get_main_qml())
        
        if not engine.rootObjects():
            raise RuntimeError("Failed to load QML file")
    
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
        
        raise FileNotFoundError("MainWindow.qml not found in any of the expected locations")
        
