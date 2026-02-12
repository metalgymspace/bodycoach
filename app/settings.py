"""
Application settings module for the BodyCoach application.

This module defines the Settings class which manages application-wide
configuration including database paths, directories, and UI settings.
"""

import os
from pathlib import Path
from typing import Union


class Settings:
    """
    Application settings class.
    
    Manages application-wide configuration including database paths,
    directories, and UI settings.
    
    Attributes:
        app_name (str): Name of the application
        version (str): Version of the application
        db_path (str): Path to the application database
        data_dir (str): Directory for storing application data
        resources_dir (str): Directory for storing application resources
        window_width (int): Default window width
        window_height (int): Default window height
    """
    
    def __init__(self) -> None:
        """
        Initialize the Settings object with default values.
        
        Creates necessary directories and sets up paths for the application.
        """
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
        
    def _get_db_path(self) -> str:
        """
        Get database path.
        
        Returns:
            str: Path to the application database file
        """
        return os.path.join(self._get_data_dir(), "app.db")
    
    def _get_data_dir(self) -> str:
        """
        Get data directory path.
        
        Creates the data directory if it doesn't exist.
        
        Returns:
            str: Path to the application data directory
        """
        data_dir = os.path.join(os.path.expanduser("~"), ".bodycoach", "data")
        os.makedirs(data_dir, exist_ok=True)
        return data_dir
    
    def _get_resources_dir(self) -> str:
        """
        Get resources directory path.
        
        Looks for resources in multiple possible locations and returns
        the first one that exists. If none are found, creates a default
        resources directory.
        
        Returns:
            str: Path to the application resources directory
        """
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