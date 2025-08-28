File Lister & Renamer
A simple Python script to list files in a folder and rename them with a custom prefix.

Features
Lists all files in a specified folder.
Renames files using a consistent prefix and numbered format.
Supports dry-run mode to preview changes without renaming files.

Requirements
Python 3.x

Usage
Place your files in a folder, e.g., ./images/.
Preview changes (dry-run):
python list_and_rename.py --folder ./images --prefix rock --dry-run


Rename files:
python list_and_rename.py --folder ./images --prefix rock

Example
Before renaming:
img1.jpg
img2.jpg
img3.png


After renaming with prefix rock:
rock_001.jpg
rock_002.jpg
rock_003.png

Notes
Keeps original file extensions (.jpg, .png, etc.).
Numbering is 3 digits: 001, 002, 003…