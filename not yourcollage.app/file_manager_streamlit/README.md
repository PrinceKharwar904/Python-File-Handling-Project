# FileFlow — Streamlit File Manager

A polished CRUD-style file handling app built with Python and Streamlit.

## Features
- Create files with optional initial content
- Read and preview text files
- Download files
- Append or overwrite content
- Rename files
- Delete files with a confirmation step
- Search and browse files
- Dashboard metrics for file count and workspace size
- Basic filename validation to keep operations inside the app's workspace

## Run locally

```bash
# 1. Create and activate a virtual environment (recommended)
python -m venv .venv

# Windows
.venv\\Scripts\\activate

# macOS / Linux
source .venv/bin/activate

# 2. Install dependencies
pip install -r requirements.txt

# 3. Start the app
streamlit run app.py
```

The app stores managed files in the `workspace_files/` folder next to `app.py`.

## Project structure

```text
file_manager_streamlit/
├── app.py
├── requirements.txt
├── README.md
└── workspace_files/
```

## LinkedIn post idea

Built **FileFlow**, a file management dashboard using Python and Streamlit.

It supports the core file operations:
- Create
- Read
- Update (append, overwrite, rename)
- Delete

I also added a searchable file explorer, file previews, download support, workspace metrics, and a custom dark UI.

**Tech stack:** Python · pathlib · Streamlit · Custom CSS

#Python #Streamlit #BuildInPublic #100DaysOfCode #Projects
