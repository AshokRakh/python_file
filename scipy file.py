import scipy as sc
# from scipy import constants
# print(constants.pi)
# print(constants.day)
# print(dir(constants))

import pandas as pd

data = {
    'id': [1, 2, 3],
    'name': ['John', 'Jane', 'Alice'],
    'age': [25, 30, 35],
    'dob': ['1990-01-01', '1985-05-15', '1992-12-25']
}
df = pd.DataFrame(data)
'''
print(df)
result, message =df(
    df,
    n_cols=4,
    n_rows=(2, 5),
    columns=['id', 'name', 'age', 'dob'],
    column_types={'id': 'int64', 'name': 'object', 'age': 'int64', 'dob': 'object'},
    check_duplicates=True,
    check_null_values=True,
    unique_columns=['id'],
    column_ranges={'age': (18, 60)},
    date_columns=['dob'],
    categorical_columns={'gender': ['Male', 'Female']}
)

print(result, message)
'''

import pandas as pd
from datetime import datetime

def validate_dataframe(
    df,
    n_cols=None,
    n_rows=None,
    columns=None,
    column_types=None,
    check_duplicates=False,
    check_null_values=False,
    unique_columns=None,
    column_ranges=None,
    date_columns=None,
    categorical_columns=None
):

    # 1. Number of columns check
    if n_cols is not None and len(df.columns) != n_cols:
        return False, f"Expected {n_cols} columns, but found {len(df.columns)} columns."

    # 2. Number of rows check
    if n_rows is not None:
        min_rows, max_rows = n_rows
        if not (min_rows <= len(df) <= max_rows):
            return False, f"Expected rows between {min_rows} and {max_rows}, but found {len(df)} rows."

    # 3. Required columns check
    if columns is not None:
        missing_columns = [col for col in columns if col not in df.columns]
        if missing_columns:
            return False, f"Missing columns: {missing_columns}."

    # 4. Column data types check
    if column_types is not None:
        for col, expected_type in column_types.items():
            if col in df.columns and not df[col].dtype == expected_type:
                return False, f"Column '{col}' has incorrect data type. Expected {expected_type}, found {df[col].dtype}."

    # 5. Duplicate rows check
    if check_duplicates and df.duplicated().any():
        return False, "Duplicate rows found in the DataFrame."

    # 6. Null values check
    if check_null_values and df.isnull().any().any():
        return False, "Null values found in the DataFrame."

    # 7. Unique columns check
    if unique_columns is not None:
        for col in unique_columns:
            if col in df.columns and not df[col].is_unique:
                return False, f"Column '{col}' does not have unique values."

    # 8. Numeric column ranges check
    if column_ranges is not None:
        for col, (min_val, max_val) in column_ranges.items():
            if col in df.columns and not (df[col].between(min_val, max_val).all()):
                return False, f"Column '{col}' has values outside the range ({min_val}, {max_val})."

    # 9. Date columns format check
    if date_columns is not None:
        for col in date_columns:
            if col in df.columns:
                try:
                    pd.to_datetime(df[col], format='%Y-%m-%d')
                except ValueError:
                    return False, f"Column '{col}' has invalid date format. Expected format: YYYY-MM-DD."

    # 10. Categorical columns check
    if categorical_columns is not None:
        for col, allowed_values in categorical_columns.items():
            if col in df.columns and not df[col].isin(allowed_values).all():
                return False, f"Column '{col}' contains values not in {allowed_values}."

    # If all checks pass
    return True, "Validation successful."


import pandas as pd

# DataFrame तयार करणे
data = {
    'id': [1, 2, 3],
    'name': ['John', 'Jane', 'Alice'],
    'age': [25, 30, 35],
    'dob': ['1990-01-01', '1985-05-15', '1992-12-25']
}
df = pd.DataFrame(data)

# DataFrame ची व्हॅलिडेशन करणे
result, message = validate_dataframe(
    df,
    n_cols=4,
    n_rows=(2, 5),
    columns=['id', 'name', 'age', 'dob'],
    column_types={'id': 'int64', 'name': 'object', 'age': 'int64', 'dob': 'object'},
    check_duplicates=True,
    check_null_values=True,
    unique_columns=['id'],
    column_ranges={'age': (18, 60)},
    date_columns=['dob'],
    categorical_columns={'gender': ['Male', 'Female']}
)

# निकाल प्रिंट करणे
print(result, message)