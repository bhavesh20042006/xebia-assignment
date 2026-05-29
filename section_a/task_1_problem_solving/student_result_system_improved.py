# student_result_system_improved.py
# Highly enhanced, production-grade Student Result Management System.
# Manually optimized with multi-subject tracking, robust input validations, JSON persistence, and deep statistical analytics.

import json
import math
import os
import sys

# ANSI Colors for a premium terminal UI experience (safe fallbacks for older Windows shells)
COLOR_RESET = "\033[0m"
COLOR_HEADER = "\033[95m"
COLOR_BLUE = "\033[94m"
COLOR_GREEN = "\033[92m"
COLOR_YELLOW = "\033[93m"
COLOR_RED = "\033[91m"
COLOR_BOLD = "\033[1m"
COLOR_CYAN = "\033[96m"

# Disable ANSI coloring if running in a non-compatible shell or redirected output
if not sys.stdout.isatty():
    COLOR_RESET = COLOR_HEADER = COLOR_BLUE = COLOR_GREEN = COLOR_YELLOW = COLOR_RED = COLOR_BOLD = COLOR_CYAN = ""


class Student:
    """Represents a student and handles marks, percentage, and grade calculations."""
    
    SUBJECTS = ["Mathematics", "Science", "English"]
    
    def __init__(self, name, roll_no, marks):
        self.name = name
        self.roll_no = roll_no
        self.marks = marks  # Dict: {subject: mark}
        self.total_marks = sum(self.marks.values())
        self.max_possible_marks = len(self.SUBJECTS) * 100
        self.percentage = (self.total_marks / self.max_possible_marks) * 100
        self.grade = self.calculate_overall_grade()

    def calculate_overall_grade(self):
        """Calculates a standard academic letter grade based on the overall percentage."""
        p = self.percentage
        if p >= 90: return 'A+'
        elif p >= 80: return 'A'
        elif p >= 70: return 'B'
        elif p >= 60: return 'C'
        elif p >= 50: return 'D'
        else: return 'F'

    def to_dict(self):
        """Serializes the student record for database storage."""
        return {
            'name': self.name,
            'roll_no': self.roll_no,
            'marks': self.marks,
            'total_marks': self.total_marks,
            'percentage': round(self.percentage, 2),
            'grade': self.grade
        }

    @classmethod
    def from_dict(cls, data):
        """Deserializes a student record from a database entry."""
        return cls(data['name'], data['roll_no'], data['marks'])


