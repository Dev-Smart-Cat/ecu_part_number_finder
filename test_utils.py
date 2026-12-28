import os
import pytest
from dotenv import load_dotenv
from utils import brands_under_makes_dict, get_brands_list_from_dict, db_connection, part_number_finder


# Test 1: Dictionary structure
def test_brands_under_makes_dict_is_not_empty():
    # Use the function len() to assert the dictionary has content
    assert len(brands_under_makes_dict) > 0

# Test 2: Test the dictionary contains the expected Make names
def test_brands_under_makes_dict_values():
    for key, value in brands_under_makes_dict.items():
        assert value in ["Chrysler", "GM", "Ford", "Mazda", "Toyota", "Nissan", "Isuzu"], f"{value} not found in dict"


# Test 3: Test list returning and it is not empty  
def test_get_brands_list_from_dict():
    # isinstance() function used to test a list is returned
    assert isinstance(get_brands_list_from_dict(brands_under_makes_dict), list)
    # Adding a second test to confirm the returned list is not empty
    assert len(get_brands_list_from_dict(brands_under_makes_dict)) > 0

# Test 4: Test db connection
def test_db_connection():

    load_dotenv()   # reads variables from a .env file and set them in os.environ
        
    conn = db_connection()      # Attempt to open a Postgres connection
    assert conn is not None     # Asserting object connection exists
    conn.close()                # Close the connection after testing

# Test 5: