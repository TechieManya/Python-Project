"""
File management utilities for the Interior Design Project
"""

import json
import csv
import os
from datetime import datetime
from .constants import (
    DATA_DIR, REPORTS_DIR, OUTPUTS_DIR,
    SAMPLE_ROOMS_FILE, MATERIAL_COSTS_FILE,
    COLOR_PALETTES_FILE, HISTORY_LOG_FILE
)


def ensure_directories():
    """
    Ensure all required directories exist
    """
    directories = [DATA_DIR, REPORTS_DIR, OUTPUTS_DIR]
    for directory in directories:
        if not os.path.exists(directory):
            os.makedirs(directory)
            print(f"Created directory: {directory}")


def load_json_file(filepath):
    """
    Load data from a JSON file
    
    Args:
        filepath: Path to the JSON file
    
    Returns:
        dict or list: Loaded data, or None if error
    """
    try:
        with open(filepath, 'r') as file:
            data = json.load(file)
        return data
    except FileNotFoundError:
        print(f"Warning: File not found - {filepath}")
        return None
    except json.JSONDecodeError:
        print(f"Error: Invalid JSON format in {filepath}")
        return None
    except Exception as e:
        print(f"Error loading {filepath}: {str(e)}")
        return None


def save_json_file(filepath, data, indent=2):
    """
    Save data to a JSON file
    
    Args:
        filepath: Path to save the JSON file
        data: Data to save (dict or list)
        indent: Indentation level for pretty printing
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        ensure_directories()
        with open(filepath, 'w') as file:
            json.dump(data, file, indent=indent)
        return True
    except Exception as e:
        print(f"Error saving {filepath}: {str(e)}")
        return False


def load_csv_file(filepath):
    """
    Load data from a CSV file
    
    Args:
        filepath: Path to the CSV file
    
    Returns:
        list: List of dictionaries representing rows, or None if error
    """
    try:
        with open(filepath, 'r', newline='') as file:
            reader = csv.DictReader(file)
            data = list(reader)
        return data
    except FileNotFoundError:
        print(f"Warning: File not found - {filepath}")
        return None
    except Exception as e:
        print(f"Error loading {filepath}: {str(e)}")
        return None


def save_csv_file(filepath, data, fieldnames):
    """
    Save data to a CSV file
    
    Args:
        filepath: Path to save the CSV file
        data: List of dictionaries to save
        fieldnames: List of field names for the CSV header
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        ensure_directories()
        with open(filepath, 'w', newline='') as file:
            writer = csv.DictWriter(file, fieldnames=fieldnames)
            writer.writeheader()
            writer.writerows(data)
        return True
    except Exception as e:
        print(f"Error saving {filepath}: {str(e)}")
        return False


def append_to_log(message, log_file=HISTORY_LOG_FILE):
    """
    Append a message to the history log file
    
    Args:
        message: Message to log
        log_file: Path to the log file
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        ensure_directories()
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        log_entry = f"[{timestamp}] {message}\n"
        
        with open(log_file, 'a') as file:
            file.write(log_entry)
        return True
    except Exception as e:
        print(f"Error writing to log: {str(e)}")
        return False


def read_log(log_file=HISTORY_LOG_FILE, num_lines=50):
    """
    Read the last N lines from the log file
    
    Args:
        log_file: Path to the log file
        num_lines: Number of lines to read from the end
    
    Returns:
        list: List of log entries
    """
    try:
        with open(log_file, 'r') as file:
            lines = file.readlines()
        return lines[-num_lines:] if len(lines) > num_lines else lines
    except FileNotFoundError:
        return []
    except Exception as e:
        print(f"Error reading log: {str(e)}")
        return []


def save_report(filename, content, output_dir=OUTPUTS_DIR):
    """
    Save a text report to the outputs directory
    
    Args:
        filename: Name of the output file
        content: Content to write to the file
        output_dir: Directory to save the file
    
    Returns:
        bool: True if successful, False otherwise
    """
    try:
        ensure_directories()
        filepath = os.path.join(output_dir, filename)
        with open(filepath, 'w') as file:
            file.write(content)
        print(f"Report saved: {filepath}")
        return True
    except Exception as e:
        print(f"Error saving report: {str(e)}")
        return False


def load_sample_rooms():
    """
    Load sample room configurations
    
    Returns:
        dict: Sample room data
    """
    data = load_json_file(SAMPLE_ROOMS_FILE)
    if data is None:
        # Return default sample if file doesn't exist
        return {
            "living_room": {
                "length": 20.0,
                "width": 15.0,
                "height": 9.0,
                "type": "living_room"
            },
            "bedroom": {
                "length": 14.0,
                "width": 12.0,
                "height": 8.0,
                "type": "bedroom"
            }
        }
    return data


def load_material_costs():
    """
    Load material cost database
    
    Returns:
        list: Material cost data
    """
    data = load_csv_file(MATERIAL_COSTS_FILE)
    if data is None:
        # Return default costs if file doesn't exist
        return [
            {"material": "hardwood", "cost_per_sqft": "8.00", "category": "flooring"},
            {"material": "tile", "cost_per_sqft": "6.00", "category": "flooring"},
            {"material": "carpet", "cost_per_sqft": "3.50", "category": "flooring"},
            {"material": "paint", "cost_per_sqft": "0.50", "category": "wall_finish"}
        ]
    return data


def load_color_palettes():
    """
    Load color palette configurations
    
    Returns:
        dict: Color palette data
    """
    data = load_json_file(COLOR_PALETTES_FILE)
    if data is None:
        # Return default palettes if file doesn't exist
        return {
            "modern": {
                "primary": "#2C3E50",
                "secondary": "#ECF0F1",
                "accent": "#3498DB"
            },
            "traditional": {
                "primary": "#8B4513",
                "secondary": "#F5DEB3",
                "accent": "#CD853F"
            }
        }
    return data


def export_room_data(room, filename=None):
    """
    Export room data to JSON file
    
    Args:
        room: Room object to export
        filename: Optional custom filename
    
    Returns:
        bool: True if successful
    """
    if filename is None:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"room_export_{timestamp}.json"
    
    filepath = os.path.join(OUTPUTS_DIR, filename)
    return save_json_file(filepath, room.to_dict())


def file_exists(filepath):
    """
    Check if a file exists
    
    Args:
        filepath: Path to check
    
    Returns:
        bool: True if file exists
    """
    return os.path.exists(filepath)


def get_file_size(filepath):
    """
    Get file size in bytes
    
    Args:
        filepath: Path to the file
    
    Returns:
        int: File size in bytes, or -1 if error
    """
    try:
        return os.path.getsize(filepath)
    except Exception:
        return -1


def list_output_files():
    """
    List all files in the outputs directory
    
    Returns:
        list: List of filenames
    """
    try:
        ensure_directories()
        return [f for f in os.listdir(OUTPUTS_DIR) if os.path.isfile(os.path.join(OUTPUTS_DIR, f))]
    except Exception as e:
        print(f"Error listing output files: {str(e)}")
        return []


def clear_output_directory():
    """
    Clear all files in the outputs directory
    
    Returns:
        int: Number of files deleted
    """
    try:
        files = list_output_files()
        count = 0
        for filename in files:
            filepath = os.path.join(OUTPUTS_DIR, filename)
            os.remove(filepath)
            count += 1
        return count
    except Exception as e:
        print(f"Error clearing output directory: {str(e)}")
        return 0