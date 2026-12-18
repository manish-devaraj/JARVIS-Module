import mysql.connector

mydb = mysql.connector.connect(
    host='localhost',
    user='root',
    password='blacky062005',
    auth_plugin='mysql_native_password'
)
print("suc 1")

mycur = mydb.cursor()

# Use the CREATE DATABASE statement as a single string
mycur.execute("USE AI_EXP")

# Create a table to store the file
mycur.execute('''
    CREATE TABLE IF NOT EXISTS files (
    id INT AUTO_INCREMENT PRIMARY KEY,
    file_name VARCHAR(255) NOT NULL,
    file_data LONGBLOB NOT NULL
);

''')

print("suc 2 ")

# Read the file as binary data
with open('./demofile1.html', 'rb') as file:
    file_data = file.read()
print("suc 3")

# Insert the file into the database
mycur.execute('INSERT INTO files (file_name, file_data) VALUES (%s, %s)', ('./demofile1.html', file_data))

print("suc 4 ")
print("completed.....")


mycur.execute("SELECT file_data FROM files ")
file_data = mycur.fetchone()[0]
print("suc 5 ")
# Save the file data to a local file
with open('downloaded_file.txt', 'wb') as file:
    file.write(file_data)
print("suc 6 ")




mydb.close()


