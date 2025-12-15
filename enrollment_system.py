# Feature update: improved enrollment system
print("enrollment system")

name = input("Full name:")
address = input("Address:")
age = input("Age:")

courses = ["BSIT","BSCS","BSCpe"]
print("\nAvailable Courses:")
for i, c in enumerate(courses, 1):
	print(f"{i}. {c}")

course_choice = int(input("Select course (1-3):"))
selected_course = courses[course_choice -1]

subjects = int(input("number of subjects:"))
rate = 1500
total = subjects * rate

print("\nEnrollment Summary")
print("Name:", name)
print("Address:", address)
print("Age:", age)
print("Course:", selected_course)
print("Subjects:", subjects)
print("total payment: PHP", total)
