"""
Main entry point for the Todo CLI application.

This module serves as the application entry point, instantiating the
TaskManager and UserInterface components and starting the application.
"""

from src.task_manager import TaskManager
from src.user_interface import UserInterface


def main():
    """
    Main entry point for the Todo application.
    
    Instantiates the TaskManager and UserInterface components,
    then starts the application by calling UserInterface.run().
    """
    # Instantiate TaskManager
    task_manager = TaskManager()
    
    # Instantiate UserInterface with TaskManager
    user_interface = UserInterface(task_manager)
    
    # Call UserInterface.run() to start the application
    user_interface.run()


if __name__ == "__main__":
    main()
