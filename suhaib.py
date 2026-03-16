import pandas as pd
from faker import Faker
import random

# Initialize Faker for generating fake data
fake = Faker()

def generate_dummy_data(num_records=10):
    """
    Generate a DataFrame with dummy user data.
    
    :param num_records: Number of rows to generate
    :return: pandas DataFrame
    """
    if not isinstance(num_records, int) or num_records <= 0:
        raise ValueError("num_records must be a positive integer.")

    data = []
    for _ in range(num_records):
        data.append({
            "Name": fake.name(),
            "Email": fake.email(),
            "Address": fake.address().replace("\n", ", "),
            "Age": random.randint(18, 70),
            "Join Date": fake.date_between(start_date='-5y', end_date='today')
        })

    return pd.DataFrame(data)

if __name__ == "__main__":
    try:
        # Generate 5 dummy records
        df = generate_dummy_data(5)
        print(df)
    except Exception as e:
        print(f"Error: {e}")
