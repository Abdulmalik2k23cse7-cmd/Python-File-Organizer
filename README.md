# Python File Organizer

A simple file-management tool built with **Python** and **Streamlit**. It scans a selected folder, previews a sorting plan, and moves files into folders based on their extensions.

## Features

- Organizes images, documents, audio, videos, archives, code, and other files.
- Shows a preview before making changes.
- Creates category folders automatically.
- Avoids overwriting duplicate filenames by adding a numbered suffix.
- Optional creation of empty category folders.
- Handles common path and permission errors.
- Runs locally; files are not uploaded to a server by the app.

## Tech stack

- Python 3.9+
- Streamlit
- pathlib and shutil (Python standard library)

## Setup

1. Clone or download this repository.
2. Open a terminal in the project folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

5. Enter a folder path, review the preview, then confirm to organize.

## Supported categories

| Category | Example extensions |
|---|---|
| Images | png, jpg, jpeg, gif, bmp, svg, webp |
| Documents | pdf, docx, txt, pptx, xlsx, csv |
| Audio | mp3, wav, aac, flac, m4a |
| Videos | mp4, mov, avi, mkv, webm |
| Archives | zip, rar, 7z, tar, gz |
| Code | py, js, ts, html, css, java, cpp, json |
| Others | Any extension not listed above |

## Important

This program moves files in the selected folder. Start with a test folder and back up important data before using it on valuable files. The app only organizes files directly inside the selected folder; nested folder scanning is shown as an optional setting for future extension.

## Project structure

```text
Python-File-Organizer/
├── app.py
├── README.md
├── requirements.txt
└── .gitignore
```

## License

This project is provided for learning and portfolio demonstration.
