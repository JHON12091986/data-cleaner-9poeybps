import pandas as pd
from typing import List, Dict, Any, Tuple

def validate_schema(df: pd.DataFrame, expected_schema: Dict[str, Any]) -> Dict[str, Any]:
    """
    Validate DataFrame against an expected schema.
    
    Args:
        df: pandas DataFrame to validate
        expected_schema: Dict with column names and expected types
    
    Returns:
        Dict with validation results
    """
    report = {
        "total_rows": len(df),
        "columns_present": list(df.columns),
        "missing_columns": [],
        "invalid_values": {},
        "valid": True
    }
    
    # Check for missing columns
    expected_cols = set(expected_schema.keys())
    present_cols = set(df.columns)
    missing = expected_cols - present_cols
    if missing:
        report["missing_columns"] = list(missing)
        report["valid"] = False
    
    # Validate values in each column
    for col, expected_type in expected_schema.items():
        if col not in df.columns:
            continue
        
        invalid_rows = []
        for idx, value in enumerate(df[col]):
            if not isinstance(value, expected_type) and pd.notna(value):
                invalid_rows.append({
                    "row": idx,
                    "value": value,
                    "expected_type": expected_type.__name__
                })
        
        if invalid_rows:
            report["invalid_values"][col] = invalid_rows
            report["valid"] = False
    
    return report

def print_validation_report(report: Dict[str, Any]) -> None:
    """Print a human-readable validation report."""
    print("=" * 50)
    print("SCHEMA VALIDATION REPORT")
    print("=" * 50)
    print(f"Total rows: {report['total_rows']}")
    print(f"Columns present: {', '.join(report['columns_present'])}")
    
    if report["missing_columns"]:
        print(f"\n❌ Missing columns: {', '.join(report['missing_columns'])}")
    else:
        print("\n✅ All expected columns present")
    
    if report["invalid_values"]:
        print("\n❌ Invalid values found:")
        for col, errors in report["invalid_values"].items():
            print(f"  Column '{col}': {len(errors)} invalid values")
            for err in errors[:3]:
                print(f"    - Row {err['row']}: '{err['value']}' (expected {err['expected_type']})")
    else:
        print("\n✅ All values are valid")
    
    print("\n" + "=" * 50)
    print(f"Overall status: {'✅ PASSED' if report['valid'] else '❌ FAILED'}")
    print("=" * 50)