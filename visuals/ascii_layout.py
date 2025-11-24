"""
ASCII layout generation utilities for the Interior Design Project
"""

import numpy as np
from utils.constants import (
    ASCII_SCALE,
    WALL_CHAR,
    FLOOR_CHAR,
    DOOR_CHAR,
    WINDOW_CHAR,
    FURNITURE_CHAR,
    OUTPUTS_DIR
)
import os


def generate_ascii_room(room, show_dimensions=True):
    """
    Generate a basic ASCII representation of an empty room
    
    Args:
        room: Room object
        show_dimensions (bool): Whether to show dimension labels
    
    Returns:
        str: ASCII room layout
    """
    rows = int(room.width * ASCII_SCALE)
    cols = int(room.length * ASCII_SCALE)
    
    # Create grid
    grid = np.full((rows, cols), FLOOR_CHAR, dtype=str)
    
    # Add walls
    grid[0, :] = WALL_CHAR  # Top wall
    grid[-1, :] = WALL_CHAR  # Bottom wall
    grid[:, 0] = WALL_CHAR  # Left wall
    grid[:, -1] = WALL_CHAR  # Right wall
    
    # Build output
    lines = []
    lines.append(f"\n{'='*60}")
    lines.append(f"  {room.name} - {room.room_type.replace('_', ' ').title()}")
    lines.append(f"{'='*60}")
    
    if show_dimensions:
        lines.append(f"  Dimensions: {room.length}' (L) × {room.width}' (W) × {room.height}' (H)")
        lines.append(f"  Floor Area: {room.get_floor_area():.1f} sq ft")
        lines.append(f"  Volume: {room.get_volume():.1f} cu ft")
    
    lines.append(f"\n  Scale: {ASCII_SCALE} characters = 1 foot")
    lines.append(f"  Legend: {WALL_CHAR}=Wall  {FLOOR_CHAR}=Floor")
    lines.append("")
    
    # Add grid with padding
    for row in grid:
        lines.append("  " + ''.join(row))
    
    lines.append("")
    return '\n'.join(lines)


def draw_furniture_layout(room, furniture_list, doors=None, windows=None):
    """
    Draw a complete room layout with furniture, doors, and windows
    
    Args:
        room: Room object
        furniture_list (list): List of tuples (name, length, width, x, y)
        doors (list): List of door dicts with 'wall', 'position', 'width'
        windows (list): List of window dicts with 'wall', 'position', 'width'
    
    Returns:
        str: ASCII layout with furniture
    """
    rows = int(room.width * ASCII_SCALE)
    cols = int(room.length * ASCII_SCALE)
    
    # Create grid
    grid = np.full((rows, cols), FLOOR_CHAR, dtype=str)
    
    # Add walls
    grid[0, :] = WALL_CHAR
    grid[-1, :] = WALL_CHAR
    grid[:, 0] = WALL_CHAR
    grid[:, -1] = WALL_CHAR
    
    # Add doors
    if doors:
        for door in doors:
            _place_opening(grid, door, DOOR_CHAR, rows, cols)
    
    # Add windows
    if windows:
        for window in windows:
            _place_opening(grid, window, WINDOW_CHAR, rows, cols)
    
    # Add furniture
    furniture_labels = []
    for i, item in enumerate(furniture_list, 1):
        if len(item) >= 5:
            name, length, width, x, y = item[:5]
            
            # Convert to grid coordinates
            x1 = int(x * ASCII_SCALE)
            y1 = int(y * ASCII_SCALE)
            x2 = int((x + length) * ASCII_SCALE)
            y2 = int((y + width) * ASCII_SCALE)
            
            # Ensure within bounds
            x1 = max(1, min(x1, cols - 1))
            x2 = max(1, min(x2, cols - 1))
            y1 = max(1, min(y1, rows - 1))
            y2 = max(1, min(y2, rows - 1))
            
            # Place furniture with number
            label = str(i)
            for y in range(y1, y2):
                for x in range(x1, x2):
                    if 0 <= y < rows and 0 <= x < cols:
                        grid[y, x] = label if (y == y1 or x == x1) else FURNITURE_CHAR
            
            furniture_labels.append(f"  [{i}] {name} ({length}' × {width}') at ({x:.1f}, {y:.1f})")
    
    # Build output
    lines = []
    lines.append(f"\n{'='*60}")
    lines.append(f"  {room.name} - Floor Plan with Furniture")
    lines.append(f"{'='*60}")
    lines.append(f"  Dimensions: {room.length}' × {room.width}' × {room.height}'")
    lines.append(f"  Floor Area: {room.get_floor_area():.1f} sq ft")
    lines.append(f"\n  Legend:")
    lines.append(f"    {WALL_CHAR} = Wall")
    lines.append(f"    {FLOOR_CHAR} = Floor")
    lines.append(f"    {DOOR_CHAR} = Door")
    lines.append(f"    {WINDOW_CHAR} = Window")
    lines.append(f"    {FURNITURE_CHAR}/[1-9] = Furniture")
    lines.append("")
    
    # Add grid
    for row in grid:
        lines.append("  " + ''.join(row))
    
    # Add furniture list
    if furniture_labels:
        lines.append("\n  Furniture Items:")
        lines.extend(furniture_labels)
    
    lines.append("")
    return '\n'.join(lines)


