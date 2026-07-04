from duplicate_detector import find_duplicates, print_duplicate_report, remove_duplicates

def run_tests():
    """Run test cases for duplicate detection."""

    # Test data
    data = [
        {"id": 1, "name": "Alice", "email": "alice@mail.com"},
        {"id": 2, "name": "Bob", "email": "bob@mail.com"},
        {"id": 3, "name": "Alice", "email": "alice@mail.com"},  # Duplicate of row 0
        {"id": 4, "name": "Charlie", "email": "charlie@mail.com"},
        {"id": 5, "name": "Alice", "email": "alice@mail.com"},  # Duplicate of row 0
        {"id": 6, "name": "Bob", "email": "bob@mail.com"},      # Duplicate of row 1
    ]

    print("=" * 50)
    print("DUPLICATE DETECTION TESTS")
    print("=" * 50)

    # Test 1: Full row comparison
    print("\nTest 1: Full row comparison")
    report = find_duplicates(data)
    print_duplicate_report(report)

    # Test 2: Single key comparison (name)
    print("\nTest 2: Single key comparison (name)")
    report_name = find_duplicates(data, key="name")
    print_duplicate_report(report_name)

    # Test 3: Multiple keys comparison (name, email)
    print("\nTest 3: Multiple keys comparison (name, email)")
    report_multi = find_duplicates(data, key=["name", "email"])
    print_duplicate_report(report_multi)

    # Test 4: Remove duplicates
    print("\nTest 4: Remove duplicates")
    unique_data = remove_duplicates(data)
    print(f"Original length: {len(data)}")
    print(f"Unique length: {len(unique_data)}")
    print("Unique data:")
    for row in unique_data:
        print(f"  {row}")

    print("\n" + "=" * 50)
    print("ALL TESTS COMPLETED")
    print("=" * 50)

if __name__ == "__main__":
    run_tests()