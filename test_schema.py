import pandas as pd
from schema_validator import validate_schema, print_validation_report

# Create sample data
df = pd.DataFrame({
    "name": ["Alice", "Bob", "Charlie"],
    "age": [25, 30, 35],
    "email": ["alice@mail.com", "bob@mail.com", None]
})

# Expected schema
expected = {
    "name": str,
    "age": int,
    "email": str
}

# Validate
report = validate_schema(df, expected)
print_validation_report(report)