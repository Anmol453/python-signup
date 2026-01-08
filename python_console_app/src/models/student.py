"""
Student Model
Represents a student with all their registration details
"""

from datetime import datetime
from typing import Optional


class Student:
    """Student model class to store student information"""
    
    def __init__(self):
        self.student_id: Optional[str] = None
        self.first_name: Optional[str] = None
        self.middle_name: Optional[str] = None
        self.last_name: Optional[str] = None
        self.date_of_birth: Optional[str] = None
        self.phone_number: Optional[str] = None
        self.desired_course: Optional[str] = None
        self.registration_date: Optional[str] = None
    
    def set_student_details(self, first_name: str, middle_name: str, last_name: str,
                           date_of_birth: str, phone_number: str, desired_course: str):
        """Set all student details at once"""
        self.first_name = first_name
        self.middle_name = middle_name
        self.last_name = last_name
        self.date_of_birth = date_of_birth
        self.phone_number = phone_number
        self.desired_course = desired_course
        self.registration_date = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        self.student_id = self._generate_student_id()
    
    def _generate_student_id(self) -> str:
        """Generate a unique student ID"""
        timestamp = int(datetime.now().timestamp() * 1000)
        return f"STU{timestamp}"
    
    def get_full_name(self) -> str:
        """Get the full name of the student"""
        if self.middle_name and self.middle_name.strip():
            return f"{self.first_name} {self.middle_name} {self.last_name}"
        return f"{self.first_name} {self.last_name}"
    
    def to_dict(self) -> dict:
        """Convert student object to dictionary"""
        return {
            'student_id': self.student_id,
            'first_name': self.first_name,
            'middle_name': self.middle_name,
            'last_name': self.last_name,
            'date_of_birth': self.date_of_birth,
            'phone_number': self.phone_number,
            'desired_course': self.desired_course,
            'registration_date': self.registration_date
        }
    
    def __str__(self) -> str:
        return f"Student: {self.get_full_name()} (ID: {self.student_id})"