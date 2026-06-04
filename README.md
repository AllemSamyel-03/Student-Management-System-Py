# Student Management System

## 📌 Project Overview

The **Student Management System** is a Python-based console application designed to manage student records efficiently. The system allows users to add students, update marks, calculate grades automatically, and display student information through a menu-driven interface.

This project demonstrates core Python concepts such as:

- Object-Oriented Programming (OOP)
- Classes and Objects
- Class Methods and Static Methods
- Input Validation
- Conditional Statements
- Lists and Data Management
- Menu-Driven Applications

---

## 🚀 Features

### ✅ Add Student

- Add a new student with:
  - Name
  - Roll Number
  - Marks
- Prevents duplicate roll numbers.
- Validates marks between 0 and 100.

### ✅ Automatic Grade Calculation

Grades are assigned automatically based on marks:

| Marks Range | Grade |
| ----------- | ----- |
| Above 90    | A+    |
| 81 - 90     | A     |
| 71 - 80     | B+    |
| 61 - 70     | B     |
| 51 - 60     | C+    |
| 41 - 50     | C     |
| 0 - 40      | D     |

### ✅ Pass/Fail Status

- Marks ≥ 30 → Pass
- Marks < 30 → Fail

### ✅ Update Student Marks

- Search student by roll number.
- Update marks and automatically recalculate:
  - Result
  - Grade

### ✅ View All Students

Displays complete information for all stored students.

---

## 🛠️ Technologies Used

- Python 3.x
- Object-Oriented Programming (OOP)
- Command Line Interface (CLI)

---

## 📂 Project Structure

```text
Student-Management-System/
│
├── index.py
├── README.md
```

---

## ▶️ How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/AllemSamyel-03/Student-Management-System-Py.git
```

### 2. Navigate to Project Folder

```bash
cd StudentManagementSystem
```

### 3. Run the Application

```bash
python index.py
```

---

## 📋 Menu Options

```text
================ Student Management System ================

1. Add Student
2. Update Marks
3. Show All Students
4. Exit
```

---

## 💡 Sample Workflow

### Add Student

```text
Enter student name: John
Enter student roll number: 101
Enter student marks (0-100): 92

Student John added successfully!
```

### Update Marks

```text
Enter student roll number to update marks: 101
Enter new marks (0-100): 95

Marks for John updated successfully!
```

### Show All Students

```text
-----Student Roll No.101 Details-----
Name: John
Roll Number: 101
Marks: 95
Result: Pass
Grade: A+
```

---

## 🔒 Validation Implemented

- Duplicate roll number prevention
- Marks range validation (0–100)
- Numeric input validation for marks
- Student existence verification before updating

---

## 🎯 Learning Outcomes

This project helps in understanding:

- Python Classes and Objects
- Constructors (`__init__`)
- Class Variables
- Class Methods
- Static Methods
- Data Validation
- CRUD-like Operations
- Menu-Driven Program Design

---

## 🔮 Future Enhancements

- File Storage (CSV/JSON)
- Database Integration (MySQL/PostgreSQL)
- Search Student Feature
- Delete Student Feature
- GUI using Tkinter
- Web Version using Flask/Django

---

## 👨‍💻 Author

**ALLEM SAMYEL**

Python Developer | Computer Science Student

---

## 📜 License

This project is open-source and available for educational and learning purposes.
