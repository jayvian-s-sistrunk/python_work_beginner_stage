student_list = []
grade_list = []
grade_letter_list = []
total_students = int(input("How many students are in the class: "))
# need these to make our objects

class Student:
  def __init__(self, student_score, student_name):
    self.student_score = student_score
    self.student_name = student_name
    self.grade_letter = ""

  def assign_grade_letter(self):
    match self.student_score:
      case self.student_score if 0 <= self.student_score < 70:
        self.grade_letter = "F"
      case self.student_score if 70 <= self.student_score <= 73:
        self.grade_letter = "D"
      case self.student_score if 74 <= self.student_score <= 79:
        self.grade_letter = "C"
      case self.student_score if 80 <= self.student_score <= 89:
        self.grade_letter = "B"
      case self.student_score if 90 <= self.student_score:
        self.grade_letter = "A"
      case _:
        return "Error with grade calculation, make sure the student's grade is 0 or higher."
    return self.grade_letter

  def grade_remarks(self):
    match self.grade_letter:
      case "A":
        return "Well done!"
      case "B":
        return "Nice work!"
      case "C":
        return "Keep doing your best!"
      case "D":
        return "You're doing well!"
      case "F":
        return "Don't worry, you can do this!"

def add_students():
  for i in range (1, total_students + 1):
      name = (input(f"Enter the name of student {i}: "))
      score = (int(input(f"Enter the grade of student {i}: ")))
      new_student = Student(score, name)
      student_list.append(new_student)

add_students()

def list_grades():
  for i in range (1, total_students + 1):
    grade_list.append(student_list[i-1].student_score)
    print(f"{student_list[i-1].student_name} has a {student_list[i-1].student_score}")
  print(f"The highest score is {max(grade_list)} held by {student_list[grade_list.index(max(grade_list))].student_name} and the lowest score is {min(grade_list)} held by {student_list[grade_list.index(min(grade_list))].student_name}")

list_grades()

def num_of_grades():
  for i in range (1, total_students + 1):
    grade_letter_list.append(student_list[i-1].assign_grade_letter())
  print(f"There are {grade_letter_list.count('F')} student(s) with an F")
  print(f"There are {grade_letter_list.count('D')} student(s) with a D")
  print(f"There are {grade_letter_list.count('C')} student(s) with a C")
  print(f"There are {grade_letter_list.count('B')} student(s) with a B")
  print(f"There are {grade_letter_list.count('A')} student(s) with an A")

num_of_grades()

def motivational_words():
  for i in range (1, total_students + 1):
    print(student_list[i-1].student_name)
    print(f"Letter grade: {student_list[i-1].assign_grade_letter()}")
    print(student_list[i-1].grade_remarks())

motivational_words()

def get_avg_grade():
  sum_of_grades = 0
  for i in range (1, total_students + 1):
    sum_of_grades += student_list[i-1].student_score
  return sum_of_grades/total_students

print(f"The average grade is {get_avg_grade()}")
  

    

    
