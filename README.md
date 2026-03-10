# Student Management System

A beginner-friendly desktop application built with Python and Tkinter for managing student records.

## Features
- **Add Student:** Add new students with their Name, Roll Number, and Marks.
- **View Students:** View all added students in a tabular format.
- **Update Student:** Update details (Name and Marks) of existing students using their Roll Number.
- **Delete Student:** Remove a student record.
- **Search Student:** Find a student by their Roll Number.
- **Clear Fields:** Quickly clear the entry fields.

## Tech Stack
- **Language:** Python 3
- **GUI Framework:** Tkinter
- **Storage:** In-memory List of Dictionaries

## Project Structure
- `main.py`: The entry point for the application.
- `ui.py`: Contains the `StudentApp` class handling the Tkinter graphical user interface.
- `student_manager.py`: Contains functions for managing the underlying list of student dictionaries.

## How to Run
1. Ensure you have Python 3 installed.
2. Open a terminal or command prompt in the project directory.
3. Run the following command:
   ```bash
   python main.py
   ```