def _place_opening(grid, opening, char, rows, cols):
    """
    Helper function to place doors/windows on grid
    
    Args:
        grid: Numpy array grid
        opening (dict): Opening with 'wall', 'position', 'width'
        char (str): Character to use
        rows (int): Grid rows
        cols (int): Grid columns
    """
    wall = opening['wall']
    position = int(opening['position'] * ASCII_SCALE)
    width = int(opening['width'] * ASCII_SCALE)
    
    half_width = width // 2
    
    if wall == 'north':
        start = max(0, position - half_width)
        end = min(cols, position + half_width)
        grid[0, start:end] = char
    elif wall == 'south':
        start = max(0, position - half_width)
        end = min(cols, position + half_width)
        grid[-1, start:end] = char
    elif wall == 'east':
        start = max(0, position - half_width)
        end = min(rows, position + half_width)
        grid[start:end, -1] = char
    elif wall == 'west':
        start = max(0, position - half_width)
        end = min(rows, position + half_width)
        grid[start:end, 0] = char


def create_floor_plan(room, layout_engine=None, save=True):
    """
    Create a complete floor plan from room and layout engine
    
    Args:
        room: Room object
        layout_engine: LayoutEngine object (optional)
        save (bool): Whether to save to file
    
    Returns:
        str: Floor plan text
    """
    if layout_engine:
        # Use layout engine's ASCII output
        output = layout_engine.get_ascii_layout()
    else:
        # Generate basic room layout
        output = generate_ascii_room(room)
    
    if save:
        filepath = os.path.join(OUTPUTS_DIR, 'layout_preview.txt')
        with open(filepath, 'w') as f:
            f.write(output)
        print(f"Floor plan saved: {filepath}")
    
    return output


def draw_room_with_measurements(room):
    """
    Draw room with measurement annotations
    
    Args:
        room: Room object
    
    Returns:
        str: ASCII room with measurements
    """
    rows = int(room.width * ASCII_SCALE)
    cols = int(room.length * ASCII_SCALE)
    
    # Create grid
    grid = np.full((rows, cols), FLOOR_CHAR, dtype=str)
    
    # Add walls
    grid[0, :] = WALL_CHAR
    grid[-1, :] = WALL_CHAR
    grid[:, 0] = WALL_CHAR
    grid[:, -1] = WALL_CHAR
    
    lines = []
    lines.append(f"\n{'='*60}")
    lines.append(f"  {room.name} - Detailed Measurements")
    lines.append(f"{'='*60}")
    
    # Top measurement
    length_label = f"<-- {room.length}' -->"
    padding = (cols - len(length_label)) // 2
    lines.append("  " + " " * padding + length_label)
    
    # Add grid with side measurements
    for i, row in enumerate(grid):
        if i == 0:
            lines.append("  " + ''.join(row) + "  ^")
        elif i == rows - 1:
            lines.append("  " + ''.join(row) + "  v")
        elif i == rows // 2:
            lines.append("  " + ''.join(row) + f"  {room.width}'")
        else:
            lines.append("  " + ''.join(row) + "  |")
    
    # Additional measurements
    lines.append(f"\n  Measurements:")
    lines.append(f"    Length: {room.length} feet")
    lines.append(f"    Width: {room.width} feet")
    lines.append(f"    Height: {room.height} feet")
    lines.append(f"    Perimeter: {room.get_perimeter():.1f} feet")
    lines.append(f"    Floor Area: {room.get_floor_area():.1f} sq ft")
    lines.append(f"    Wall Area: {room.get_wall_area():.1f} sq ft")
    lines.append(f"    Ceiling Area: {room.get_ceiling_area():.1f} sq ft")
    lines.append(f"    Volume: {room.get_volume():.1f} cu ft")
    lines.append("")
    
    return '\n'.join(lines)


