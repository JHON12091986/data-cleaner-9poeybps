from date_normalizer import normalize_date, normalize_dates_in_list, normalize_dates_in_dict

# Test individual dates
test_dates = [
    "12/25/2024",  # MM/DD/YYYY -> 2024-12-25
    "25/12/2024",  # DD/MM/YYYY -> 2024-12-25
    "2024-12-25",  # YYYY-MM-DD -> 2024-12-25
    "12/25/24",    # MM/DD/YY -> 2024-12-25
    "25-12-2024",  # DD-MM-YYYY -> 2024-12-25
    "invalid",     # -> None
    "not a date",  # -> None
    None,          # -> None
]

for date in test_dates:
    print(f"{date} -> {normalize_date(date)}")

# Test list
mixed = ["12/25/2024", "invalid", "2024-12-25", "not a date"]
print(f"\nList: {mixed}")
print(f"Normalized: {normalize_dates_in_list(mixed)}")

# Test dict
data = {
    "date1": "12/25/2024",
    "date2": "invalid",
    "date3": "2024-12-25",
    "name": "John"
}
print(f"\nDict: {data}")
print(f"Normalized: {normalize_dates_in_dict(data, ['date1', 'date2', 'date3'])}")