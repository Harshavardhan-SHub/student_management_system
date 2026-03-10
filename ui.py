import tkinter as tk
from tkinter import ttk, messagebox
import student_manager

class StudentApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Student Management System")
        self.root.geometry("700x500")
        
        # --- Variables ---
        self.name_var = tk.StringVar()
        self.roll_var = tk.StringVar()
        self.marks_var = tk.StringVar()
        self.selected_roll = None
        
        self.create_widgets()
        self.display_students()

    def create_widgets(self):
        # --- Top Section: Entry Fields ---
        top_frame = tk.Frame(self.root, pady=10)
        top_frame.pack(side=tk.TOP, fill=tk.X)
        
        # Name
        tk.Label(top_frame, text="Name:", font=("Arial", 12)).grid(row=0, column=0, padx=10, pady=5, sticky=tk.E)
        tk.Entry(top_frame, textvariable=self.name_var, font=("Arial", 12), width=20).grid(row=0, column=1, padx=10, pady=5)
        
        # Roll Number
        tk.Label(top_frame, text="Roll Number:", font=("Arial", 12)).grid(row=0, column=2, padx=10, pady=5, sticky=tk.E)
        tk.Entry(top_frame, textvariable=self.roll_var, font=("Arial", 12), width=15).grid(row=0, column=3, padx=10, pady=5)
        
        # Marks
        tk.Label(top_frame, text="Marks:", font=("Arial", 12)).grid(row=1, column=0, padx=10, pady=5, sticky=tk.E)
        tk.Entry(top_frame, textvariable=self.marks_var, font=("Arial", 12), width=20).grid(row=1, column=1, padx=10, pady=5)
        
        # --- Middle Section: Buttons ---
        mid_frame = tk.Frame(self.root, pady=10)
        mid_frame.pack(side=tk.TOP, fill=tk.X)
        
        btn_font = ("Arial", 10, "bold")
        
        tk.Button(mid_frame, text="Add", font=btn_font, width=10, bg="#4CAF50", fg="white", command=self.add_student).pack(side=tk.LEFT, padx=10)
        tk.Button(mid_frame, text="Update", font=btn_font, width=10, bg="#2196F3", fg="white", command=self.update_student).pack(side=tk.LEFT, padx=10)
        tk.Button(mid_frame, text="Delete", font=btn_font, width=10, bg="#f44336", fg="white", command=self.delete_student).pack(side=tk.LEFT, padx=10)
        tk.Button(mid_frame, text="Search", font=btn_font, width=10, bg="#FF9800", fg="white", command=self.search_student).pack(side=tk.LEFT, padx=10)
        tk.Button(mid_frame, text="Clear", font=btn_font, width=10, bg="#9E9E9E", fg="white", command=self.clear_fields).pack(side=tk.LEFT, padx=10)
        
        # --- Bottom Section: Table ---
        bottom_frame = tk.Frame(self.root, pady=10)
        bottom_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True)
        
        # Treeview setup
        columns = ("roll", "name", "marks")
        self.tree = ttk.Treeview(bottom_frame, columns=columns, show="headings")
        
        # Define headings
        self.tree.heading("roll", text="Roll Number")
        self.tree.heading("name", text="Name")
        self.tree.heading("marks", text="Marks")
        
        # Define columns
        self.tree.column("roll", width=150, anchor=tk.CENTER)
        self.tree.column("name", width=350, anchor=tk.W)
        self.tree.column("marks", width=150, anchor=tk.CENTER)
        
        # Add scrollbar
        scrollbar = ttk.Scrollbar(bottom_frame, orient=tk.VERTICAL, command=self.tree.yview)
        self.tree.configure(yscroll=scrollbar.set)
        
        self.tree.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=(10, 0))
        scrollbar.pack(side=tk.RIGHT, fill=tk.Y, padx=(0, 10))
        
        # Bind select event
        self.tree.bind("<ButtonRelease-1>", self.on_tree_select)

    def get_inputs(self):
        """Helper function to get current input values."""
        name = self.name_var.get().strip()
        roll = self.roll_var.get().strip()
        marks = self.marks_var.get().strip()
        return name, roll, marks

    def validate_inputs(self, name, roll, marks, check_all=True):
        """Validate that fields are not empty."""
        if check_all:
            if not name or not roll or not marks:
                messagebox.showerror("Validation Error", "All fields are required.")
                return False
        else:
            if not roll:
                messagebox.showerror("Validation Error", "Roll Number is required for this action.")
                return False
        return True

    def add_student(self):
        name, roll, marks = self.get_inputs()
        if not self.validate_inputs(name, roll, marks):
            return
            
        success, message = student_manager.add_student(name, roll, marks)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_fields()
            self.display_students()
        else:
            messagebox.showerror("Error", message)

    def update_student(self):
        name, roll, marks = self.get_inputs()
        if not self.validate_inputs(name, roll, marks):
            return
            
        if getattr(self, "selected_roll", None) is None:
            messagebox.showerror("Error", "Please select a student from the table first or use Search to select one.")
            return
            
        success, message = student_manager.update_student(self.selected_roll, name, roll, marks)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_fields()
            self.display_students()
        else:
            messagebox.showerror("Error", message)

    def delete_student(self):
        _, roll, _ = self.get_inputs()
        if not self.validate_inputs("", roll, "", check_all=False):
            return
            
        confirm = messagebox.askyesno("Confirm Delete", f"Are you sure you want to delete student with roll number {roll}?")
        if not confirm:
            return
            
        success, message = student_manager.delete_student(roll)
        if success:
            messagebox.showinfo("Success", message)
            self.clear_fields()
            self.display_students()
        else:
            messagebox.showerror("Error", message)

    def search_student(self):
        _, roll, _ = self.get_inputs()
        if not self.validate_inputs("", roll, "", check_all=False):
            return
            
        student = student_manager.search_student(roll)
        if student:
            self.clear_fields()
            self.name_var.set(student["name"])
            self.roll_var.set(student["roll"])
            self.marks_var.set(student["marks"])
            self.selected_roll = student["roll"]
            messagebox.showinfo("Found", "Student found. Details loaded into entry fields.")
        else:
            messagebox.showerror("Error", "Student not found.")

    def clear_fields(self):
        """Clear all input fields and deselect Treeview."""
        self.name_var.set("")
        self.roll_var.set("")
        self.marks_var.set("")
        self.selected_roll = None
        for item in self.tree.selection():
            self.tree.selection_remove(item)

    def display_students(self):
        """Update the Treeview to show the current list of students."""
        for item in self.tree.get_children():
            self.tree.delete(item)
            
        students = student_manager.get_all_students()
        for student in students:
            self.tree.insert("", tk.END, values=(student["roll"], student["name"], student["marks"]))

    def on_tree_select(self, event):
        """Load selected row data into entries when a user clicks the table."""
        selected_items = self.tree.selection()
        if selected_items:
            item = selected_items[0]
            values = self.tree.item(item, "values")
            if values:
                self.roll_var.set(values[0])
                self.name_var.set(values[1])
                self.marks_var.set(values[2])
                self.selected_roll = str(values[0])
