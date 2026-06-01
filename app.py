import hashlib
import mysql.connector
from rapidfuzz import fuzz

# 1. Establish connection to the cloud database
def get_db_connection():
    return mysql.connector.connect(
        host="# Hidden for security",
        port=26347,                                
        user="avnadmin",                           
        password="# Hidden for security",      
        database="defaultdb"                       
    )

# New: Automatic Table Creator Helper
def initialize_cloud_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    # This automatically sets up the table in the cloud if it's missing!
    create_table_query = """
    CREATE TABLE IF NOT EXISTS users (
        id INT AUTO_INCREMENT PRIMARY KEY,
        name VARCHAR(100),
        email VARCHAR(100),
        data_hash VARCHAR(64) UNIQUE,
        status VARCHAR(50) DEFAULT 'Verified'
    );
    """
    cursor.execute(create_table_query)
    conn.commit()
    cursor.close()
    conn.close()
    print("✨ Cloud Database Initialization Complete (Table Verified/Created).\n")

# 2. Generate a unique SHA-256 digital fingerprint for a record
def generate_hash(name, email):
    data_string = f"{name.strip().lower()}|{email.strip().lower()}"
    return hashlib.sha256(data_string.encode()).hexdigest()

# 3. Validation Mechanism: Check against existing database records
def validate_and_insert(name, email):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    
    new_hash = generate_hash(name, email)
    
    # RULE 1: Check for Exact Duplicate via Hash
    cursor.execute("SELECT id FROM users WHERE data_hash = %s", (new_hash,))
    if cursor.fetchone():
        print(f"❌ [BLOCKED] Exact duplicate detected for {email} (Hash match).")
        conn.close()
        return False

    # RULE 2: Check for Near-Duplicates / False Positives (Fuzzy Matching)
    cursor.execute("SELECT name, email FROM users")
    existing_records = cursor.fetchall()
    
    for record in existing_records:
        name_similarity = fuzz.ratio(name.lower(), record['name'].lower())
        if name_similarity > 85:
            print(f"⚠️ [BLOCKED] Potential redundancy detected. '{name}' is {name_similarity:.1f}% similar to existing user '{record['name']}'.")
            conn.close()
            return False

    # RULE 3: If unique and verified, append to the database
    try:
        query = "INSERT INTO users (name, email, data_hash) VALUES (%s, %s, %s)"
        cursor.execute(query, (name.strip(), email.strip(), new_hash))
        conn.commit()
        print(f"✅ [SUCCESS] Unique data appended: {name} ({email})")
    except mysql.connector.Error as err:
        print(f"Database Error: {err}")
    finally:
        conn.close()

# --- Simulating Incoming Cloud Data Traffic ---
if __name__ == "__main__":
    print("🚀 Starting Data Redundancy Removal System...\n")
    
    # Run the table initialization first to make sure the database is ready!
    initialize_cloud_table()
    
    # Entry 1: Fresh Data
    validate_and_insert("Gayami Jayawardana", "gayami@example.com")
    
    # Entry 2: Exact Duplicate Attempt
    validate_and_insert("Gayami Jayawardana", "gayami@example.com")
    
    # Entry 3: Near-Duplicate / Typo Attempt (False Positive Gatekeeping)
    validate_and_insert("Gayami Jayawardane", "gayami2@example.com") 
    
    # Entry 4: Completely New Data
    validate_and_insert("Sathuta Perera", "sathuta@example.com")