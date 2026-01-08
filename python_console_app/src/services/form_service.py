"""
Form Service
Handles form data collection and processing
"""

from src.models.student import Student
from src.validators.form_validator import FormValidator
from src.utils.console_utils import ConsoleUtils


class FormService:
    """Service class for handling form operations"""
    
    def __init__(self):
        self.validator = FormValidator()
    
    def collect_student_data(self) -> Student:
        """Collect all student data through console input"""
        student = Student()
        
        first_name = self._get_validated_input(
            "Enter First Name: ",
            self.validator.validate_name,
            "First Name"
        )
        
        middle_name = self._get_optional_name("Enter Middle Name (optional, press Enter to skip): ")
        
        last_name = self._get_validated_input(
            "Enter Last Name: ",
            self.validator.validate_name,
            "Last Name"
        )
        
        date_of_birth = self._get_date_of_birth()
        phone_number = self._get_phone_number()
        desired_course = self._get_desired_course()
        
        student.set_student_details(
            first_name=ConsoleUtils.capitalize_name(first_name),
            middle_name=ConsoleUtils.capitalize_name(middle_name) if middle_name else "",
            last_name=ConsoleUtils.capitalize_name(last_name),
            date_of_birth=date_of_birth,
            phone_number=phone_number,
            desired_course=desired_course
        )
        
        return student
    
    def _get_validated_input(self, prompt: str, validator_func, field_name: str) -> str:
        """Get input with validation"""
        while True:
            user_input = ConsoleUtils.get_input(prompt)
            is_valid, error_message = validator_func(user_input, field_name)
            
            if is_valid:
                return user_input
            else:
                ConsoleUtils.display_message(f"Error: {error_message}", "error")
                print()
    
    def _get_optional_name(self, prompt: str) -> str:
        """Get optional name input"""
        while True:
            user_input = ConsoleUtils.get_input(prompt, required=False)
            
            if not user_input:
                return ""
            
            is_valid, error_message = self.validator.validate_name(user_input, "Middle Name")
            
            if is_valid:
                return user_input
            else:
                ConsoleUtils.display_message(f"Error: {error_message}", "error")
                print()
    
    def _get_date_of_birth(self) -> str:
        """Get and validate date of birth"""
        ConsoleUtils.display_message("Date format: YYYY-MM-DD (e.g., 2010-05-15)", "info")
        
        while True:
            date_input = ConsoleUtils.get_input("Enter Date of Birth: ")
            is_valid, error_message = self.validator.validate_date_of_birth(date_input)
            
            if is_valid:
                return date_input
            else:
                ConsoleUtils.display_message(f"Error: {error_message}", "error")
                print()
    
    def _get_phone_number(self) -> str:
        """Get and validate phone number"""
        ConsoleUtils.display_message("Enter 10-digit phone number (digits only)", "info")
        
        while True:
            phone_input = ConsoleUtils.get_input("Enter Phone Number: ")
            is_valid, error_message = self.validator.validate_phone_number(phone_input)
            
            if is_valid:
                return ''.join(filter(str.isdigit, phone_input))
            else:
                ConsoleUtils.display_message(f"Error: {error_message}", "error")
                print()
    
    def _get_desired_course(self) -> str:
        """Get and validate desired course"""
        courses = self.validator.get_available_courses()
        
        print()
        ConsoleUtils.display_courses(courses)
        ConsoleUtils.display_message("You can enter the course name or number from the list above", "info")
        
        while True:
            course_input = ConsoleUtils.get_input("Enter Desired Course: ")
            
            if course_input.isdigit():
                course_num = int(course_input)
                if 1 <= course_num <= len(courses):
                    return courses[course_num - 1]
                else:
                    ConsoleUtils.display_message(f"Error: Please enter a number between 1 and {len(courses)}", "error")
                    continue
            
            is_valid, error_message = self.validator.validate_course(course_input)
            
            if is_valid:
                return course_input
            else:
                ConsoleUtils.display_message(f"Error: {error_message}", "error")
                print()