def draw_grid_overlay(room, grid_size=5):
    """
    Draw room with grid overlay for planning
    
    Args:
        room: Room object
        grid_size (int): Grid spacing in feet
    
    Returns:
        str: ASCII room with grid
    """
    rows = int(room.width * ASCII_SCALE)
    cols = int(room.length * ASCII_SCALE)
    
    # Create grid
    grid = np.full((rows, cols), FLOOR_CHAR, dtype=str)
    
    # Add walls
    grid[0, :] = WALL_CHAR
    grid[-1, :] = WALL_CHAR
    grid[:, 0] = WALL_CHAR
    grid[:, -1] = WALL_CHAR
    
    # Add grid lines
    grid_spacing = grid_size * ASCII_SCALE
    
    # Vertical grid lines
    for col in range(grid_spacing, cols, grid_spacing):
        for row in range(1, rows - 1):
            if grid[row, col] == FLOOR_CHAR:
                grid[row, col] = '|'
    
    # Horizontal grid lines
    for row in range(grid_spacing, rows, grid_spacing):
        for col in range(1, cols - 1):
            if grid[row, col] == FLOOR_CHAR:
                grid[row, col] = '-'
            elif grid[row, col] == '|':
                grid[row, col] = '+'
    
    lines = []
    lines.append(f"\n{'='*60}")
    lines.append(f"  {room.name} - Planning Grid")
    lines.append(f"{'='*60}")
    lines.append(f"  Grid spacing: {grid_size} feet")
    lines.append(f"  Legend: {WALL_CHAR}=Wall  {FLOOR_CHAR}=Floor  + - | = Grid lines")
    lines.append("")
    
    for row in grid:
        lines.append("  " + ''.join(row))
    
    lines.append("")
    return '\n'.join(lines)


def create_comparison_layout(rooms_list):
    """
    Create side-by-side comparison of multiple rooms
    
    Args:
        rooms_list (list): List of Room objects
    
    Returns:
        str: Comparison layout
    """
    lines = []
    lines.append(f"\n{'='*80}")
    lines.append(f"  Room Comparison")
    lines.append(f"{'='*80}\n")
    
    for i, room in enumerate(rooms_list, 1):
        lines.append(f"  Room {i}: {room.name}")
        lines.append(f"  Type: {room.room_type.replace('_', ' ').title()}")
        lines.append(f"  Dimensions: {room.length}' × {room.width}' × {room.height}'")
        lines.append(f"  Floor Area: {room.get_floor_area():.1f} sq ft")
        lines.append(f"  Volume: {room.get_volume():.1f} cu ft")
        
        if room.flooring_type:
            lines.append(f"  Flooring: {room.flooring_type.replace('_', ' ').title()}")
        if room.design_style:
            lines.append(f"  Style: {room.design_style.replace('_', ' ').title()}")
        
        lines.append(f"  {'-'*40}")
    
    lines.append("")
    return '\n'.join(lines)


def generate_report_header(room):
    """
    Generate a formatted header for reports
    
    Args:
        room: Room object
    
    Returns:
        str: Formatted header
    """
    lines = []
    lines.append("\n" + "="*70)
    lines.append(f"{'INTERIOR DESIGN PROJECT REPORT':^70}")
    lines.append("="*70)
    lines.append(f"\nRoom Name: {room.name}")
    lines.append(f"Room Type: {room.room_type.replace('_', ' ').title()}")
    lines.append(f"Dimensions: {room.length}' (L) × {room.width}' (W) × {room.height}' (H)")
    lines.append(f"\nFloor Area: {room.get_floor_area():.1f} square feet")
    lines.append(f"Wall Area: {room.get_wall_area():.1f} square feet")
    lines.append(f"Ceiling Area: {room.get_ceiling_area():.1f} square feet")
    lines.append(f"Total Surface Area: {room.get_total_surface_area():.1f} square feet")
    lines.append(f"Room Volume: {room.get_volume():.1f} cubic feet")
    
    if room.design_style:
        lines.append(f"\nDesign Style: {room.design_style.replace('_', ' ').title()}")
    if room.flooring_type:
        lines.append(f"Flooring: {room.flooring_type.replace('_', ' ').title()}")
    if room.wall_finish:
        lines.append(f"Wall Finish: {room.wall_finish.replace('_', ' ').title()}")
    
    lines.append("\n" + "="*70 + "\n")
    
    return '\n'.join(lines)


def print_layout_to_console(layout_text):
    """
    Print layout to console with proper formatting
    
    Args:
        layout_text (str): The layout text to print
    """
    print(layout_text)


def save_layout_to_file(layout_text, filename='layout_preview.txt'):
    """
    Save layout to a text file
    
    Args:
        layout_text (str): The layout text
        filename (str): Output filename
    
    Returns:
        str: Path to saved file
    """
    filepath = os.path.join(OUTPUTS_DIR, filename)
    
    try:
        with open(filepath, 'w', encoding='utf-8') as f:
            f.write(layout_text)
        print(f"Layout saved to: {filepath}")
        return filepath
    except Exception as e:
        print(f"Error saving layout: {e}")
        return None