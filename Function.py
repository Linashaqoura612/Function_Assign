# STEP 1 — VALIDATION FUNCTIONS
# 1. Number of students (must be > 0)
def get_valid_students_number():
    while True:
        num = int(input("How many students do you want to evaluate? "))
        if num > 0:
            return num
        else:
            print("Invalid number. Please enter a number greater than 0.")

# 2. Score validation (0 to 100)
def get_valid_score(message):
    while True:
        score = float(input(message))
        if 0 <= score <= 100:
            return score
        else:
            print("Invalid score. Please enter a number between 0 and 100.")

# STEP 2 — FINAL GRADE FUNCTION
def calculate_final_grade(attendance, homework, quiz, participation):
    return (
        attendance * 0.20 +
        homework * 0.35 +
        quiz * 0.35 +
        participation * 0.10
    )

# STEP 3 — STUDENT STATUS
def get_student_status(final_grade, attendance):
    if attendance < 50:
        return "Failed because of low attendance"
    elif final_grade >= 85:
        return "Excellent"
    elif final_grade >= 70:
        return "Good"
    elif final_grade >= 50:
        return "Needs Improvement"
    else:
        return "Failed"
# STEP 4 — ADVICE SYSTEM

def get_student_advice(attendance, homework, quiz, participation):
    if attendance < 50:
        return "You need to attend more sessions."
    elif homework < 50:
        return "You need to focus more on homework."
    elif quiz < 50:
        return "You need to study more for quizzes."
    elif participation < 50:
        return "Try to participate more during sessions."
    else:
        return "Keep up the good work."
    
# STEP 5 — PRINT REPORT FUNCTION
def print_student_report(name, final_grade, status, advice):
    print("------------------------------")
    print("Student Report")
    print("Name:", name)
    print("Final Grade:", final_grade)
    print("Status:", status)
    print("Advice:", advice)
    print("------------------------------")

# STEP 6 — MAIN PROGRAM (CORE LOOP)
num_students = get_valid_students_number()

# summary counters
total_students = num_students
excellent = 0
good = 0
needs_improvement = 0
failed = 0

total_sum = 0
highest = None
lowest = None

for i in range(num_students):
    print("Student", i + 1)

    name = input("Enter student name: ")

    attendance = get_valid_score("Enter attendance score: ")
    homework = get_valid_score("Enter homework score: ")
    quiz = get_valid_score("Enter quiz score: ")
    participation = get_valid_score("Enter participation score: ")

    final_grade = calculate_final_grade(attendance, homework, quiz, participation)
    status = get_student_status(final_grade, attendance)
    advice = get_student_advice(attendance, homework, quiz, participation)

    print_student_report(name, final_grade, status, advice)

    # update summary
    total_sum += final_grade

    if highest is None or final_grade > highest:
        highest = final_grade

    if lowest is None or final_grade < lowest:
        lowest = final_grade

    # count categories
    if status == "Excellent":
        excellent += 1
    elif status == "Good":
        good += 1
    elif status == "Needs Improvement":
        needs_improvement += 1
    else:
        failed += 1
        
# STEP 7 — FINAL GROUP SUMMARY
average = total_sum / num_students

print("================================")
print("Final Group Summary")
print("Total students:", num_students)
print("Excellent students:", excellent)
print("Good students:", good)
print("Needs improvement:", needs_improvement)
print("Failed students:", failed)
print("Class average:", average)
print("Highest grade:", highest)
print("Lowest grade:", lowest)
print("================================")