class ResultManager:
    """Manages the student result database, persistence, and complex data operations."""
    
    def __init__(self, db_filepath='student_records.json'):
        self.db_filepath = db_filepath
        self.students = {}  # Dict mapping roll_no -> Student object
        self.load_database()

    def load_database(self):
        """Loads student data from the JSON file database."""
        if not os.path.exists(self.db_filepath):
            self.students = {}
            return
        
        try:
            with open(self.db_filepath, 'r') as file:
                data = json.load(file)
                for roll_no, s_data in data.items():
                    self.students[roll_no] = Student.from_dict(s_data)
        except Exception as e:
            print(f"{COLOR_RED}Error loading database: {e}. Starting with an empty database.{COLOR_RESET}")
            self.students = {}

    def save_database(self):
        """Saves current student data to the JSON file database."""
        try:
            serialized_data = {roll_no: s.to_dict() for roll_no, s in self.students.items()}
            with open(self.db_filepath, 'w') as file:
                json.dump(serialized_data, file, indent=4)
        except Exception as e:
            print(f"{COLOR_RED}Error saving database: {e}{COLOR_RESET}")

    def add_student(self, name, roll_no, marks):
        """Adds a student, saving changes immediately to maintain persistence."""
        if roll_no in self.students:
            return False, "Roll number already exists."
        
        student = Student(name, roll_no, marks)
        self.students[roll_no] = student
        self.save_database()
        return True, "Student added successfully."

    def search_student(self, roll_no):
        """Retrieves a student record by roll number."""
        return self.students.get(roll_no)

    def delete_student(self, roll_no):
        """Removes a student record, updating persistence."""
        if roll_no in self.students:
            del self.students[roll_no]
            self.save_database()
            return True
        return False

    def get_all_students(self):
        """Returns all student records sorted by roll number."""
        return sorted(self.students.values(), key=lambda x: x.roll_no)

    def get_topper(self):
        """Identifies and returns the student(s) with the highest percentage."""
        if not self.students:
            return None
        max_percentage = max(s.percentage for s in self.students.values())
        toppers = [s for s in self.students.values() if math.isclose(s.percentage, max_percentage, abs_tol=1e-5)]
        return toppers

    def get_class_statistics(self):
        """Calculates mean, median, standard deviation, and pass rate for the class."""
        if not self.students:
            return None
        
        percentages = [s.percentage for s in self.students.values()]
        n = len(percentages)
        
        # Mean
        mean = sum(percentages) / n
        
        # Median
        sorted_p = sorted(percentages)
        if n % 2 == 1:
            median = sorted_p[n // 2]
        else:
            median = (sorted_p[(n // 2) - 1] + sorted_p[n // 2]) / 2.0
            
        # Standard Deviation
        variance = sum((x - mean) ** 2 for x in percentages) / n
        std_dev = math.sqrt(variance)
        
        # Pass Rate (Pass marks overall percentage >= 50%)
        passed = sum(1 for s in self.students.values() if s.percentage >= 50.0)
        pass_rate = (passed / n) * 100
        
        return {
            'count': n,
            'mean': round(mean, 2),
            'median': round(median, 2),
            'std_dev': round(std_dev, 2),
            'passed': passed,
            'failed': n - passed,
            'pass_rate': round(pass_rate, 2)
        }

    def generate_ascii_histogram(self):
        """Generates an ASCII bar chart depicting grade distribution."""
        grades = ['A+', 'A', 'B', 'C', 'D', 'F']
        counts = {g: 0 for g in grades}
        for s in self.students.values():
            counts[s.grade] = counts.get(s.grade, 0) + 1
            
        max_count = max(counts.values()) if counts.values() else 0
        max_bar_width = 30  # Maximum characters representing a bar
        
        histogram = []
        histogram.append(f"{COLOR_CYAN}--- Grade Distribution Histogram ---{COLOR_RESET}")
        for grade in grades:
            count = counts[grade]
            if max_count > 0:
                bar_len = int((count / max_count) * max_bar_width)
            else:
                bar_len = 0
            bar = '█' * bar_len + '░' * (max_bar_width - bar_len)
            histogram.append(f"  {COLOR_BOLD}{grade:<3}{COLOR_RESET} | {bar} | {count} student(s)")
        return "\n".join(histogram)


# --- Helper Input Validation Functions ---

def get_validated_string(prompt, error_msg="Input cannot be empty."):
    """Prompt user for a non-empty string."""
    while True:
        val = input(prompt).strip()
        if val:
            return val
        print(f"{COLOR_RED}Error: {error_msg}{COLOR_RESET}")

def get_validated_roll_no(prompt, manager):
    """Prompt user for a valid, unique roll number (alphanumeric and characters)."""
    while True:
        roll = input(prompt).strip()
        if not roll:
            print(f"{COLOR_RED}Error: Roll number cannot be empty.{COLOR_RESET}")
            continue
        # Check standard format: simple alphanumeric checks
        if not roll.isalnum():
            print(f"{COLOR_RED}Error: Roll number must be alphanumeric (no spaces/symbols).{COLOR_RESET}")
            continue
        return roll

def get_validated_marks(subject):
    """Prompts and validates subject marks in the range 0 to 100."""
    while True:
        try:
            val_str = input(f"  Enter marks for {COLOR_CYAN}{subject}{COLOR_RESET} (0-100): ").strip()
            val = float(val_str)
            if 0.0 <= val <= 100.0:
                return val
            print(f"{COLOR_RED}Error: Marks must be between 0 and 100.{COLOR_RESET}")
        except ValueError:
            print(f"{COLOR_RED}Error: Invalid numeric format. Please enter a valid number.{COLOR_RESET}")


# --- UI and Display Functions ---

def print_separator(char='=', length=75, color=COLOR_BLUE):
    """Prints a styled separator line."""
    print(f"{color}{char * length}{COLOR_RESET}")

def display_student_card(student):
    """Prints a beautiful summary card for a single student."""
    print_separator('-', 48, COLOR_CYAN)
    print(f"| {COLOR_BOLD}Roll No:{COLOR_RESET} {student.roll_no:<36} |")
    print(f"| {COLOR_BOLD}Name:   {COLOR_RESET} {student.name:<36} |")
    print_separator('-', 48, COLOR_CYAN)
    print(f"| {COLOR_UNDERLINE}Subject{COLOR_RESET:<21} | {COLOR_UNDERLINE}Marks Obtained{COLOR_RESET:<22} |")
    for sub, mark in student.marks.items():
        print(f"| {sub:<15} | {mark:<14.2f} / 100.00 |")
    print_separator('-', 48, COLOR_CYAN)
    print(f"| {COLOR_BOLD}Total Marks:   {COLOR_RESET} {student.total_marks:<6.2f} / {student.max_possible_marks:<16} |")
    print(f"| {COLOR_BOLD}Percentage:    {COLOR_RESET} {student.percentage:<27.2f}% |")
    color = COLOR_GREEN if student.grade != 'F' else COLOR_RED
    print(f"| {COLOR_BOLD}Final Grade:   {COLOR_RESET} {color}{student.grade:<27}{COLOR_RESET} |")
    print_separator('-', 48, COLOR_CYAN)


def display_all_students_table(manager):
    """Renders student list in an aesthetic tabular structure."""
    students = manager.get_all_students()
    if not students:
        print(f"\n{COLOR_YELLOW}No records found in database.{COLOR_RESET}")
        return
        
    print(f"\n{COLOR_HEADER}{COLOR_BOLD}ACTIVE STUDENT REGISTRY{COLOR_RESET}")
    print_separator('=', 84, COLOR_BLUE)
    header = f"| {'Roll No':<10} | {'Name':<20} | {'Math':<8} | {'Sci':<8} | {'Eng':<8} | {'Perc':<8} | {'Grade':<6} |"
    print(f"{COLOR_BOLD}{header}{COLOR_RESET}")
    print_separator('-', 84, COLOR_BLUE)
    for s in students:
        m_math = s.marks.get("Mathematics", 0.0)
        m_sci = s.marks.get("Science", 0.0)
        m_eng = s.marks.get("English", 0.0)
        grade_color = COLOR_GREEN if s.grade != 'F' else COLOR_RED
        print(f"| {s.roll_no:<10} | {s.name:<20} | {m_math:<8.1f} | {m_sci:<8.1f} | {m_eng:<8.1f} | {s.percentage:<7.2f}% | {grade_color}{s.grade:<6}{COLOR_RESET} |")
    print_separator('=', 84, COLOR_BLUE)


def display_analytics_dashboard(manager):
    """Displays comprehensive class statistics and the ASCII histogram."""
    stats = manager.get_class_statistics()
    if not stats:
        print(f"\n{COLOR_YELLOW}No records available to analyze.{COLOR_RESET}")
        return
        
    print(f"\n{COLOR_HEADER}{COLOR_BOLD}CLASS PERFORMANCE ANALYTICS DASHBOARD{COLOR_RESET}")
    print_separator('=', 50, COLOR_CYAN)
    print(f"  {COLOR_BOLD}Total Registered:{COLOR_RESET} {stats['count']} student(s)")
    print(f"  {COLOR_BOLD}Class Mean:      {COLOR_RESET} {stats['mean']}%")
    print(f"  {COLOR_BOLD}Class Median:    {COLOR_RESET} {stats['median']}%")
    print(f"  {COLOR_BOLD}Std Deviation:   {COLOR_RESET} {stats['std_dev']}%")
    
    pass_color = COLOR_GREEN if stats['pass_rate'] >= 70.0 else COLOR_YELLOW
    print(f"  {COLOR_BOLD}Pass / Fail:     {COLOR_RESET} {COLOR_GREEN}{stats['passed']} Pass{COLOR_RESET} / {COLOR_RED}{stats['failed']} Fail{COLOR_RESET}")
    print(f"  {COLOR_BOLD}Overall Pass Rate:{COLOR_RESET} {pass_color}{stats['pass_rate']}%{COLOR_RESET}")
    print_separator('-', 50, COLOR_CYAN)
    
    # Render dynamic ASCII histogram
    print(manager.generate_ascii_histogram())
    print_separator('=', 50, COLOR_CYAN)


def main():
    manager = ResultManager()
    
    while True:
        print(f"\n{COLOR_BOLD}{COLOR_BLUE}================================================={COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_BLUE}   STUDENT RESULT MANAGEMENT SYSTEM (PRO V2.0)   {COLOR_RESET}")
        print(f"{COLOR_BOLD}{COLOR_BLUE}================================================={COLOR_RESET}")
        print(f"  {COLOR_BOLD}1.{COLOR_RESET} Add Student Record")
        print(f"  {COLOR_BOLD}2.{COLOR_RESET} View Active Registry (Table)")
        print(f"  {COLOR_BOLD}3.{COLOR_RESET} Search Record by Roll Number")
        print(f"  {COLOR_BOLD}4.{COLOR_RESET} View Topper Details")
        print(f"  {COLOR_BOLD}5.{COLOR_RESET} Class Performance Analytics (Dashboard & Graph)")
        print(f"  {COLOR_BOLD}6.{COLOR_RESET} Delete Student Record")
        print(f"  {COLOR_BOLD}7.{COLOR_RESET} Exit System")
        print_separator('-', 49, COLOR_BLUE)
        
        choice = input(f"{COLOR_BOLD}Choose action (1-7): {COLOR_RESET}").strip()
        
        if choice == '1':
            print(f"\n{COLOR_CYAN}--- Add New Student Record ---{COLOR_RESET}")
            roll = get_validated_roll_no("  Enter unique Roll Number: ", manager)
            
            # Check duplicates beforehand
            if manager.search_student(roll):
                print(f"{COLOR_RED}Error: Roll number '{roll}' already exists in the system.{COLOR_RESET}")
                continue
                
            name = get_validated_string("  Enter Student Full Name: ")
            
            # Gather subject marks
            marks = {}
            for sub in Student.SUBJECTS:
                marks[sub] = get_validated_marks(sub)
                
            success, msg = manager.add_student(name, roll, marks)
            if success:
                print(f"\n{COLOR_GREEN}Success: {msg}{COLOR_RESET}")
                # Print single student report card
                display_student_card(manager.search_student(roll))
            else:
                print(f"\n{COLOR_RED}Failure: {msg}{COLOR_RESET}")
                
        elif choice == '2':
            display_all_students_table(manager)
            
        elif choice == '3':
            print(f"\n{COLOR_CYAN}--- Search Student Record ---{COLOR_RESET}")
            roll = get_validated_string("  Enter Roll Number to search: ")
            student = manager.search_student(roll)
            if student:
                print(f"\n{COLOR_GREEN}Record Found!{COLOR_RESET}")
                display_student_card(student)
            else:
                print(f"\n{COLOR_RED}Error: No student found with Roll Number '{roll}'.{COLOR_RESET}")
                
        elif choice == '4':
            toppers = manager.get_topper()
            if not toppers:
                print(f"\n{COLOR_YELLOW}No records available in database.{COLOR_RESET}")
            else:
                print(f"\n{COLOR_GREEN}{COLOR_BOLD}★ HIGHEST PERFORMING CLASS TOPPER(S) ★{COLOR_RESET}")
                for s in toppers:
                    display_student_card(s)
                    
        elif choice == '5':
            display_analytics_dashboard(manager)
            
        elif choice == '6':
            print(f"\n{COLOR_CYAN}--- Delete Student Record ---{COLOR_RESET}")
            roll = get_validated_string("  Enter Roll Number to delete: ")
            student = manager.search_student(roll)
            if not student:
                print(f"{COLOR_RED}Error: Student with Roll Number '{roll}' not found.{COLOR_RESET}")
                continue
                
            confirm = input(f"  Are you sure you want to permanently delete {COLOR_RED}{student.name}{COLOR_RESET} (Roll: {roll})? (y/N): ").strip().lower()
            if confirm == 'y':
                if manager.delete_student(roll):
                    print(f"\n{COLOR_GREEN}Success: Record deleted successfully.{COLOR_RESET}")
                else:
                    print(f"\n{COLOR_RED}Error occurred during deletion.{COLOR_RESET}")
            else:
                print(f"\n{COLOR_YELLOW}Deletion canceled.{COLOR_RESET}")
                
        elif choice == '7':
            print(f"\n{COLOR_GREEN}Autosaving data to '{manager.db_filepath}'... Goodbye!{COLOR_RESET}")
            break
            
        else:
            print(f"\n{COLOR_RED}Invalid option selected. Please select a number from 1 to 7.{COLOR_RESET}")


if __name__ == '__main__':
    try:
        main()
    except KeyboardInterrupt:
        print(f"\n\n{COLOR_YELLOW}System interrupted by user. Exiting safely...{COLOR_RESET}")
        sys.exit(0)
