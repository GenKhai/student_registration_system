"""
Student Registration System
A system to manage student records with add, delete, list, and update operations.
"""

class StudentRegistrationSystem:
    """Manages student records with CRUD operations."""
    
    def __init__(self):
        """Initialize the system with an empty student list."""
        self.students = []
        self.student_id_counter = 1
    
    def add_student(self, name, email, phone, major):
        """
        Add a new student to the system.
        
        Args:
            name (str): Student's full name
            email (str): Student's email address
            phone (str): Student's phone number
            major (str): Student's major/course
            
        Returns:
            dict: The newly created student record
        """
        student = {
            'id': self.student_id_counter,
            'name': name,
            'email': email,
            'phone': phone,
            'major': major
        }
        self.students.append(student)
        self.student_id_counter += 1
        print(f"✓ Student '{name}' added successfully with ID {student['id']}")
        return student
    
    def delete_student(self, student_id):
        """
        Delete a student from the system by ID.
        
        Args:
            student_id (int): The ID of the student to delete
            
        Returns:
            bool: True if student was deleted, False if not found
        """
        for i, student in enumerate(self.students):
            if student['id'] == student_id:
                deleted_name = student['name']
                self.students.pop(i)
                print(f"✓ Student '{deleted_name}' (ID: {student_id}) deleted successfully")
                return True
        print(f"✗ Student with ID {student_id} not found")
        return False
    
    def list_students(self, limit=4):
        """
        List students in the system.
        
        Args:
            limit (int): Maximum number of students to display (default: 4)
            
        Returns:
            list: List of students (up to limit)
        """
        if not self.students:
            print("No students in the system")
            return []
        
        students_to_display = self.students[:limit]
        print(f"\n{'='*80}")
        print(f"Student List (Showing {len(students_to_display)} of {len(self.students)} students)")
        print(f"{'='*80}")
        print(f"{'ID':<5} {'Name':<20} {'Email':<25} {'Phone':<15} {'Major':<15}")
        print(f"{'-'*80}")
        
        for student in students_to_display:
            print(f"{student['id']:<5} {student['name']:<20} {student['email']:<25} "
                  f"{student['phone']:<15} {student['major']:<15}")
        
        print(f"{'='*80}\n")
        return students_to_display
    
    def update_student(self, student_id, **kwargs):
        """
        Update a student's information.
        
        Args:
            student_id (int): The ID of the student to update
            **kwargs: Fields to update (name, email, phone, major)
            
        Returns:
            dict: The updated student record, or None if not found
        """
        for student in self.students:
            if student['id'] == student_id:
                # Update only the fields provided
                for key, value in kwargs.items():
                    if key in student:
                        old_value = student[key]
                        student[key] = value
                        print(f"✓ Updated {key}: '{old_value}' → '{value}'")
                    else:
                        print(f"✗ Field '{key}' does not exist")
                
                print(f"✓ Student ID {student_id} updated successfully\n")
                return student
        
        print(f"✗ Student with ID {student_id} not found")
        return None
    
    def get_student(self, student_id):
        """
        Get a specific student by ID.
        
        Args:
            student_id (int): The ID of the student to retrieve
            
        Returns:
            dict: The student record, or None if not found
        """
        for student in self.students:
            if student['id'] == student_id:
                return student
        return None
    
    def list_all_students(self):
        """
        List all students in the system.
        
        Returns:
            list: All student records
        """
        if not self.students:
            print("No students in the system")
            return []
        
        print(f"\n{'='*80}")
        print(f"All Students ({len(self.students)} total)")
        print(f"{'='*80}")
        print(f"{'ID':<5} {'Name':<20} {'Email':<25} {'Phone':<15} {'Major':<15}")
        print(f"{'-'*80}")
        
        for student in self.students:
            print(f"{student['id']:<5} {student['name']:<20} {student['email']:<25} "
                  f"{student['phone']:<15} {student['major']:<15}")
        
        print(f"{'='*80}\n")
        return self.students


# Example usage and demonstration
if __name__ == '__main__':
    # Create system instance
    system = StudentRegistrationSystem()
    
    # Add students
    print("--- Adding Students ---\n")
    system.add_student("John Smith", "john.smith@edu.com", "555-0101", "Computer Science")
    system.add_student("Maria Garcia", "maria.garcia@edu.com", "555-0102", "Business Administration")
    system.add_student("Ahmed Hassan", "ahmed.hassan@edu.com", "555-0103", "Engineering")
    system.add_student("Sophie Chen", "sophie.chen@edu.com", "555-0104", "Data Science")
    system.add_student("Robert Johnson", "robert.j@edu.com", "555-0105", "Mathematics")
    
    # List first 4 students
    print("\n--- Listing First 4 Students ---")
    system.list_students(limit=4)
    
    # Update a student's information
    print("--- Updating Student Information ---\n")
    system.update_student(2, email="maria.garcia.new@edu.com", phone="555-0199")
    
    # Delete a student
    print("--- Deleting a Student ---\n")
    system.delete_student(3)
    
    # List all remaining students
    print("--- Listing All Remaining Students ---")
    system.list_all_students()