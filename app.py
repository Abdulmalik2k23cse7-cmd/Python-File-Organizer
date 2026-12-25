from pathlib import Path
import shutil
import streamlit as st

st.set_page_config(page_title="File Organizer", page_icon="🗂️", layout="wide")

CATEGORIES = {
    "Images": {".png", ".jpg", ".jpeg", ".gif", ".bmp", ".svg", ".webp", ".tiff"},
    "Documents": {".pdf", ".doc", ".docx", ".txt", ".rtf", ".odt", ".ppt", ".pptx", ".xls", ".xlsx", ".csv"},
    "Audio": {".mp3", ".wav", ".aac", ".flac", ".ogg", ".m4a"},
    "Videos": {".mp4", ".mov", ".avi", ".mkv", ".wmv", ".webm"},
    "Archives": {".zip", ".rar", ".7z", ".tar", ".gz"},
    "Code": {".py", ".js", ".ts", ".html", ".css", ".java", ".cpp", ".c", ".json", ".ipynb"},
}

def category_for(path: Path) -> str:
    suffix = path.suffix.lower()
    for category, extensions in CATEGORIES.items():
        if suffix in extensions:
            return category
    return "Others"

def unique_destination(folder: Path, filename: str) -> Path:
    candidate = folder / filename
    if not candidate.exists():
        return candidate
    source = Path(filename)
    counter = 1
    while True:
        candidate = folder / f"{source.stem}_{counter}{source.suffix}"
        if not candidate.exists():
            return candidate
        counter += 1

st.title("🗂️ Python File Organizer")
st.write("Sort a folder into clean categories based on file type. Review the plan before moving anything.")

folder_text = st.text_input("Folder path", placeholder="Example: C:/Users/YourName/Downloads")
include_subfolders = st.checkbox("Include files inside subfolders", value=False)
keep_empty = st.checkbox("Keep empty category folders", value=False)

if folder_text.strip():
    root = Path(folder_text.strip()).expanduser()
    if not root.exists() or not root.is_dir():
        st.error("That folder does not exist. Check the path and try again.")
    else:
        try:
            iterator = root.rglob("*") if include_subfolders else root.iterdir()
            candidates = [p for p in iterator if p.is_file()]
            # Never re-organize files already inside one of our category folders.
            files = [p for p in candidates if p.parent == root or p.parent.name not in set(CATEGORIES) | {"Others"}]
            plans = [(p, category_for(p)) for p in files if p.parent == root]
            counts = {}
            for _, category in plans:
                counts[category] = counts.get(category, 0) + 1

            a, b, c = st.columns(3)
            a.metric("Files found", len(plans))
            b.metric("Categories", len(counts))
            c.metric("Folder", root.name or str(root))

            if plans:
                st.subheader("Organization preview")
                st.dataframe(
                    [{"File": p.name, "Current location": str(p.parent), "Destination category": category}
                     for p, category in plans],
                    use_container_width=True,
                    hide_index=True,
                )
                st.caption("Files are moved into category folders inside the selected folder. Existing names are preserved; conflicts receive a numbered suffix.")
                confirm = st.checkbox("I understand that this will move files on my computer.")
                if st.button("Organize files", type="primary", disabled=not confirm):
                    moved = 0
                    errors = []
                    for source, category in plans:
                        try:
                            destination_folder = root / category
                            destination_folder.mkdir(exist_ok=True)
                            destination = unique_destination(destination_folder, source.name)
                            shutil.move(str(source), str(destination))
                            moved += 1
                        except OSError as exc:
                            errors.append(f"{source.name}: {exc}")
                    st.success(f"Moved {moved} file(s) successfully.")
                    if errors:
                        st.warning("Some files could not be moved:\n" + "\n".join(errors))
                    st.info("Refresh the page to scan the folder again.")
            else:
                st.info("No files found directly in this folder to organize.")
                if keep_empty:
                    for category in list(CATEGORIES) + ["Others"]:
                        (root / category).mkdir(exist_ok=True)
                    st.success("Category folders created.")
        except PermissionError:
            st.error("Permission denied. Choose a folder you have access to.")
        except OSError as exc:
            st.error(f"Could not read this folder: {exc}")
else:
    st.info("Enter a folder path to preview the files before organizing them.")

with st.expander("How it works and safety notes"):
    st.markdown("""
    - Files are grouped into Images, Documents, Audio, Videos, Archives, Code, and Others.
    - The preview shows the files that will be moved before you confirm.
    - The app does not upload files or read their contents.
    - Test with a sample folder first and keep a backup of important files.
    - This app moves files; it does not permanently delete them.
    """)
