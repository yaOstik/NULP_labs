employees = {
    "E101": {"name": "Alice Johnson", "department": "Marketing", "salary": 65000, "skills": ["SEO", "Content_Creation"]},
    "E102": {"name": "Bob Smith", "department": "IT", "salary": 85000, "skills": ["Python", "Databases", "Networking"]},
    "E103": {"name": "Charlie Brown", "department": "Marketing", "salary": 70000, "skills": ["Social_Media", "Analytics"]},
    "E104": {"name": "Diana Prince", "department": "IT", "salary": 92000, "skills": ["Cloud", "Python", "Security"]}
}

#Task_1

employees["E105"] = {
    "name": "Eve Adams",
    "department": "Finance",
    "salary": 75000,
    "skills": ["Budgeting", "Reporting"]
}

employees["E102"]["department"] = "Development"

employees["E104"]["salary"] += 5000

print("Після Task_1:", employees)

#Task_2
all_departments = set()
core_skills = set()


for emp in employees.values():
    all_departments.add(emp["department"])


    core_skills.update(emp["skills"])

print("Унікальні відділи:", all_departments)
print("Унікальні навички:", core_skills)

#Task_3
removed_emp = employees.pop("E103")
print(f"Видалено співробітника E103: {removed_emp['name']}")

high_earners = []
for emp in employees.values():
    if emp["salary"] > 80000:
        high_earners.append((emp["name"], emp["salary"]))

print("Високооплачувані співробітники (> 80000):", high_earners)

 #Task_4
sorted_by_name = sorted(employees.keys(), key=lambda emp_id: employees[emp_id]["name"])
print("ID відсортовані за ім'ям:", sorted_by_name)


dept_counts = {}
for emp in employees.values():
    dept = emp["department"]
    dept_counts[dept] = dept_counts.get(dept, 0) + 1

print("Кількість співробітників по відділах:")
for dept, count in dept_counts.items():
    print(f"{dept}: {count}")