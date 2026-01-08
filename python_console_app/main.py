
"""
Student Registration Console Application
Main entry point for the application
"""

from src.controllers.registration_controller import RegistrationController
from src.utils.console_utils import ConsoleUtils


def main():
    """Main function to run the student registration application"""
    try:
        ConsoleUtils.display_welcome()
        controller = RegistrationController()
        controller.start_registration()
        
    except KeyboardInterrupt:
        ConsoleUtils.display_message("\n\nRegistration cancelled by user.", "warning")
    except Exception as e:
        ConsoleUtils.display_message(f"An error occurred: {str(e)}", "error")
    finally:
        ConsoleUtils.display_message("Thank you for using Student Registration System!", "info")


if __name__ == "__main__":
    main()