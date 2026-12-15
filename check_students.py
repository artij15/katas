def check_students(student_list,cohort):
    for coh in student_list :
        if coh['name'] == cohort:
            return True
        return False

students=[
    {"name": "Ben", "cohort": "October"},
    {"name": "Amanda", "cohort": "April"},
    {"name": "Matt", "cohort": "April"}]
print(check_students(students,"Ben"))
