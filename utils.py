import psycopg2 as pg
import os
import traceback


# This dictionary was created to map the brands under the make 
# that name the table on the database. 
brands_under_makes_dict = {
    "Jeep": "Chrysler",
    "Dodge": "Chrysler",
    "Fiat": "Chrysler",
    "Plymouth": "Chrysler",
    "Chrysler": "Chrysler",
    "Chevrolet": "GM",
    "Buick": "GM", 
    "Cadillac": "GM",
    "Geo": "GM",
    "GMC": "GM",
    "Hummer": "GM",
    "Oldsmobile": "GM",
    "Pontiac": "GM",
    "Saturn": "GM",
    "Ford": "Ford",
    "Lincoln": "Ford",
    "Mercury": "Ford",
    "Mazda": "Mazda",
    "Toyota": "Toyota",
    "Lexus": "Toyota",
    "Scion": "Toyota",
    "Nissan": "Nissan",
    "Infiniti": "Nissan",
    "Isuzu": "Isuzu"
}

def get_brands_list_from_dict(brands_makes_dict):

    """
    Returns a list with all brands from the dictionary brands_under_makes_dict with brands: makes.

    Args: brands_makes_dict (dict): Dictionary to map makes and which brands are under them.
    
    Returns:
        list: List containing all brand names.
    
    """
    
    brands_list = []

    for brands, makes in brands_makes_dict.items():
        brands_list.append(brands)

    return sorted(brands_list)


def db_connection():

    """
    Creates and returns a PostgreSQL database connection using credentials from environment variables.

    Returns:
        conn: Postgres connection object.
    """
    try:
        conn = pg.connect(
            host=os.getenv("HOST_NAME"),
            port=int(os.getenv("PORT_NUMBER", 5432)),
            dbname=os.getenv("DB_NAME"),
            user=os.getenv("USER_NAME"),
            password=os.getenv("PASSWORD")
        )
        return conn
    except Exception:
        traceback.print_exc()
        raise


def part_number_finder(conn, make, number):

    """
    Research in the database the hardware part number based on the inputted software part number.

    Args: conn (Postgres connection object).

    Returns:
        hardware part number: Return a string alone representing the hardware part number. 

    """

    # Create table name from a make name given
    make_name = f"part_numbers_{make.lower()}"
    
    # query the columns of the tables
    cur = conn.cursor()
    cur.execute(f"SELECT * FROM {make_name}")
    columns = cur.description

    
    # Append the column names in a list
    col_list = []

    for i in range(len(columns)):
        col_list.append(columns[i][0])

    hardware = f"%{number}%"

    # Query the hardware number from a given part number
    for col in col_list:
        cur.execute(
            f"SELECT hardware FROM {make_name} WHERE LOWER({col}) LIKE LOWER(%s)",
            (hardware,)
        )
        # Fetch the hardware
        row = cur.fetchall()
        # Condition to stop the loop when data is present 
        if row:
            break

    # Close the database connection
    cur.close()
    conn.close()

    if row:
        hdw_found = "".join(row[0])
        return hdw_found
    else:
        hdw_not_found = f"Hardware not found through {number}"
        return hdw_not_found