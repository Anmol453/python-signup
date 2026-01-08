"""
Registration Controller
Main controller for handling student registration flow
"""

from src.services.form_service import FormService
from src.utils.console_utils import ConsoleUtils


class RegistrationController:
    """Controller class for managing the registration process"""
    
    def __init__(self):
        self.form_service = FormService()
        self.registered_students = []
    
    def start_registration(self):
        """Start the student registration process with option to register multiple students"""
        try:
            while True:
                ConsoleUtils.display_message("Please provide the following information:", "info")
                ConsoleUtils.display_separator()
                print()
                
                student = self.form_service.collect_student_data()
                self._register_student(student)
                self._display_registration_success(student)
                
                # Ask if user wants to register another student
                if not self._ask_for_another_registration():
                    break
                    
        except Exception as e:
            ConsoleUtils.display_message(f"Registration failed: {str(e)}", "error")
            raise
    
    def _register_student(self, student):
        """Register the student (add to internal storage)"""
        self.registered_students.append(student)
        ConsoleUtils.display_message(f"\nProcessing registration for {student.get_full_name()}...", "info")
        
        import time
        time.sleep(1)
    
    def _display_registration_success(self, student):
        """Display registration success message and student details"""
        ConsoleUtils.clear_screen()
        ConsoleUtils.display_student_details(student.to_dict())
        
        print(f"\n{ConsoleUtils.COLORS['blue']}Registration Statistics:{ConsoleUtils.COLORS['end']}")
        print(f"Total students registered in this session: {len(self.registered_students)}")
    
    def _ask_for_another_registration(self) -> bool:
        """Ask user if they want to register another student"""
        print(f"\n{ConsoleUtils.COLORS['yellow']}{'='*50}{ConsoleUtils.COLORS['end']}")
        
        while True:
            try:
                choice = ConsoleUtils.get_input(
                    "Would you like to register another student? (y/n): ", 
                    required=True
                ).lower().strip()
                
                if choice in ['y', 'yes']:
                    ConsoleUtils.clear_screen()
                    ConsoleUtils.display_welcome()
                    return True
                elif choice in ['n', 'no']:
                    ConsoleUtils.display_message("\nThank you for using the Student Registration System!", "success")
                    self._display_final_summary()
                    return False
                else:
                    ConsoleUtils.display_message("Please enter 'y' for yes or 'n' for no.", "error")
                    
            except KeyboardInterrupt:
                ConsoleUtils.display_message("\n\nRegistration session ended.", "warning")
                return False
    
    def _display_final_summary(self):
        """Display final summary of all registered students"""
        if len(self.registered_students) > 1:
            print(f"\n{ConsoleUtils.COLORS['green']}{ConsoleUtils.COLORS['bold']}")
            print("=" * 60)
            print("SESSION SUMMARY")
            print("=" * 60)
            print(f"{ConsoleUtils.COLORS['end']}")
            
            print(f"{ConsoleUtils.COLORS['cyan']}Total students registered: {len(self.registered_students)}{ConsoleUtils.COLORS['end']}")
            print(f"{ConsoleUtils.COLORS['yellow']}Registered students:{ConsoleUtils.COLORS['end']}")
            
            for i, student in enumerate(self.registered_students, 1):
                print(f"  {i}. {student.get_full_name()} - {student.desired_course}")
            
            print("=" * 60)
    
    def get_registered_students(self):
        return self.registered_students.copy()