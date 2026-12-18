def analyze_email(email_address):
    your_login = None
    your_domain = None
    email_address.find('@')
    at_index = email_address.find('@')

    your_login = email_address[0:at_index]
    your_domain = email_address[at_index+1:-1]
    print(f"Your email: {email_address}")
    print(f"Your login: {your_login}")
    print(f"Your domain: {your_domain}")

analyze_email("student.RI21@lpnu.com")