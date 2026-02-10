# Application settings
import os
from pathlib import Path


class Settings:
    """Application settings class."""
    
    def __init__(self):
        self.app_name = "BodyCoach"
        self.version = "1.0.0"
        
        # Database settings
        self.db_path = self._get_db_path()
        
        # Directories
        self.data_dir = self._get_data_dir()
        self.resources_dir = self._get_resources_dir()
        
        # UI settings
        self.window_width = 1200
        self.window_height = 800
        
    def _get_db_path(self):
        """Get database path."""
        return os.path.join(self._get_data_dir(), "app.db")
    
    def _get_data_dir(self):
        """Get data directory path."""
        data_dir = os.path.join(os.path.expanduser("~"), ".bodycoach", "data")
        os.makedirs(data_dir, exist_ok=True)
        return data_dir
    
    def _get_resources_dir(self):
        """Get resources directory path."""
        # Look for resources in the package or relative to the app
        possible_paths = [
            os.path.join(os.path.dirname(__file__), "..", "resources"),
            os.path.join(os.path.dirname(__file__), "resources"),
            os.path.join(os.getcwd(), "resources")
        ]
        
        for path in possible_paths:
            abs_path = os.path.abspath(path)
            if os.path.exists(abs_path):
                return abs_path
        
        # If none found, create a default one
        default_path = os.path.join(os.getcwd(), "resources")
        os.makedirs(default_path, exist_ok=True)
        return default_path