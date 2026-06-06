import os
import re
from datetime import datetime

def sanitize_filename(name):
    name = name.strip()
    name = re.sub(r'[\\/:*?"<>|]', '', name)
    name = name.replace(' ', '_')
    return name

def get_unique_filepath(folder, filename):
    base, ext = os.path.splitext(filename)
    filepath = os.path.join(folder, filename)
    
    if not os.path.exists(filepath):
        return filepath
    
    counter = 1
    while True:
        new_filename = f"{base}_{counter}{ext}"
        filepath = os.path.join(folder, new_filename)
        if not os.path.exists(filepath):
            return filepath
        counter += 1

def ensure_folder_exists(folder_path):
    if not os.path.exists(folder_path):
        os.makedirs(folder_path)

def format_date(date_obj, date_format):
    if date_format == "Month DD, YYYY":
        return date_obj.strftime("%B %d, %Y")
    elif date_format == "DD Month YYYY":
        return date_obj.strftime("%d %B %Y")
    elif date_format == "YYYY-MM-DD":
        return date_obj.strftime("%Y-%m-%d")
    else:
        return date_obj.strftime("%B %d, %Y")

def build_certificate_filename(intern_name, issue_date, ext):
    safe_name = sanitize_filename(intern_name)
    date_str = issue_date.strftime("%Y-%m-%d")
    return f"Certificate_{safe_name}_{date_str}{ext}"