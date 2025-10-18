import pyodbc 
conn = pyodbc.connect('Driver={SQL Server};'
                      'Server=DESKTOP-D7G8TJI;'
                      'Database=sql_test;'
                      'Trusted_connection=yes')
cursor = conn.cursor()
# cursor.execute('''INSERT INTO [TestTable] (First Name, Last Name) VALUES('Ali', 'Raza');''')
cursor.execute('''INSERT INTO [TestTable] ([First Name], [Last Name]) VALUES ('Ali', 'Raza');''')
cursor.commit()
print("Data Sent To Database Successfully!")

# Now lets read the table
cursor.execute('SELECT * FROM [TestTable]')
for i in cursor:
    print(i)