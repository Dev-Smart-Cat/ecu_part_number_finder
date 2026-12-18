import streamlit as st
from pathlib import Path
from dotenv import load_dotenv
from utils import db_connection, part_number_finder, get_brands_list_from_dict, brands_under_makes_dict


# Read variables from a .env file and set them in os.environ.
# parent.parent to read the .env
load_dotenv(Path(__file__).parent.parent / ".env", override=True)

# List with all manufacturer names
make_names = get_brands_list_from_dict(brands_under_makes_dict)

make = st.selectbox("Make Name:", make_names)

make_selected = brands_under_makes_dict[make]

# Input the part number
part_number = st.text_input("Part Number", type="search")

if st.button("Research", type='primary'):
    try:
        # Call the function to open database connection
        conn = db_connection()

        st.write(part_number_finder(conn, make_selected, part_number))
    except Exception as e:
        st.write(e)
 