from typing import List, Dict, Any, Optional, Union
from collections import defaultdict

def find_duplicates(data: List[Dict[str, Any]], key: Optional[Union[str, List[str]]] = None) -> Dict[str, Any]:
    """
    Find duplicate rows in a list of dictionaries.

    Args:
        data: List of dictionaries to check
        key: Key or list of keys to check for duplicates.
             If None, use all keys (full row comparison).

    Returns:
        Dictionary with duplicate report:
        - duplicate_indices: Dict mapping duplicate keys to list of indices
        - duplicate_count: Number of duplicate groups
        - total_duplicates: Total duplicate rows
    """
    if not data:
        return {
            "duplicate_indices": {},
            "duplicate_count": 0,
            "total_duplicates": 0
        }

    seen = defaultdict(list)

    for idx, row in enumerate(data):
        if key is None:
            # Use all keys for comparison
            compare_key = tuple(row.items())
        elif isinstance(key, list):
            # Use specific keys
            compare_key = tuple(row.get(k) for k in key)
        else:
            # Use a single key
            compare_key = row.get(key)

        seen[compare_key].append(idx)

    duplicate_indices = {}
    duplicate_count = 0
    total_duplicates = 0

    for key_vals, indices in seen.items():
        if len(indices) > 1:
            duplicate_indices[str(key_vals)] = indices
            duplicate_count += 1
            total_duplicates += len(indices)

    return {
        "duplicate_indices": duplicate_indices,
        "duplicate_count": duplicate_count,
        "total_duplicates": total_duplicates
    }

def print_duplicate_report(report: Dict[str, Any]) -> None:
    """Print a human-readable duplicate report."""
    print("=" * 50)
    print("DUPLICATE DETECTION REPORT")
    print("=" * 50)

    if report["duplicate_count"] == 0:
        print("No duplicates found.")
        return

    print(f"Duplicate groups found: {report['duplicate_count']}")
    print(f"Total duplicate rows: {report['total_duplicates']}")

    print("\nDuplicate details:")
    for key_vals, indices in report["duplicate_indices"].items():
        print(f"  Key: {key_vals}")
        print(f"    Row indices: {indices}")
        print(f"    Count: {len(indices)}")

    print("=" * 50)

def remove_duplicates(data: List[Dict[str, Any]], key: Optional[Union[str, List[str]]] = None) -> List[Dict[str, Any]]:
    """
    Remove duplicate rows, keeping the first occurrence.

    Args:
        data: List of dictionaries
        key: Key or list of keys to check for duplicates

    Returns:
        List with duplicates removed
    """
    seen = set()
    result = []

    for row in data:
        if key is None:
            compare_key = tuple(row.items())
        elif isinstance(key, list):
            compare_key = tuple(row.get(k) for k in key)
        else:
            compare_key = row.get(key)

        if compare_key not in seen:
            seen.add(compare_key)
            result.append(row)

    return result