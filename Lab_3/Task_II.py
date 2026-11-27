#Task 1
grades = [92, 78, 85, 92, 63, 100, 88, 78, 95, 81, 78]
grades.append(75)
grades.insert(1, 100)
print(grades)

#Task 2
grades_count = grades.count(78)
grades.remove(92)

print(f"Оцінка 78 зустрічається: {grades_count} рази")
print(grades)

#Task3
high_grades = []
for grade in grades:
    if grade >= 90:
        high_grades.append(grade)

print(f"Оцінки >=90: {high_grades}")
print(f"Видалена найнижча оцінка: {grades.pop(11)}. Поточний список: {grades}")

#Task4
top_three = []
top_three = sorted(grades, reverse=True)
top_three = top_three[0:3]
print(f"Три найвищі оцінки: {top_three}")