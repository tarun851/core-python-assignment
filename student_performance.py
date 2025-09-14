class Student:
    def __init__(self, name, marks):
        self.name = name
        self.marks = marks

    def average(self):
        return sum(self.marks) / len(self.marks)

print("Enter student data as a dictionary :",end="")
data = input()

student_dict = eval(data)  

average_dict = {}
top_student = ""
highest_avg = 0

for name, marks in student_dict.items():
    student = Student(name, marks)
    avg = student.average()
    average_dict[name] = round(avg, 2)
    if avg > highest_avg:
        highest_avg = avg
        top_student = name

print("\nAverage Marks:",end="")
print(average_dict)
print(f"\nTop Performer: {top_student}")
