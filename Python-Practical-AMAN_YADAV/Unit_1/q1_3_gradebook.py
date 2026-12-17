# Unit: 1
# Question: 1.3 - Immutable Student Gradebook Analytics

# Assumptions: marks are out of 100 and the pass mark is 40.
PASS_MARK = 40
SUBJECTS = ("Sub1", "Sub2", "Sub3", "Sub4")


def read_mark(subject):
    while True:
        try:
            mark = float(input(f"  Marks in {subject} (0-100): "))
            if 0 <= mark <= 100:
                return mark
        except ValueError:
            pass
        print("  Enter a number from 0 to 100.")


def grade(percentage):
    if percentage >= 80:
        return "A"
    elif percentage >= 65:
        return "B"
    elif percentage >= 50:
        return "C"
    elif percentage >= PASS_MARK:
        return "D"
    return "F"


while True:
    try:
        n = int(input("Number of students: "))
        if n > 0:
            break
    except ValueError:
        pass
    print("Enter a positive whole number.")

students = ()
for i in range(n):
    print(f"\nStudent {i + 1}")
    roll_no = input("  Roll number: ").strip()
    name = input("  Name: ").strip()
    marks = tuple(read_mark(s) for s in SUBJECTS)
    students += ((roll_no, name, marks),)  # tuple packing

results = ()
all_pass = 0
print(f"\n{'Roll':<10}{'Name':<15}{'Total':>7}{'%':>8}{'Grade':>7}")
for roll_no, name, marks in students:  # tuple unpacking
    total = sum(marks)
    percentage = total / len(marks)
    print(f"{roll_no:<10}{name:<15}{total:>7.1f}{percentage:>8.2f}{grade(percentage):>7}")
    results += ((name, percentage),)
    passed = True
    for mark in marks:
        if mark < PASS_MARK:
            passed = False
    if passed:
        all_pass += 1

ranked = tuple(sorted(results, key=lambda item: item[1], reverse=True))
top_name, top_score = ranked[0]
low_name, low_score = ranked[-1]
print(f"\nTopper: {top_name} ({top_score:.2f}%)")
print(f"Lowest scorer: {low_name} ({low_score:.2f}%)")

print("\nSubject-wise averages:")
for index, subject in enumerate(SUBJECTS):
    total = 0
    for _, _, marks in students:
        total += marks[index]
    print(f"  {subject}: {total / len(students):.2f}")

print(f"\nStudents passing all subjects: {all_pass} of {len(students)}")
print("Ranking:", tuple(name for name, _ in ranked))
