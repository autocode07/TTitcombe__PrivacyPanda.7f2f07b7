"""
Code for identifying addresses
"""
import re
from typing import List

import pandas as pd
from numpy import dtype as np_dtype

__all__ = ["check_addresses"]

OBJECT_DTYPE = np_dtype("O")

# ----- Regex constants ----- #
LETTER = "[a-zA-Z]"

# UK Postcode
UK_POSTCODE_PATTERN = re.compile(
    LETTER + LETTER + "\\d{1,2}" + "\\s+" + "\\d" + LETTER + LETTER
)

# Street names
STREET_ENDINGS = r"(street|road|way|avenue|st|rd|wy|ave)"

# Simple address is up to a four digit number + street name with 1-10 characters
# + one of "road", "street", "way", "avenue"
SIMPLE_ADDRESS_PATTERN = re.compile(
    "[0-9]{1,4}\\s[a-z]{1,10}\\s" + STREET_ENDINGS, re.I
)


def check_addresses(df: pd.DataFrame) -> List:
    """
    Check a dataframe for columns containing addresses. Returns a list of column
    names which contain at least one address

    "Addresses" currently only concerns UK postcodes and simple street names.
    This implementation does not consider whether the addresses are real.

    Parameters
    ----------
    df : pandas.DataFrame
        The dataframe to check

    Returns
    -------
    List
        The names of columns which contain at least one address
    """
    address_columns = []
    
    for column_name in df.columns:
        # Only check columns with object dtype (likely strings)
        if df[column_name].dtype == OBJECT_DTYPE:
            # Check each value in the column
            for value in df[column_name]:
                # Skip NaN values
                if pd.isna(value):
                    continue
                
                # Convert to string if not already
                value_str = str(value)
                
                # Check if value matches UK postcode pattern
                if UK_POSTCODE_PATTERN.search(value_str):
                    address_columns.append(column_name)
                    break
                
                # Check if value matches simple address pattern
                if SIMPLE_ADDRESS_PATTERN.search(value_str):
                    address_columns.append(column_name)
                    break
    
    return address_columns
