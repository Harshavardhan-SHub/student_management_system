# student_manager.py

# In-memory storage for students
students = []

def student_exists(roll):
    """Check if a student with the given roll number already exists."""
    for student in students:
        if student["roll"] == roll:
            return True
    return False

def add_student(name, roll, marks):
    """Add a new student to the list."""
    if student_exists(roll):
        return False, "Student with this Roll Number already exists."
    
    student = {
        "name": name,
        "roll": roll,
        "marks": marks
    }
    students.append(student)
    return True, "Student added successfully."

def get_all_students():
    """Return the list of all students."""
    return students

def update_student(old_roll, new_name, new_roll, new_marks):
    """Update an existing student's details."""
    if old_roll != new_roll and student_exists(new_roll):
        return False, "Another student with the new Roll Number already exists."

    for student in students:
        if student["roll"] == old_roll:
            student["name"] = new_name
            student["roll"] = new_roll
            student["marks"] = new_marks
            return True, "Student updated successfully."
    return False, "Student not found."

def delete_student(roll):
    """Delete a student by roll number."""
    global students
    for i, student in enumerate(students):
        if student["roll"] == roll:
            del students[i]
            return True, "Student deleted successfully."
    return False, "Student not found."

def search_student(roll):
    """Search for a student by roll number."""
    for student in students:
        if student["roll"] == roll:
            return student
    return None
