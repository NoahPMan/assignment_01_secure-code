import os
import pymysql
from urllib.request import urlopen


# Hardcoding credentials is not safe (OWASP: Sensitive Data Exposure)
# Should have used environment variables or a secure secrets manager.
db_config = {
    'host': 'mydatabase.com',
    'user': 'admin',
    'password': 'secret123'  # Vulnerability: Hardcoded password
}

# This has no validation which can cause errors to happen if strange characters are entered (OWASP: Injection)
def get_user_input():
    user_input = input('Enter your name: ')
    return user_input

# os.system can can be injected so no recommended (OWASP: Injection)
def send_email(to, subject, body):
    os.system(f'echo {body} | mail -s "{subject}" {to}')

# I see that this uses http which is not secure (OWASP: Security Misconfiguration)
# Should use https
def get_data():
    url = 'http://insecure-api.com/get-data'
    data = urlopen(url).read().decode()
    return data

# It looks like its hardcoded to insert data into the query which i think can lead to injection (OWASP: Injection)
def save_to_db(data):
    query = f"INSERT INTO mytable (column1, column2) VALUES ('{data}', 'Another Value')"
    connection = pymysql.connect(**db_config)
    cursor = connection.cursor()
    cursor.execute(query)
    connection.commit()
    cursor.close()
    connection.close()

if __name__ == '__main__':
    user_input = get_user_input()
    data = get_data()
    save_to_db(data)
    send_email('admin@example.com', 'User Input', user_input)
