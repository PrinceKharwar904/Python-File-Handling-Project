
from pathlib import Path
from datetime import datetime
import streamlit as st

# ---------------- CONFIGURATION ----------------
APP_DIR = Path(__file__).parent
DATA_DIR = APP_DIR / "workspace_files"
DATA_DIR.mkdir(exist_ok=True)

st.set_page_config(
    page_title="FileFlow | File Manager",
    page_icon="📁",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------------- DESIGN / CSS ----------------
st.markdown("""
<style>
.stApp {
    background: #080f1e;
    color: #f4f7ff;
}

.block-container {
    padding-top: 2rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

.hero {
    background: linear-gradient(110deg, #1c315e, #07343d);
    border: 1px solid #31517b;
    border-radius: 22px;
    padding: 38px;
    margin-bottom: 25px;
}

.eyebrow {
    color: #62e5dc;
    font-size: 12px;
    font-weight: 800;
    letter-spacing: 3px;
    text-transform: uppercase;
}

.hero h1 {
    color: #ffffff;
    font-size: 42px;
    font-weight: 800;
    margin: 18px 0 8px 0;
}

.hero p {
    color: #c6d8f5;
    font-size: 16px;
}

.metric {
    background: #111e34;
    border: 1px solid #293d5c;
    border-radius: 16px;
    padding: 22px;
    min-height: 115px;
}

.metric-label {
    color: #9bb8e7;
    font-size: 12px;
    text-transform: uppercase;
    letter-spacing: 1px;
}

.metric-value {
    color: #ffffff;
    font-size: 30px;
    font-weight: 800;
    margin-top: 12px;
}

.section-heading {
    color: #ffffff;
    font-size: 23px;
    font-weight: 800;
    margin-top: 15px;
}

.section-subtitle {
    color: #a9bddc;
    font-size: 13px;
    margin-bottom: 15px;
}

.file-card {
    background: #14233b;
    border: 1px solid #2a405f;
    border-radius: 13px;
    padding: 16px;
    margin-bottom: 12px;
    color: #ffffff;
}

.file-meta {
    color: #a9c5ee;
    font-size: 12px;
    margin-top: 7px;
}

/* All buttons: readable white text */
div[data-testid="stButton"] button,
div[data-testid="stFormSubmitButton"] button {
    color: #ffffff !important;
    font-weight: 750 !important;
    border-radius: 11px !important;
    min-height: 46px !important;
    border: 1px solid #49658e !important;
    background: #1a2c49 !important;
}

div[data-testid="stButton"] button p,
div[data-testid="stFormSubmitButton"] button p {
    color: #ffffff !important;
    -webkit-text-fill-color: #ffffff !important;
}

/* Primary / selected button */
div[data-testid="stButton"] button[kind="primary"],
div[data-testid="stFormSubmitButton"] button[kind="primary"] {
    background: linear-gradient(90deg, #456fe0, #168da8) !important;
    border: 1px solid #62d8e0 !important;
}

/* Hover */
div[data-testid="stButton"] button:hover {
    border-color: #65d9e0 !important;
    background: #29466f !important;
    color: #ffffff !important;
}

/* Inputs */
.stTextInput input,
.stTextArea textarea {
    background: #101d32 !important;
    color: #ffffff !important;
    border: 1px solid #496080 !important;
    border-radius: 9px !important;
}

.stTextInput input::placeholder,
.stTextArea textarea::placeholder {
    color: #a5b7d3 !important;
    -webkit-text-fill-color: #a5b7d3 !important;
    opacity: 1 !important;
}

.stTextInput label,
.stTextArea label,
.stSelectbox label,
.stRadio label,
[data-testid="stWidgetLabel"] * {
    color: #eaf0ff !important;
}

[data-testid="stSidebar"] {
    background: #101a2d;
}

[data-testid="stSidebar"] * {
    color: #eaf0ff;
}

code {
    color: #d4e5ff !important;
}
</style>
""", unsafe_allow_html=True)


# ---------------- HELPER FUNCTIONS ----------------
def safe_path(filename):
    filename = filename.strip()

    if not filename:
        raise ValueError("Please enter a file name.")

    if Path(filename).name != filename or filename in {".", ".."}:
        raise ValueError("Please enter a valid file name only.")

    return DATA_DIR / filename


def list_files():
    return sorted(
        [p for p in DATA_DIR.iterdir() if p.is_file()],
        key=lambda p: p.stat().st_mtime,
        reverse=True
    )


def human_size(size):
    if size < 1024:
        return f"{size} B"
    elif size < 1024 ** 2:
        return f"{size / 1024:.1f} KB"
    else:
        return f"{size / (1024 ** 2):.1f} MB"


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## 📁 FileFlow")
    st.caption("YOUR PERSONAL FILE WORKSPACE")
    st.divider()

    st.markdown("### Workspace")
    st.write("Manage your files in one place.")
    st.caption("Files are stored locally in workspace_files/")

    st.divider()

    st.markdown("### Quick Guide")
    st.markdown("""
    - ➕ Create a new file
    - 📖 Read file contents
    - ✏️ Update existing files
    - 🗑️ Delete unwanted files
    """)

    st.divider()
    st.caption("Built with Python + Streamlit")


# ---------------- DASHBOARD DATA ----------------
files = list_files()

total_size = sum(p.stat().st_size for p in files)

text_files = sum(
    1 for p in files
    if p.suffix.lower() in {
        ".txt", ".md", ".csv", ".py", ".json", ".log"
    }
)

latest = (
    datetime.fromtimestamp(files[0].stat().st_mtime).strftime("%d %b")
    if files else "—"
)


# ---------------- HEADER ----------------
st.markdown("""
<div class="hero">
    <div class="eyebrow">Simple · Secure · Organized</div>
    <h1>Your files, under control.</h1>
    <p>A clean workspace to create, read, update and manage files — all in one place.</p>
</div>
""", unsafe_allow_html=True)


# ---------------- METRICS ----------------
m1, m2, m3, m4 = st.columns(4)

with m1:
    st.markdown(f"""
    <div class="metric">
        <div class="metric-label">Total Files</div>
        <div class="metric-value">{len(files)}</div>
    </div>
    """, unsafe_allow_html=True)

with m2:
    st.markdown(f"""
    <div class="metric">
        <div class="metric-label">Workspace Size</div>
        <div class="metric-value">{human_size(total_size)}</div>
    </div>
    """, unsafe_allow_html=True)

with m3:
    st.markdown(f"""
    <div class="metric">
        <div class="metric-label">Text Based Files</div>
        <div class="metric-value">{text_files}</div>
    </div>
    """, unsafe_allow_html=True)

with m4:
    st.markdown(f"""
    <div class="metric">
        <div class="metric-label">Latest Activity</div>
        <div class="metric-value">{latest}</div>
    </div>
    """, unsafe_allow_html=True)


st.write("")


# ---------------- MAIN LAYOUT ----------------
left, right = st.columns([1.55, 1], gap="large")


# ---------------- FILE ACTIONS ----------------
with left:

    st.markdown(
        '<div class="section-heading">Workspace Actions</div>'
        '<div class="section-subtitle">Choose an operation to manage your files.</div>',
        unsafe_allow_html=True
    )

    # Store selected action
    if "active_action" not in st.session_state:
        st.session_state.active_action = "Create"

    # Four separate action buttons
    b1, b2, b3, b4 = st.columns(4)

    actions = [
        ("Create", "➕ Create"),
        ("Read", "📖 Read"),
        ("Update", "✏️ Update"),
        ("Delete", "🗑️ Delete")
    ]

    for col, (action, label) in zip(
        [b1, b2, b3, b4], actions
    ):
        with col:
            if st.button(
                label,
                key=f"nav_{action}",
                type=(
                    "primary"
                    if st.session_state.active_action == action
                    else "secondary"
                ),
                use_container_width=True
            ):
                st.session_state.active_action = action
                st.rerun()

    st.write("")

    active = st.session_state.active_action

    # ---------------- CREATE ----------------
    if active == "Create":

        st.markdown("### ➕ Create a New File")

        with st.form("create_form", clear_on_submit=True):

            new_name = st.text_input(
                "File name",
                placeholder="e.g. notes.txt"
            )

            new_content = st.text_area(
                "Initial content",
                placeholder="Start writing something...",
                height=160
            )

            submit = st.form_submit_button(
                "Create File",
                type="primary",
                use_container_width=True
            )

        if submit:
            try:
                target = safe_path(new_name)

                if target.exists():
                    st.warning("A file with that name already exists.")
                else:
                    target.write_text(new_content, encoding="utf-8")
                    st.success(f"{target.name} created successfully!")
                    st.rerun()

            except Exception as e:
                st.error(f"Could not create file: {e}")

    # ---------------- READ ----------------
    elif active == "Read":

        st.markdown("### 📖 Read File Contents")

        if files:
            selected = st.selectbox(
                "Select a file",
                [p.name for p in files],
                key="read_select"
            )

            if st.button(
                "Open File",
                key="open_file",
                type="primary",
                use_container_width=True
            ):
                try:
                    content = safe_path(selected).read_text(
                        encoding="utf-8"
                    )
                    st.session_state.opened_file = selected
                    st.session_state.opened_content = content

                except UnicodeDecodeError:
                    st.error("This file cannot be previewed as UTF-8 text.")
                except Exception as e:
                    st.error(f"Could not read file: {e}")

            if st.session_state.get("opened_file") in [
                p.name for p in files
            ]:
                st.markdown(
                    f"**Preview: {st.session_state.opened_file}**"
                )

                st.text_area(
                    "File content",
                    value=st.session_state.get("opened_content", ""),
                    height=220,
                    disabled=True,
                    key="read_preview"
                )

                st.download_button(
                    "Download File",
                    data=safe_path(
                        st.session_state.opened_file
                    ).read_bytes(),
                    file_name=st.session_state.opened_file,
                    use_container_width=True
                )

        else:
            st.info("No files available. Create a file first.")

    # ---------------- UPDATE ----------------
    elif active == "Update":

        st.markdown("### ✏️ Update Existing File")

        if files:
            selected = st.selectbox(
                "Choose a file",
                [p.name for p in files],
                key="update_select"
            )

            mode = st.radio(
                "Choose update type",
                [
                    "Append Content",
                    "Overwrite Content",
                    "Rename File"
                ],
                horizontal=True
            )

            if mode in ["Append Content", "Overwrite Content"]:

                content = st.text_area(
                    "Enter content",
                    placeholder="Write your content here...",
                    height=150,
                    key="update_content"
                )

                if st.button(
                    "Save Changes",
                    type="primary",
                    use_container_width=True
                ):
                    try:
                        target = safe_path(selected)

                        if mode == "Append Content":
                            with target.open("a", encoding="utf-8") as f:
                                if target.stat().st_size:
                                    f.write("\n")
                                f.write(content)

                            st.success("Content appended successfully!")

                        else:
                            target.write_text(content, encoding="utf-8")
                            st.success("File content updated successfully!")

                        st.rerun()

                    except Exception as e:
                        st.error(f"Could not update file: {e}")

            else:
                new_name = st.text_input(
                    "New file name",
                    placeholder="e.g. updated_notes.txt"
                )

                if st.button(
                    "Rename File",
                    type="primary",
                    use_container_width=True
                ):
                    try:
                        source = safe_path(selected)
                        destination = safe_path(new_name)

                        if destination.exists():
                            st.warning("A file with this name already exists.")
                        else:
                            source.rename(destination)
                            st.success("File renamed successfully!")
                            st.rerun()

                    except Exception as e:
                        st.error(f"Could not rename file: {e}")

        else:
            st.info("No files available to update.")

    # ---------------- DELETE ----------------
    elif active == "Delete":

        st.markdown("### 🗑️ Delete a File")

        if files:
            selected = st.selectbox(
                "Select a file to delete",
                [p.name for p in files],
                key="delete_select"
            )

            confirm = st.checkbox(
                f"I confirm that {selected} should be deleted permanently."
            )

            if st.button(
                "Delete Permanently",
                type="primary",
                disabled=not confirm,
                use_container_width=True
            ):
                try:
                    safe_path(selected).unlink()

                    st.session_state.pop("opened_file", None)
                    st.session_state.pop("opened_content", None)

                    st.success("File deleted successfully!")
                    st.rerun()

                except Exception as e:
                    st.error(f"Could not delete file: {e}")

        else:
            st.info("No files available to delete.")


# ---------------- FILE EXPLORER ----------------
with right:

    st.markdown(
        '<div class="section-heading">File Explorer</div>'
        '<div class="section-subtitle">Your latest files at a glance.</div>',
        unsafe_allow_html=True
    )

    search = st.text_input(
        "Search files",
        placeholder="Search by file name..."
    )

    filtered = [
        p for p in files
        if search.lower() in p.name.lower()
    ]

    if filtered:
        for p in filtered:

            modified = datetime.fromtimestamp(
                p.stat().st_mtime
            ).strftime("%d %b %Y · %I:%M %p")

            size = human_size(p.stat().st_size)

            suffix = p.suffix.lower()

            glyph = (
                "📝" if suffix in {".txt", ".md", ".log"}
                else "🐍" if suffix == ".py"
                else "📊" if suffix in {".csv", ".xlsx"}
                else "📄"
            )

            st.markdown(f"""
            <div class="file-card">
                <b>{glyph} &nbsp; {p.name}</b>
                <div class="file-meta">{size} · {modified}</div>
            </div>
            """, unsafe_allow_html=True)

    else:
        st.info("No matching files found.")

    st.divider()

    st.markdown("**📂 Workspace Location**")
    st.code(str(DATA_DIR), language=None)

    st.caption(
        "Tip: Use extensions such as .txt, .py or .csv "
        "to organize your files."
    )


# ---------------- FOOTER ----------------
st.divider()

st.markdown("""
<div style="text-align:center; color:#91a6c8; font-size:12px;">
    FILEFLOW · PYTHON FILE MANAGEMENT PROJECT · MADE WITH STREAMLIT
</div>
""", unsafe_allow_html=True)
