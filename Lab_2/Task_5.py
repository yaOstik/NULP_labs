def create_profile(login, password, separator = "|", **user_data):
    lines = []
    lines.append(f"login{separator}{login}")
    lines.append(f"password{separator}{password}")
    for key, value in user_data.items():
        lines.append(f"{key}{separator}{value}")
    result = "\n".join(lines)
    return result


my_profile = create_profile("Student", "PI-21", separator = ": ", name='Ostap',
age=18, occupation='Developer', city='Lviv')
print(my_profile)




