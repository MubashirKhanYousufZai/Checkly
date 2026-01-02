import streamlit as st
import requests
from typing import List, Dict

# =======================
# CONFIG
# =======================
API_URL = "http://127.0.0.1:8000"
TIMEOUT = 5

st.set_page_config(
    page_title="Pro To-Do",
    page_icon="✅",
    layout="centered"
)

# =======================
# LOAD CUSTOM CSS
# =======================
def load_css(path: str):
    try:
        with open(path) as f:
            st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        st.warning("CSS file not found")

load_css("style.css")

# =======================
# API FUNCTIONS
# =======================
def api_request(method: str, endpoint: str, payload=None):
    try:
        response = requests.request(
            method,
            f"{API_URL}{endpoint}",
            json=payload,
            timeout=TIMEOUT
        )
        response.raise_for_status()
        return response.json() if response.content else True
    except requests.exceptions.ConnectionError:
        st.error("❌ Backend is not running. Start FastAPI backend first!")
    except requests.exceptions.Timeout:
        st.error("⏱ Backend took too long to respond!")
    except requests.HTTPError:
        st.error(f"API Error {response.status_code}: {response.text}")
    return None

def get_todos() -> List[Dict]:
    return api_request("GET", "/todos/") or []

def add_todo(title: str):
    return api_request("POST", "/todos/", {"title": title, "description": "", "completed": False})

def update_todo(todo_id: int, title: str = None, description: str = None, completed: bool = None):
    payload = {}
    if title is not None: payload["title"] = title
    if description is not None: payload["description"] = description
    if completed is not None: payload["completed"] = completed
    return api_request("PUT", f"/todos/{todo_id}", payload)

def delete_todo(todo_id: int):
    return api_request("DELETE", f"/todos/{todo_id}")

def bulk_delete(ids: List[int]):
    return api_request("POST", "/todos/delete", {"ids": ids})

# =======================
# STATE MANAGEMENT
# =======================
if "todos" not in st.session_state:
    with st.spinner("Loading tasks..."):
        st.session_state.todos = get_todos()

if "editing" not in st.session_state:
    st.session_state.editing = None

todos = st.session_state.todos

# =======================
# SIDEBAR
# =======================
with st.sidebar:
    st.header("➕ Add New Task")
    with st.form("add_form", clear_on_submit=True):
        title = st.text_input("", placeholder="Enter task title...")
        if st.form_submit_button("Add Task"):
            if title.strip():
                new_todo = add_todo(title.strip())
                if new_todo:
                    st.session_state.todos.append(new_todo)
                    st.rerun()
            else:
                st.warning("Title cannot be empty")

    if todos:
        st.divider()
        if st.button("🧹 Clear All Tasks", type="primary"):
            if bulk_delete([t["id"] for t in todos]):
                st.session_state.todos = []
                st.rerun()

# =======================
# TASK CARD COMPONENT
# =======================
def task_card(todo: Dict, prefix: str):
    st.markdown(f'<div class="task-card">', unsafe_allow_html=True)

    col1, col2, col3, col4 = st.columns([0.05, 0.6, 0.15, 0.15])

    # Checkbox
    with col1:
        checked = st.checkbox("", value=todo["completed"], key=f"{prefix}_check_{todo['id']}")

    # Title & Description
    with col2:
        title = todo["title"]
        description = todo.get("description")
        if todo["completed"]:
            st.markdown(f"<span class='completed-task'>{title}</span>", unsafe_allow_html=True)
        else:
            st.markdown(f"**{title}**")
        if description:
            st.caption(description)

    # Edit Button
    with col3:
        if st.button("✏️ Edit", key=f"{prefix}_edit_{todo['id']}"):
            st.session_state.editing = todo['id']

    # Delete Button
    with col4:
        if st.button("🗑️", key=f"{prefix}_del_{todo['id']}"):
            if delete_todo(todo["id"]):
                st.session_state.todos = [t for t in st.session_state.todos if t['id'] != todo['id']]
                if st.session_state.editing == todo['id']:
                    st.session_state.editing = None
                st.rerun()
                return

    # Editing Form
    if st.session_state.editing == todo['id']:
        with st.expander("Edit Task", expanded=True):
            with st.form(f"{prefix}_edit_form_{todo['id']}"):
                new_title = st.text_input("Title", value=todo['title'])
                new_description = st.text_area("Description", value=todo.get('description', ''))

                col1_form, col2_form = st.columns(2)
                with col1_form:
                    if st.form_submit_button("Save Changes"):
                        if new_title.strip():
                            if update_todo(todo['id'], new_title.strip(), new_description.strip()):
                                for t in st.session_state.todos:
                                    if t['id'] == todo['id']:
                                        t['title'] = new_title.strip()
                                        t['description'] = new_description.strip()
                                        break
                                st.session_state.editing = None
                                st.rerun()
                        else:
                            st.warning("Title cannot be empty")
                with col2_form:
                    if st.form_submit_button("Cancel"):
                        st.session_state.editing = None
                        st.rerun()

    # Update completion
    if checked != todo["completed"]:
        if update_todo(todo["id"], completed=checked):
            for t in st.session_state.todos:
                if t['id'] == todo['id']:
                    t['completed'] = checked
                    break
            st.rerun()

    st.markdown("</div>", unsafe_allow_html=True)

# =======================
# MAIN UI
# =======================
st.title("✅ Pro To-Do App")
st.caption("Organize your tasks efficiently and stay productive 💡")

pending = [t for t in todos if not t["completed"]]
completed = [t for t in todos if t["completed"]]

tab1, tab2, tab3 = st.tabs([f"📋 All ({len(todos)})", f"⏳ Pending ({len(pending)})", f"✔ Completed ({len(completed)})"])

with tab1:
    if not todos:
        st.info("No tasks yet. Add one from the sidebar 👈")
    for t in todos:
        task_card(t, prefix="all")

with tab2:
    if not pending:
        st.success("Nothing pending 🎉")
    for t in pending:
        task_card(t, prefix="pending")

with tab3:
    if not completed:
        st.info("No completed tasks yet")
    for t in completed:
        task_card(t, prefix="completed")

    if completed:
        st.divider()
        if st.button("🧹 Clear Completed"):
            completed_ids = [t["id"] for t in completed]
            if bulk_delete(completed_ids):
                st.session_state.todos = [t for t in st.session_state.todos if t['id'] not in completed_ids]
                st.rerun()

# =======================
# FOOTER
# =======================
st.markdown("---")
st.markdown("<center style='color:gray'>Built by <b>Mubashir Khan</b> • Streamlit x FastAPI</center>", unsafe_allow_html=True)
