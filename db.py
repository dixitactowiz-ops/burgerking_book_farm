from lxml import html
import mysql.connector


connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="actowiz",
    database="farm"
)

cursor = connection.cursor()


create_table_query = """
CREATE TABLE IF NOT EXISTS category_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    category_name VARCHAR(255),
    category_link TEXT
)
"""

cursor.execute(create_table_query)
connection.commit()


def insert_data(data):

    insert_query = """
    INSERT INTO category_data (category_name, category_link)
    VALUES (%s, %s)
    """

    values = (
        data["category_name"],
        data["category_link"]
    )

    cursor.execute(insert_query, values)
    connection.commit()

    print("Inserted :", data["category_name"])

