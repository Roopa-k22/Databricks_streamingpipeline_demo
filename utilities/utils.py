from pyspark.sql.functions import col, regexp_extract


def is_valid_email(email_col):
    """Returns a boolean column indicating if the email matches a basic pattern."""
    pattern = r"^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$"
    return regexp_extract(email_col, pattern, 0) != ""
