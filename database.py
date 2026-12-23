
import sqlite3

DB_NAME = "leetcode_history.db"


# ==========================================
# 1. CONNECT TO DATABASE
# ==========================================

def get_connection():

    return sqlite3.connect(DB_NAME)


# ==========================================
# 2. CREATE DATABASE TABLE
# ==========================================

def create_table():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS solutions (

            id INTEGER PRIMARY KEY AUTOINCREMENT,

            problem_id TEXT,
            title TEXT,
            difficulty TEXT,
            problem_date TEXT,

            description TEXT,
            analysis TEXT,
            solution TEXT,
            explanation TEXT,

            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,

            UNIQUE(problem_id, problem_date)
        )
    """)

    conn.commit()
    conn.close()


# ==========================================
# 3. SAVE GENERATED SOLUTION
# ==========================================

def save_solution(problem, analysis, solution, explanation):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        INSERT OR REPLACE INTO solutions
        (
            problem_id,
            title,
            difficulty,
            problem_date,
            description,
            analysis,
            solution,
            explanation
        )
        VALUES (?, ?, ?, ?, ?, ?, ?, ?)
    """, (
        str(problem["id"]),
        problem["title"],
        problem["difficulty"],
        problem["date"],
        problem["description"],
        analysis,
        solution,
        explanation
    ))

    conn.commit()
    conn.close()


# ==========================================
# 4. FETCH ALL SAVED SOLUTIONS
# ==========================================

def get_all_solutions():

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT
            id,
            problem_id,
            title,
            difficulty,
            problem_date,
            created_at
        FROM solutions
        ORDER BY problem_date DESC
    """)

    records = cursor.fetchall()

    conn.close()

    return records


# ==========================================
# 5. FETCH ONE SOLUTION
# ==========================================

def get_solution(solution_id):

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT *
        FROM solutions
        WHERE id = ?
    """, (solution_id,))

    record = cursor.fetchone()

    conn.close()

    return record


# ==========================================
# 6. INITIALIZE DATABASE
# ==========================================

create_table()
