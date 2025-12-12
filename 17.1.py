# Exercise 17.1 - Books Database
# Mohammed Musaib Bukhari

import sqlite3

def main():
    conn = sqlite3.connect("books.db")
    cur = conn.cursor()

    # IMPORTANT: Replace table/column names if your database uses different names.
    query = """
    SELECT title, author, price
    FROM books
    ORDER BY title;
    """

    try:
        cur.execute(query)
        rows = cur.fetchall()

        print("Books ordered by title:\n")
        for title, author, price in rows:
            print(f"Title: {title} | Author: {author} | Price: {price}")

    except sqlite3.Error as e:
        print("ERROR:", e)
        print("\nIf the error says no such table/column, your DB uses different names.")
        print("Tell me what tables/columns you have, and I’ll fix the query exactly.")

    conn.close()

if __name__ == "__main__":
    main()
