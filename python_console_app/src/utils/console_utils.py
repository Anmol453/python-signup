"""
Console Utilities
Helper functions for console input/output and formatting
"""

import os
from typing import Optional


class ConsoleUtils:
    """Utility class for console operations"""
    
    COLORS = {
        'red': '\033[91m',
        'green': '\033[92m',
        'yellow': '\033[93m',
        'blue': '\033[94m',
        'magenta': '\033[95m',
        'cyan': '\033[96m',
        'white': '\033[97m',
        'bold': '\033[1m',
        'underline': '\033[4m',
        'end': '\033[0m'
    }
    
    @staticmethod
    def clear_screen():
        os.system('cls' if os.name == 'nt' else 'clear')
    
    @staticmethod
    def display_welcome():
        ConsoleUtils.clear_screen()
        print(f"{ConsoleUtils.COLORS['cyan']}{ConsoleUtils.COLORS['bold']}")
        print("=" * 60)
        print("           STUDENT REGISTRATION SYSTEM")
        print("=" * 60)
        print(f"{ConsoleUtils.COLORS['end']}")
        print(f"{ConsoleUtils.COLORS['blue']}Welcome to the Student Registration Console Application{ConsoleUtils.COLORS['end']}")
        print(f"{ConsoleUtils.COLORS['yellow']}Please fill out the following information:{ConsoleUtils.COLORS['end']}")
        print()
    
    @staticmethod
    def display_message(message: str, msg_type: str = "info"):
        """Display a colored message based on type: info, success, warning, error"""
        color_map = {
            'info': 'blue',
            'success': 'green', 
            'warning': 'yellow',
            'error': 'red'
        }
        
        color = ConsoleUtils.COLORS.get(color_map.get(msg_type, 'white'), '')
        end_color = ConsoleUtils.COLORS['end']
        
        print(f"{color}{message}{end_color}")
    
    @staticmethod
    def display_separator():
        print(f"{ConsoleUtils.COLORS['cyan']}{'-' * 50}{ConsoleUtils.COLORS['end']}")
    
    @staticmethod
    def get_input(prompt: str, required: bool = True) -> str:
        while True:
            try:
                user_input = input(f"{ConsoleUtils.COLORS['cyan']}{prompt}{ConsoleUtils.COLORS['end']}")
                
                if required and not user_input.strip():
                    ConsoleUtils.display_message("This field is required. Please enter a value.", "error")
                    continue
                
                return user_input.strip()
                
            except KeyboardInterrupt:
                raise
            except EOFError:
                ConsoleUtils.display_message("\nInput cancelled.", "warning")
                return ""
    
    @staticmethod
    def display_courses(courses: list):
        print(f"{ConsoleUtils.COLORS['yellow']}Available Courses:{ConsoleUtils.COLORS['end']}")
        for i, course in enumerate(courses, 1):
            print(f"  {i}. {course}")
        print()
    
    @staticmethod
    def capitalize_name(name: str) -> str:
        """Capitalize name properly (first letter uppercase, rest lowercase)"""
        if not name:
            return ""
        return name.strip().lower().capitalize()
    
    @staticmethod
    def format_phone_number(phone: str) -> str:
        """Format phone number for display (XXX-XXX-XXXX)"""
        clean_phone = ''.join(filter(str.isdigit, phone))
        if len(clean_phone) == 10:
            return f"{clean_phone[:3]}-{clean_phone[3:6]}-{clean_phone[6:]}"
        return phone
    
    @staticmethod
    def display_student_details(student_dict: dict):
        """Display student details in a formatted table"""
        print(f"\n{ConsoleUtils.COLORS['green']}{ConsoleUtils.COLORS['bold']}")
        print("=" * 60)
        print(f"Hello {student_dict['first_name']}!")
        print("You are registered! Below are your details:")
        print("=" * 60)
        print(f"{ConsoleUtils.COLORS['end']}")
        
        details = [
            ("Student ID", student_dict['student_id']),
            ("First Name", student_dict['first_name']),
            ("Middle Name", student_dict['middle_name'] or "N/A"),
            ("Last Name", student_dict['last_name']),
            ("Date of Birth", student_dict['date_of_birth']),
            ("Phone Number", ConsoleUtils.format_phone_number(student_dict['phone_number'])),
            ("Desired Course", student_dict['desired_course']),
            ("Registration Date", student_dict['registration_date'])
        ]
        
        for label, value in details:
            print(f"{ConsoleUtils.COLORS['cyan']}{label:18}{ConsoleUtils.COLORS['end']}: {value}")
        
        print(f"\n{ConsoleUtils.COLORS['green']}Registration completed successfully!{ConsoleUtils.COLORS['end']}")
        print(f"{ConsoleUtils.COLORS['yellow']}Thank you for registering with us!{ConsoleUtils.COLORS['end']}")
        print("=" * 60)