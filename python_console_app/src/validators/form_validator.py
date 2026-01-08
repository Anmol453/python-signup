"""
Form Validation Module
Contains all validation logic for student registration form
"""

import re
from datetime import datetime, date
from typing import Tuple, List


class FormValidator:
    """Class containing all form validation methods"""
    
    AVAILABLE_COURSES = [
        "Computer Science",
        "Mathematics", 
        "Physics",
        "Chemistry",
        "Biology",
        "English Literature",
        "History",
        "Economics"
    ]
    
    @staticmethod
    def validate_name(name: str, field_name: str) -> Tuple[bool, str]:
        """Validate name fields (first, middle, last name)"""
        if not name or not name.strip():
            return False, f"{field_name} cannot be empty"
        
        name = name.strip()
        
        if len(name) < 2:
            return False, f"{field_name} must be at least 2 characters long"
        
        if len(name) > 50:
            return False, f"{field_name} must be less than 50 characters"
        
        if not re.match(r"^[a-zA-Z\s\-'\.]+$", name):
            return False, f"{field_name} can only contain letters, spaces, hyphens, apostrophes, and periods"
        
        return True, ""
    
    @staticmethod
    def validate_date_of_birth(date_str: str) -> Tuple[bool, str]:
        """Validate date of birth - must be valid date and student must be at least 10 years old"""
        if not date_str or not date_str.strip():
            return False, "Date of birth cannot be empty"
        
        try:
            birth_date = datetime.strptime(date_str.strip(), "%Y-%m-%d").date()
        except ValueError:
            return False, "Invalid date format. Please use YYYY-MM-DD format"
        
        today = date.today()
        if birth_date > today:
            return False, "Date of birth cannot be in the future"
        
        hundred_years_ago = date(today.year - 100, today.month, today.day)
        if birth_date < hundred_years_ago:
            return False, "Date of birth cannot be more than 100 years ago"
        
        age = FormValidator._calculate_age(birth_date)
        if age < 10:
            return False, "Student must be at least 10 years old to register"
        
        return True, ""
    
    @staticmethod
    def validate_phone_number(phone: str) -> Tuple[bool, str]:
        """Validate phone number - must be exactly 10 digits and not contain invalid patterns"""
        if not phone or not phone.strip():
            return False, "Phone number cannot be empty"
        
        clean_phone = re.sub(r'\D', '', phone.strip())
        
        if len(clean_phone) != 10:
            return False, "Phone number must be exactly 10 digits"
        
        # Check for invalid patterns
        invalid_patterns = [
            r'^0{10}$', r'^1{10}$', r'^2{10}$', r'^3{10}$', r'^4{10}$',
            r'^5{10}$', r'^6{10}$', r'^7{10}$', r'^8{10}$', r'^9{10}$',
            r'^(\d)\1{9}$', r'^1234567890$', r'^0987654321$', r'^0123456789$',
        ]
        
        for pattern in invalid_patterns:
            if re.match(pattern, clean_phone):
                return False, "Please enter a valid phone number (not all same digits or sequential)"
        
        if clean_phone.startswith('000') or clean_phone.startswith('111'):
            return False, "Please enter a valid phone number"
        
        return True, ""
    
    @staticmethod
    def validate_course(course: str) -> Tuple[bool, str]:
        """Validate desired course - must be one of the available courses"""
        if not course or not course.strip():
            return False, "Desired course cannot be empty"
        
        if course.strip() not in FormValidator.AVAILABLE_COURSES:
            available = ", ".join(FormValidator.AVAILABLE_COURSES)
            return False, f"Invalid course. Available courses: {available}"
        
        return True, ""
    
    @staticmethod
    def _calculate_age(birth_date: date) -> int:
        """Calculate age from birth date"""
        today = date.today()
        age = today.year - birth_date.year
        
        if today.month < birth_date.month or (today.month == birth_date.month and today.day < birth_date.day):
            age -= 1
        
        return age
    
    @staticmethod
    def get_available_courses() -> List[str]:
        return FormValidator.AVAILABLE_COURSES.copy()