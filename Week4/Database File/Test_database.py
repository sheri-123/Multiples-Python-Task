import pyodbc 
conn = pyodbc.connect('Driver={SQL Server};'
                      'Server=DESKTOP-D7G8TJI;'
                      'Database=sql_test;'
                      'Trusted_connection=yes')
cursor = conn.cursor()

#Now Lets Read the table
# cursor.execute('SELECT * FROM [TestTable]')
# for i in cursor:
#     print(i)

cursor.execute(''' INSERT INTO [TestTable] ([First Name], [Last Name]) VALUES('Raveel', 'Tariq') ''')
# cursor.execute(''' UPDATE [TestTable] SET [First Name] = 'Hussnain' WHERE [First Name] = 'Haider' ''')
# cursor.execute(''' DELETE FROM [TestTable] WHERE [First Name] = 'Hussnain' AND [Last Name] = 'Ali' ''')
cursor.commit()
print("Data Sent to Database Successfully!")