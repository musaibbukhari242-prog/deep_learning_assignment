# Exercise 17.2 – Books Database
# Mohammed Musaib Bukhari

import sqlite3

def main():
    # Connect to the database
    connection = sqlite3.connect("books.db")
    cursor = connection.cursor()

    print("Books Database Contents:\n")

    # Query all books
    cursor.execute("SELECT * FROM books")

    results = cursor.fetchall()

    for row in results:
        print(row)

    connection.close()

if __name__ == "__main__":
    main()
