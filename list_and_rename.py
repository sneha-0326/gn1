#!/usr/bin/env python3
"""
list_and_rename.py
Simple Python script to list files in a folder and rename them with a prefix.

Usage:
Dry run (preview changes):
python list_and_rename.py --folder ./images --prefix rock --dry-run

Rename files:
python list_and_rename.py --folder ./images --prefix rock
"""

import os
import argparse

def list_files(folder):
    """Return a list of files in the given folder."""
    return [f for f in os.listdir(folder) if os.path.isfile(os.path.join(folder, f))]

def rename_files(folder, prefix, dry_run=False):
    """Rename all files in folder with the given prefix."""
    files = list_files(folder)
    for i, fname in enumerate(files, start=1):
        ext = os.path.splitext(fname)[1]  # keep original extension
        new_name = f"{prefix}_{i:03d}{ext}"
        src = os.path.join(folder, fname)
        dst = os.path.join(folder, new_name)
        if dry_run:
            print(f"[DRY] {src} -> {dst}")
        else:
            os.rename(src, dst)
            print(f"Renamed: {src} -> {dst}")
    print(f"Processed {len(files)} files.")

def main():
    parser = argparse.ArgumentParser(description="List and rename files with a prefix.")
    parser.add_argument("--folder", required=True, help="Folder containing files")
    parser.add_argument("--prefix", required=True, help="Prefix for new filenames")
    parser.add_argument("--dry-run", action="store_true", help="Show what will be done without renaming")
    args = parser.parse_args()
    rename_files(args.folder, args.prefix, args.dry_run)

if __name__ == "__main__":
    main()
