import streamlit as st
import sqlite3
from datetime import datetime

# -----------------------------
# Database Connection
# -----------------------------
conn = sqlite3.connect("notes.db", check_same_thread=False)
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute("""
CREATE TABLE IF NOT EXISTS notes(
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    note TEXT NOT NULL,
    created_at TEXT
)
""")
conn.commit()

# -----------------------------
# Functions
# -----------------------------
def save_note(note):
    cursor.execute(
        "INSERT INTO notes(note, created_at) VALUES (?, ?)",
        (note, datetime.now().strftime("%d-%m-%Y %H:%M:%S"))
    )
    conn.commit()

def get_notes():
    cursor.execute("SELECT * FROM notes ORDER BY id DESC")
    return cursor.fetchall()

def delete_note(note_id):
    cursor.execute("DELETE FROM notes WHERE id=?", (note_id,))
    conn.commit()

# -----------------------------
# Streamlit UI
# -----------------------------
st.set_page_config(page_title="Notes App", page_icon="📝", layout="centered")

st.title("📝 Notes Application")

st.write("Write and save your notes.")

note = st.text_area("Enter your note", height=150)

if st.button("💾 Save Note"):
    if note.strip():
        save_note(note)
        st.success("Note saved successfully!")
        st.rerun()
    else:
        st.warning("Please enter a note.")

st.divider()

st.subheader("📋 Saved Notes")

notes = get_notes()

if notes:
    for note_id, text, created in notes:
        with st.container(border=True):
            st.write(f"**{created}**")
            st.write(text)

            if st.button("Delete", key=note_id):
                delete_note(note_id)
                st.success("Note deleted.")
                st.rerun()
else:
    st.info("No notes available.")
