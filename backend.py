import psycopg2
from datetime import datetime

class AadhaarDB:
    def __init__(self):
        # Configure your database connection details here
        self.conn = None
        self.cursor = None
        self.host = "localhost"
        self.database = "Aadhaar system"
        self.user = "postgres"  # Change to your PostgreSQL username
        self.password = "Shikha#03"  # Change to your PostgreSQL password
        self.connect()
        self.create_tables()

    def connect(self):
        """Establishes a connection to the PostgreSQL database."""
        try:
            self.conn = psycopg2.connect(
                host=self.host,
                database=self.database,
                user=self.user,
                password=self.password
            )
            self.cursor = self.conn.cursor()
        except psycopg2.Error as e:
            print(f"Error connecting to database: {e}")

    def disconnect(self):
        """Closes the database connection."""
        if self.conn:
            self.cursor.close()
            self.conn.close()

    def create_tables(self):
        """Creates the necessary tables if they do not exist."""
        try:
            self.cursor.execute("""
                CREATE TABLE IF NOT EXISTS citizens (
                    aadhaar_id SERIAL PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    date_of_birth DATE,
                    gender VARCHAR(10),
                    address TEXT,
                    biometric_id VARCHAR(255) UNIQUE NOT NULL
                );
                CREATE TABLE IF NOT EXISTS authentication_log (
                    log_id SERIAL PRIMARY KEY,
                    aadhaar_id INT,
                    biometric_id VARCHAR(255),
                    timestamp TIMESTAMP NOT NULL,
                    status VARCHAR(20) NOT NULL,
                    FOREIGN KEY (aadhaar_id) REFERENCES citizens(aadhaar_id) ON DELETE SET NULL
                );
            """)
            self.conn.commit()
            return "Tables created successfully."
        except psycopg2.Error as e:
            return f"Error creating tables: {e}"

    # CRUD Operations for Enrollment Management
    def create_citizen(self, name, dob, gender, address, biometric_id):
        """Adds a new citizen record."""
        try:
            self.cursor.execute("SELECT aadhaar_id FROM citizens WHERE biometric_id = %s", (biometric_id,))
            if self.cursor.fetchone() is not None:
                return "De-duplication conflict: A record with this biometric ID already exists."

            self.cursor.execute(
                "INSERT INTO citizens (name, date_of_birth, gender, address, biometric_id) VALUES (%s, %s, %s, %s, %s) RETURNING aadhaar_id",
                (name, dob, gender, address, biometric_id)
            )
            aadhaar_id = self.cursor.fetchone()[0]
            self.conn.commit()
            return f"Citizen enrolled successfully with Aadhaar ID: {aadhaar_id}."
        except psycopg2.Error as e:
            return f"Error creating citizen: {e}"

    def read_citizen(self, aadhaar_id):
        """Retrieves a citizen's record by Aadhaar ID."""
        try:
            self.cursor.execute("SELECT * FROM citizens WHERE aadhaar_id = %s", (aadhaar_id,))
            return self.cursor.fetchone()
        except psycopg2.Error as e:
            return f"Error reading citizen: {e}"

    def update_citizen_address(self, aadhaar_id, new_address):
        """Updates a citizen's address."""
        try:
            self.cursor.execute(
                "UPDATE citizens SET address = %s WHERE aadhaar_id = %s",
                (new_address, aadhaar_id)
            )
            self.conn.commit()
            return "Citizen address updated successfully."
        except psycopg2.Error as e:
            return f"Error updating citizen address: {e}"

    # Authentication and Verification
    def authenticate_biometric_id(self, aadhaar_id, submitted_biometric_id):
        """Authenticates a user based on their Aadhaar and biometric ID."""
        try:
            self.cursor.execute(
                "SELECT biometric_id FROM citizens WHERE aadhaar_id = %s",
                (aadhaar_id,)
            )
            stored_biometric_id = self.cursor.fetchone()
            
            status = "FAILED"
            if stored_biometric_id and stored_biometric_id[0] == submitted_biometric_id:
                status = "SUCCESSFUL"
            
            self.log_authentication_attempt(aadhaar_id, submitted_biometric_id, status)
            return status

        except psycopg2.Error as e:
            return f"Error during authentication: {e}"

    def log_authentication_attempt(self, aadhaar_id, biometric_id, status):
        """Records an authentication attempt."""
        try:
            self.cursor.execute(
                "INSERT INTO authentication_log (aadhaar_id, biometric_id, timestamp, status) VALUES (%s, %s, %s, %s)",
                (aadhaar_id, biometric_id, datetime.now(), status)
            )
            self.conn.commit()
        except psycopg2.Error as e:
            print(f"Error logging authentication attempt: {e}")

    # Business Insights
    def get_insights(self):
        """Retrieves key business insights using aggregate functions."""
        insights = {
            'total_enrolled_citizens': 0,
            'successful_auth_count': 0,
            'failed_auth_count': 0,
            'total_auth_attempts': 0
        }
        try:
            # COUNT
            self.cursor.execute("SELECT COUNT(*) FROM citizens")
            insights['total_enrolled_citizens'] = self.cursor.fetchone()[0]
            self.cursor.execute("SELECT COUNT(*) FROM authentication_log WHERE status = 'SUCCESSFUL'")
            insights['successful_auth_count'] = self.cursor.fetchone()[0]
            self.cursor.execute("SELECT COUNT(*) FROM authentication_log WHERE status = 'FAILED'")
            insights['failed_auth_count'] = self.cursor.fetchone()[0]

            insights['total_auth_attempts'] = insights['successful_auth_count'] + insights['failed_auth_count']
            
            return insights
        except psycopg2.Error as e:
            # Log the error and return the default insights dictionary
            print(f"Error retrieving insights: {e}")
            return insights

    def get_recent_authentication_log(self, limit=10):
        """Retrieves recent authentication attempts."""
        try:
            self.cursor.execute("SELECT * FROM authentication_log ORDER BY timestamp DESC LIMIT %s", (limit,))
            return self.cursor.fetchall()
        except psycopg2.Error as e:
            return f"Error retrieving authentication log: {e}"