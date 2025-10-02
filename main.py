import psycopg2

conn = psycopg2.connect(database = "m_term_1_oid_lab_1", user = "postgres", password = "password", host = "127.0.0.1", port = "5432")
print("Connection successfully opened")
cursor = conn.cursor()
print("")

# Fetching Data From Table
def output_data():
    postgres_select_query = "SELECT * FROM some_table ORDER BY some_table_id"
    cursor.execute(postgres_select_query)
    print("Selecting rows from publisher table using cursor.fetchall")
    publisher_records = cursor.fetchall()
    for publisher_record in publisher_records:
        print(publisher_record)
    print("\n")
output_data()

# Inserting the data into table
postgres_insert_query = """
    INSERT INTO some_table (some_name, some_number)
    VALUES (%s,%s)
"""
record_to_insert = {
    ('Packt', 1950),
    ('Springer', 1950),
}
for i in record_to_insert:
    cursor.execute(postgres_insert_query, i)
    conn.commit()
    count = cursor.rowcount
print(count, "Record inserted successfully into table")
output_data()


# Updating Data From Table
postgres_update_query = """
    UPDATE some_table
    SET some_name = 'Updated',
        some_number = 777
    WHERE some_table_id=1;
"""
cursor.execute(postgres_update_query)
conn.commit()
print("Table updated")
output_data()



# Deleting Data From Table
postgres_update_query = """
    DELETE FROM some_table
    WHERE some_table_id=2;
"""
cursor.execute(postgres_update_query)
conn.commit()
print("Delete successful")
output_data()

# Closing
cursor.close()
conn.close()
print("Connection successfully closed")