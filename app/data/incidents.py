import pandas as pd
from app.data.db import connect_database

# ---------------------------------------------------------
# INSERT INCIDENT
# ---------------------------------------------------------

def insert_incident(conn, incident_id, timestamp, incidents_type, severity, category, status, description):
    """
    Insert a new cyber incident into the database.

    Args:
        conn: Database connection
        incident_id: Incident identifier (string or number)
        timestamp: Timestamp string (YYYY-MM-DD HH:MM:SS)
        incidents_type: Type of incident (e.g., 'Phishing', 'Malware')
        severity: Severity level (High, Medium, Low)
        category: Category of the incident
        status: Current status (Open, Closed, etc.)
        description: Detailed description

    Returns:
        int: ID of the newly inserted incident
    """
    cursor = conn.cursor()

    query = """
        INSERT INTO cyber_incidents
        (incident_id, timestamp, incidents_type, severity, category, status, description)
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """

    cursor.execute(query, (
        incident_id,
        timestamp,
        incidents_type,
        severity,
        category,
        status,
        description
    ))

    conn.commit()
    return cursor.lastrowid


# ---------------------------------------------------------
# GET ALL INCIDENTS
# ---------------------------------------------------------

def get_all_incidents(conn):
    query = "SELECT * FROM cyber_incidents ORDER BY id DESC"
    df = pd.read_sql_query(query, conn)
    return df


# ---------------------------------------------------------
# GET INCIDENTS BY SEVERITY
# ---------------------------------------------------------

def get_incidents_by_severity(conn, severity):
    query = """
        SELECT *
        FROM cyber_incidents
        WHERE severity = ?
        ORDER BY id DESC
    """
    df = pd.read_sql_query(query, conn, params=(severity,))
    return df


# ---------------------------------------------------------
# GET INCIDENTS BY STATUS
# ---------------------------------------------------------

def get_incidents_by_status(conn, status):
    """
    Retrieve incidents filtered by status.
    """
    query = """
        SELECT *
        FROM cyber_incidents
        WHERE status = ?
        ORDER BY id DESC
    """
    df = pd.read_sql_query(query, conn, params=(status,))
    return df
#--------------------------------------------------------------
# UPDATING INCIDENT STATUS
#--------------------------------------------------------------

def update_incident_status(conn, incident_id, new_status):
    """
    Update the status of an incident by its incident_id.
    """
    cursor = conn.cursor()

    query = """
        UPDATE cyber_incidents
        SET status = ?
        WHERE incident_id = ?
    """

    cursor.execute(query, (new_status, incident_id))
    conn.commit()

    if cursor.rowcount > 0:
        print(f"✅ Incident {incident_id} status updated to '{new_status}'.")
        return True
    else:
        print(f"⚠️ No incident found with incident_id {incident_id}.")
        return False

def delete_incident(conn, incident_id):
    cursor = conn.cursor()

    query = """
        DELETE FROM cyber_incidents
        WHERE incident_id = ?
    """

    cursor.execute(query, (incident_id,))
    conn.commit()

    if cursor.rowcount > 0:
        print(f"🗑️ Incident {incident_id} deleted successfully.")
        return True
    else:
        print(f"⚠️ No incident found with incident_id {incident_id}.")
        return False

# ---------------------------------------------------------
# 1. Count incidents by type
# ---------------------------------------------------------
def get_incidents_by_type_count(conn):
    """
    Count incidents by type.
    Uses: SELECT, FROM, GROUP BY, ORDER BY
    """
    query = """
    SELECT incidents_type, COUNT(*) AS count
    FROM cyber_incidents
    GROUP BY incidents_type
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    return df


# ---------------------------------------------------------
# 2. Count high-severity incidents grouped by status
# ---------------------------------------------------------
def get_high_severity_by_status(conn):
    """
    Count high severity incidents by status.
    Uses: SELECT, FROM, WHERE, GROUP BY, ORDER BY
    """
    query = """
    SELECT status, COUNT(*) AS count
    FROM cyber_incidents
    WHERE severity = 'High'
    GROUP BY status
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn)
    return df


# ---------------------------------------------------------
# 3. Find incident types with more than min_count occurrences
# ---------------------------------------------------------
def get_incident_types_with_many_cases(conn, min_count=5):
    """
    Find incident types with more than min_count cases.
    Uses: SELECT, FROM, GROUP BY, HAVING, ORDER BY
    """
    query = """
    SELECT incidents_type, COUNT(*) AS count
    FROM cyber_incidents
    GROUP BY incidents_type
    HAVING COUNT(*) > ?
    ORDER BY count DESC
    """
    df = pd.read_sql_query(query, conn, params=(min_count,))
    return df


#test code
'''
conn = connect_database()

df = get_all_incidents(conn)

if len(df) > 0:
    first_incident_id = df.iloc[0]['incident_id']
    print(f"\nDeleting incident {first_incident_id}...")
    delete_incident(conn, first_incident_id)

conn.close()

conn = connect_database()

df = get_all_incidents(conn)

if len(df) > 0:
    first_incident_id = df.iloc[0]['incident_id']
    print(f"\nUpdating incident {first_incident_id}...")

    update_incident_status(conn, first_incident_id, "Resolved")

    # Verify the update
    df_updated = pd.read_sql_query(
        "SELECT incident_id, status FROM cyber_incidents WHERE incident_id = ?",
        conn,
        params=(first_incident_id,)
    )
    print(f"   New status: {df_updated.iloc[0]['status']}")

conn.close()
'''

