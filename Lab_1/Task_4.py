while True:
    gpa = float(input ("Введіть середній бал студента?"))
    is_active_in_student_council = input ("Чи активний студент у студентській раді?").lower() == "так"
    has_volunteer_experience = input ("Чи займаэться студент волонтерством?").lower() == "так"

    if gpa >= 4.5 and is_active_in_student_council == True:
        scholarship_type = "full"
    elif gpa >= 4 or has_volunteer_experience == True:
        scholarship_type = "partial"
    elif not (gpa >= 4 or has_volunteer_experience == True):
        scholarship_type = "no"
    print (f"Наявність стипендії:{scholarship_type}")
    break