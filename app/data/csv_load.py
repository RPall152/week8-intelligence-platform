import pandas as pd
from pathlib import Path
from app.data.db import connect_database, DATA_DIR


def load_csv_to_table(conn, csv_path, table_name):
    """
    Load a CSV file into a database table using pandas.

    Args:
        conn: SQLite database connection
        csv_path: Path to CSV file
        table_name: Target database table

    Returns:
        int: Number of rows loaded
    """

    path = Path(csv_path)

    # Check if file exists
    if not path.exists():
        print(f"⚠️  Warning: {csv_path} not found. Skipping.")
        return 0

    # Read CSV
    df = pd.read_csv(path)

    # Clean column names
    df.columns = df.columns.str.strip()

    # Preview
    print(f"\n📄 Loading {csv_path}...")
    print(f"   Columns: {list(df.columns)}")
    print(f"   Rows: {len(df)}")

    # Insert into database
    df.to_sql(table_name, conn, if_exists='append', index=False)

    print(f"   ✔ Loaded {len(df)} rows into '{table_name}' table.")
    return len(df)


def load_all_csv_data(conn):
    """
    Load all domain CSV files into the database.
    """
    print("\n🚀 Starting CSV data loading...")

    total_rows = 0

    # Load cyber incidents
    total_rows += load_csv_to_table(
        conn,
        DATA_DIR / "cyber_incidents.csv",
        "cyber_incidents"
    )

    # Load datasets metadata
    total_rows += load_csv_to_table(
        conn,
        DATA_DIR / "datasets_metadata.csv",
        "datasets_metadata"
    )

    # Load IT tickets
    total_rows += load_csv_to_table(
        conn,
        DATA_DIR / "it_tickets.csv",
        "it_tickets"
    )

    print(f"\n📊 Total rows loaded: {total_rows}")
    return total_rows


# TEST — Only runs if you run this file directly
if __name__ == "__main__":
    from schema import create_all_tables

    conn = connect_database()
    create_all_tables(conn)
    load_all_csv_data(conn)
    conn.close()