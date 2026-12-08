
import openpyxl
import mysql.connector
from decimal import Decimal

connection = None
cursor = None
workbook = None

inserted_records = []

try:
    # STEP 1: Read Excel workbook
    workbook = openpyxl.load_workbook(
        "products_testdata.xlsx",
        data_only=True
    )

    sheet = workbook["Sheet1"]

    # STEP 2: Establish MySQL connection
    connection = mysql.connector.connect(
        host="localhost",
        port=3306,
        user="root",
        password="MYsql@root123",
        database="ecommerce_db"
    )

    cursor = connection.cursor()

    # STEP 3: Prepare INSERT query
    insert_query = """
    INSERT INTO products
    (product_name, category_id, price, description, is_active)
    VALUES (%s, %s, %s, %s, %s)
    """

    # STEP 4: Read Excel records, excluding header
    for row in sheet.iter_rows(min_row=2, values_only=True):

        # Skip completely empty rows
        if all(value is None for value in row):
            continue

        product_name, category_id, price, description, is_active = row

        # Convert Excel values to suitable Python types
        category_id = int(category_id)
        price = Decimal(str(price))

        if isinstance(is_active, str):
            is_active = is_active.strip().lower() in ("true", "1", "yes")
        else:
            is_active = bool(is_active)

        # Expected data from Excel
        expected_data = (
            product_name,
            category_id,
            price,
            description,
            is_active
        )

        # STEP 5: Insert Excel data into MySQL
        cursor.execute(insert_query, expected_data)

        # Capture the automatically generated product ID
        product_id = cursor.lastrowid

        inserted_records.append(
            (product_id, expected_data)
        )

        print("Inserted:", product_name)

    # STEP 6: Save inserted records
    connection.commit()

    print("\nAll Excel records inserted successfully!")

    # STEP 7: Prepare SELECT query
    select_query = """
    SELECT product_name, category_id, price,
           description, is_active
    FROM products
    WHERE product_id = %s
    """

    print("\n========== DATABASE VALIDATION ==========")

    passed = 0
    failed = 0

    # STEP 8: Fetch and validate each inserted product
    for product_id, expected_data in inserted_records:

        cursor.execute(select_query, (product_id,))

        actual_record = cursor.fetchone()

        if actual_record is None:
            print("FAIL: Product ID", product_id, "not found")
            failed += 1
            continue

        actual_data = (
            actual_record[0],
            int(actual_record[1]),
            Decimal(str(actual_record[2])),
            actual_record[3],
            bool(actual_record[4])
        )

        # STEP 9: Compare Excel data with MySQL data
        if expected_data == actual_data:

            print("PASS:", expected_data[0])
            passed += 1

        else:

            print("FAIL:", expected_data[0])
            print("Expected:", expected_data)
            print("Actual:  ", actual_data)
            failed += 1

    # STEP 10: Display final result
    print("\n========== FINAL RESULT ==========")
    print("Total Records:", len(inserted_records))
    print("Passed:", passed)
    print("Failed:", failed)

except Exception as error:

    if connection is not None and connection.is_connected():
        connection.rollback()

    print("Error:", error)

finally:

    if cursor is not None:
        cursor.close()

    if connection is not None and connection.is_connected():
        connection.close()

    if workbook is not None:
        workbook.close()

    print("\nResources closed.")
