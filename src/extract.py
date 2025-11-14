import mysql.connector
import pandas as pd

def connect_to_mysql(dbname, host, port, user, password):
    """Connect to local MySQL database"""
    try:
        connection = mysql.connector.connect(
            host=host,
            user=user,
            password=password,
            database=dbname,
            port=port
        )
        print("✅ Connection to MySQL successful")
        return connection
    except mysql.connector.Error as err:
        print(f"❌ Error: {err}")
        return None


def extract_transaction_data(dbname, host, port, user, password):
    """
    Connects to MySQL, extracts and cleans transaction data.
    The query below assumes a table named 'online_transactions' exists in your MySQL database.
    You can adjust the table/column names based on your local schema.
    """

    # Connect to MySQL
    connection = connect_to_mysql(dbname, host, port, user, password)

    if connection is None:
        raise Exception("Database connection failed!")

    # Example SQL query (simplified for MySQL)
    query = """
    SELECT 
        invoice,
        stock_code,
        COALESCE(description, 'Unknown') AS description,
        price,
        quantity,
        price * quantity AS total_order_value,
        CAST(invoice_date AS DATETIME) AS invoice_date,
        customer_id,
        country
    FROM online_transactions
    WHERE customer_id <> ''
    AND stock_code NOT IN ('BANK CHARGES', 'POST', 'D', 'M', 'CRUK');
    """

    # Read SQL query into DataFrame
    df = pd.read_sql(query, connection)

    print(f"✅ Extracted {df.shape[0]} records from MySQL.")
    connection.close()
    return df
