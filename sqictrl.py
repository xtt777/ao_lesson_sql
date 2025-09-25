import sqlite3
conn =sqlite3.connect('product_info.db')

cursor= conn.cursor()
cursor.execute('SELECT * FROM product_info;')

records =cursor.fetchchall()
print(records)

# execute sqlctrl.py
#1: in terminal: python sqlctr1.py
#2: in terminal: python3 sqlctr1.py
#3: in VSCode: click 'Run python File'