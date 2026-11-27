projects = {
    "Web_Redesign": ["Develop_Wireframes", "Design_Mockups", "Implement_Frontend", "Test_UX"],
    "Data_Migration": ["Extract_Legacy_Data", "Clean_Data", "Transform_Data", "Load_New_DB"],
    "Marketing_Campaign": ["Define_Audience", "Create_Content", "Schedule_Posts", "Analyze_Metrics"]
}

#Task_1
# Додаємо новий ключ-значення в словник напряму через квадратні дужки
projects["Mobile_App"] = ["Setup_Environment", "Develop_Backend"]

# Додаємо одне завдання в кінець списку конкретного проєкту через .append()
projects["Web_Redesign"].append("Deploy_Server")

# Вставляємо на початок (індекс 0) — не перезаписуємо список, а зсуваємо наявні елементи вправо через .insert()
projects["Data_Migration"].insert(0, "Backup_Original_Data")

print("Після Task_1:", projects)

#Task_2
all_tasks_flat = []

# projects.values() повертає списки завдань кожного проєкту; через .extend() зливаємо їх в один плоский список
for task_list in projects.values():
    all_tasks_flat.extend(task_list)

print("Усі завдання разом:", all_tasks_flat)

# Множина залишає лише унікальні елементи: якщо довжини різні — дублікати точно є
has_duplicates = len(all_tasks_flat) != len(set(all_tasks_flat))
print(f"Чи є дублікати завдань між проєктами: {has_duplicates}")

#Task_3
# .pop() без аргументу зносить останній елемент зі списку і одразу повертає його
removed_task = projects["Marketing_Campaign"].pop()
print(f"Видалене завдання з Marketing_Campaign: {removed_task}")

# Видаляємо конкретну назву завдання зі списку за значенням через .remove()
projects["Data_Migration"].remove("Clean_Data")

# У словників є метод .pop(ключ), який видаляє пару ключ-значення і повертає значення (можна також del projects["Mobile_App"])
removed_project = projects.pop("Mobile_App")
print(f"Видалений проєкт Mobile_App: {removed_project}")

#Task_4
# Формуємо список кортежів (кількість завдань, назва проєкту) і сортуємо за першим елементом кортежу (x[0]) у спаданні
sorted_projects = sorted(
    [(len(tasks), name) for name, tasks in projects.items()],
    key=lambda x: x[0],
    reverse=True
)
print("Проєкти за кількістю завдань (спадання):", sorted_projects)

# Знаходимо індекс "Test_UX" у списку завдань "Web_Redesign" і перезаписуємо елемент за цим індексом
web_tasks = projects["Web_Redesign"]
idx_test_ux = web_tasks.index("Test_UX")
web_tasks[idx_test_ux] = "Final_UX_Review"

print("Web_Redesign після перейменування:", projects["Web_Redesign"])