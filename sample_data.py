import pandas as pd
from datetime import datetime, timedelta
import random

# Create sample data for testing
sample_data = [
    {"Name": "John Doe", "Salary": 50000, "Joining Date": "2023-01-15"},
    {"Name": "Jane Smith", "Salary": 60000, "Joining Date": "2022-05-20"},
    {"Name": "Bob Johnson", "Salary": 55000, "Joining Date": "2023-03-10"},
    {"Name": "", "Salary": 45000, "Joining Date": "2023-02-01"},  # Missing name - should be removed
    {"Name": "Alice Brown", "Salary": "", "Joining Date": "2022-12-01"},  # Missing salary - should be removed
    {"Name": "Charlie Wilson", "Salary": 70000, "Joining Date": "2023-06-15"},
    {"Name": "Diana Davis", "Salary": 48000, "Joining Date": "2022-09-30"},
    {"Name": "Eva Martinez", "Salary": 52000, "Joining Date": "2023-04-05"},
]

# Create DataFrame
df = pd.DataFrame(sample_data)

# Save to Excel file
df.to_excel('sample_employees.xlsx', index=False)
print("Sample Excel file 'sample_employees.xlsx' created successfully!")
print(f"Created {len(sample_data)} rows of sample data")
print("Includes 2 rows with missing data that should be cleaned out") 