# Cloud-Based Intelligent Data Redundancy Removal System

A high-performance data validation and ingestion pipeline that connects to a cloud-hosted MySQL database. The system dynamically validates incoming traffic to prevent database clutter, reduce cloud storage overhead, and maintain data integrity.

## 🚀 Key Features
* **Automated Cloud Initialization:** Dynamically verifies and provisions the required structural database schemas over a live cloud environment on startup.
* **Cryptographic Data Hashing:** Utilizes `SHA-256` hashing algorithms to map a digital fingerprint for every unique incoming entry, instantly identifying and blocking exact duplicates.
* **Fuzzy Logic Validation:** Leverages the Levenshtein Distance algorithm (`rapidfuzz`) to catch near-duplicates, minor text variations, and typos, preventing false-positive data insertions.
* **Cloud Architecture Integration:** Built to connect seamlessly with remote distributed databases (configured with Aiven Cloud MySQL).

## 🛠️ Tech Stack
* **Language:** Python 3.12
* **Database:** MySQL (Cloud-Hosted)
* **Key Libraries:** `mysql-connector-python`, `rapidfuzz`

## 🖥️ Expected System Output
When running the simulation pipeline, the system logs real-time validation gates directly to the terminal:

```text
🚀 Starting Data Redundancy Removal System...

✨ Cloud Database Initialization Complete (Table Verified/Created).

✅ [SUCCESS] Unique data appended: Gayami Jayawardana (gayami@example.com)
❌ [BLOCKED] Exact duplicate detected for gayami@example.com (Hash match).
⚠️ [BLOCKED] Potential redundancy detected. 'Gayami Jayawardane' is 94.4% similar to existing user 'Gayami Jayawardana'.
✅ [SUCCESS] Unique data appended: Sathuta Perera (sathuta@example.com)