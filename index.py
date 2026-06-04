class Student:
    all_students = []  
    def __init__(self, name, roll_number, marks, is_pass, grade):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks
        self.is_pass = is_pass
        self.grade = grade

    def update_results(self, new_marks, new_is_pass, new_grade):
        self.marks = new_marks
        self.is_pass = new_is_pass
        self.grade = new_grade

    def show_details(self):
        print(f"\n-----Student Roll No.{self.roll_number} Details-----")
        print(f"Name: {self.name}")
        print(f"Roll Number: {self.roll_number}")
        print(f"Marks: {self.marks}")  
        print(f"Result: {self.is_pass}")  
        print(f"Grade: {self.grade}")   


    @staticmethod
    def student_grade(marks):
        if marks > 90:
            grade = "A+"
        elif 80 < marks <= 90:
            grade = "A"
        elif 70 < marks <= 80:
            grade = "B+"   
        elif 60 < marks <= 70:    
            grade = "B" 
        elif 50 < marks <= 60:
            grade = "C+"
        elif 40 < marks <= 50:
            grade = "C"
        else:
            grade = "D" 

        return grade



    @classmethod
    def student_roll_exists(cls, roll):
        for student in cls.all_students:
            if student.roll_number == roll:
                return True
        return False    

    @classmethod
    def add_students(cls):
        name = input("Enter student name: ") 
        roll_number = input("Enter student roll number: ")
        roll_no_exists = cls.student_roll_exists(roll_number)
        #print(roll_no_exists)
        if roll_no_exists:
            print("Roll Number already taken")
        else:
            try:
                marks = int(input("Enter student marks (0-100): "))
                if 0 <= marks <= 100:
                    is_pass = "Fail"
                    grade = "F"
                    if marks >= 30:
                        is_pass = "Pass"
                        grade = cls.student_grade(marks)

                    student = cls(name, roll_number, marks, is_pass, grade)
                    cls.all_students.append(student)
                    print(f"Student {name} added successfully!")
                else:
                    print("Please Provide Marks 0 to 100")   
            except ValueError:
                print("Invalid input! Please enter numbers only for marks.")         




    @classmethod
    def find_student_by_roll(cls, roll):
        for student in cls.all_students:
            if student.roll_number == roll:
                return student   
        return None

    @classmethod
    def update_student_marks(cls):
        roll = input("Enter student roll number to update marks: ")
        student = cls.find_student_by_roll(roll)  
        #print(student)
        if student is None:
            print("Student not found.")
        else:
            try:
                new_marks = int(input("Enter new marks (0-100): "))
                if 0 <= new_marks <= 100:
                    new_is_pass = "Fail"
                    new_grade = "F"
                    if new_marks >= 30:
                        new_is_pass = "Pass"
                        new_grade = cls.student_grade(new_marks)

                    student.update_results(new_marks, new_is_pass, new_grade)
                    print(f"Marks for {student.name} updated successfully!")
                else:
                    print("Please Provide Marks 0 to 100")
            except ValueError:
                print("Invalid input! Please enter numbers only for marks.")     

           
               

    @classmethod
    def show_all_students(cls):
        if (len(cls.all_students) == 0):
            print("No students found. ")
            return
        for student in cls.all_students:
            student.show_details()      

def menu():
    while True:
        print("\n ================ Student Management System ================")  
        print("1. Add Student")
        print("2. Update Marks")
        print("3. Show All Students")
        print("4. Exit")    

        choice = input("Enter your option(1-4): ")
        if choice == "1":
            Student.add_students()
        elif choice == "2":
            Student.update_student_marks()
        elif choice == "3":
            Student.show_all_students()
        elif choice == "4":
            print("Exiting Student Management System. Goodbye!")
            break
        else:
            print("Invalid choice. Please try again.")
menu()                             