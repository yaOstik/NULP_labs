def format_name(first_name, last_name, upper=False):
    full_name = f"{first_name} {last_name}"
    if upper==True:
        full_name = full_name.upper()
    else:
        full_name = full_name.title()
    return full_name
format_name("ostap", "malskyi")
print(f"Full name: {format_name('ostap', 'malskyi')}")
print(f"Full name: {format_name('ostap', 'malskyi', upper=True)}")