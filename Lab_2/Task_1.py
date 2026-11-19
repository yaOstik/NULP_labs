def analyze_email(email_address):
    at_index = email_address.find('@')
    login = email_address[0:at_index]
    domain = email_address[at_index+1:]
    print(f'Login: {login}, Domain: {domain}')
    print(email_address, login, domain, sep="|")
analyze_email("student.ri21@lpnu.com")