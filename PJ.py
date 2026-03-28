import mysql.connector

# Connect to MySQL
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="tiger",
    database="dummy_python"
)

cursor = conn.cursor()

# Take user input
name = input("Enter your name: ")
age = int(input("Enter your age: "))

# Insert data safely
query = "INSERT INTO users (name, age) VALUES (%s, %s)"
values = (name, age)

cursor.execute(query, values)

# Save changes
conn.commit()

print("Data inserted successfully!")

# Close connection
cursor.close()
conn.close()