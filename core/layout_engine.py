"""
Layout generation and optimization engine for the Interior Design Project
"""

import numpy as np
from utils.constants import ASCII_SCALE, WALL_CHAR, FLOOR_CHAR, DOOR_CHAR, WINDOW_CHAR, FURNITURE_CHAR


class FurnitureItem:
    """Represents a furniture item with dimensions and position"""
    
    def __init__(self, name, length, width, x=0, y=0):
        """
        Initialize furniture item
        
        Args:
            name (str): Name of furniture
            length (float): Length in feet
            width (float): Width in feet
            x (float): X position in room
            y (float): Y position in room
        """
        self.name = name
        self.length = length
        self.width = width
        self.x = x
        self.y = y
    
    def get_bounds(self):
        """Get bounding box coordinates"""
        return {
            'x1': self.x,
            'y1': self.y,
            'x2': self.x + self.length,
            'y2': self.y + self.width
        }
    
    def overlaps(self, other):
        """Check if this furniture overlaps with another"""
        b1 = self.get_bounds()
        b2 = other.get_bounds()
        
        return not (b1['x2'] <= b2['x1'] or 
                   b1['x1'] >= b2['x2'] or
                   b1['y2'] <= b2['y1'] or
                   b1['y1'] >= b2['y2'])
    
    def is_within_room(self, room_length, room_width):
        """Check if furniture is within room bounds"""
        bounds = self.get_bounds()
        return (bounds['x1'] >= 0 and bounds['x2'] <= room_length and
                bounds['y1'] >= 0 and bounds['y2'] <= room_width)


class LayoutEngine:
    """Engine for generating and optimizing room layouts"""
    
    def __init__(self, room):
        """
        Initialize layout engine with a room
        
        Args:
            room: Room object
        """
        self.room = room
        self.furniture_items = []
        self.doors = []
        self.windows = []
        self.layout_grid = None
        self._initialize_grid()
    
    def _initialize_grid(self):
        """Initialize 2D grid representation of the room"""
        rows = int(self.room.width * ASCII_SCALE)
        cols = int(self.room.length * ASCII_SCALE)
        self.layout_grid = np.full((rows, cols), FLOOR_CHAR, dtype=str)
    
    def add_furniture(self, name, length, width, x=None, y=None):
        """
        Add furniture to the layout
        
        Args:
            name (str): Furniture name
            length (float): Length in feet
            width (float): Width in feet
            x (float): X position (auto if None)
            y (float): Y position (auto if None)
        
        Returns:
            bool: True if successfully added
        """
        # Auto-position if not specified
        if x is None or y is None:
            x, y = self._find_best_position(length, width)
            if x is None:
                print(f"Could not find space for {name}")
                return False
        
        furniture = FurnitureItem(name, length, width, x, y)
        
        # Check if valid placement
        if not furniture.is_within_room(self.room.length, self.room.width):
            print(f"{name} doesn't fit within room bounds")
            return False
        
        # Check for overlaps
        for existing in self.furniture_items:
            if furniture.overlaps(existing):
                print(f"{name} overlaps with {existing.name}")
                return False
        
        self.furniture_items.append(furniture)
        self._update_grid()
        return True
    
    def _find_best_position(self, length, width, clearance=2.0):
        """
        Find best position for furniture using grid search
        
        Args:
            length (float): Furniture length
            width (float): Furniture width
            clearance (float): Minimum clearance from walls/furniture
        
        Returns:
            tuple: (x, y) position or (None, None) if not found
        """
        # Try positions starting from walls
        positions = []
        
        # Along walls
        # Left wall
        positions.append((clearance, clearance))
        positions.append((clearance, self.room.width - width - clearance))
        
        # Right wall
        positions.append((self.room.length - length - clearance, clearance))
        positions.append((self.room.length - length - clearance, 
                         self.room.width - width - clearance))
        
        # Center positions
        positions.append((self.room.length / 2 - length / 2, 
                         self.room.width / 2 - width / 2))
        
        # Try each position
        for x, y in positions:
            test_item = FurnitureItem("test", length, width, x, y)
            
            if not test_item.is_within_room(self.room.length, self.room.width):
                continue
            
            valid = True
            for existing in self.furniture_items:
                if test_item.overlaps(existing):
                    valid = False
                    break
            
            if valid:
                return x, y
        
        return None, None
    
    def add_door(self, wall, position, width=3.0):
        """
        Add a door to the layout
        
        Args:
            wall (str): Which wall ('north', 'south', 'east', 'west')
            position (float): Position along the wall
            width (float): Door width
        """
        self.doors.append({
            'wall': wall,
            'position': position,
            'width': width
        })
        self._update_grid()
    
    def add_window(self, wall, position, width=4.0):
        """
        Add a window to the layout
        
        Args:
            wall (str): Which wall ('north', 'south', 'east', 'west')
            position (float): Position along the wall
            width (float): Window width
        """
        self.windows.append({
            'wall': wall,
            'position': position,
            'width': width
        })
        self._update_grid()
    
    def _update_grid(self):
        """Update the grid with current furniture, doors, and windows"""
        # Reset grid
        self._initialize_grid()
        
        rows, cols = self.layout_grid.shape
        
        # Add walls
        self.layout_grid[0, :] = WALL_CHAR  # North wall
        self.layout_grid[-1, :] = WALL_CHAR  # South wall
        self.layout_grid[:, 0] = WALL_CHAR  # West wall
        self.layout_grid[:, -1] = WALL_CHAR  # East wall
        
        # Add doors
        for door in self.doors:
            self._place_opening(door, DOOR_CHAR)
        
        # Add windows
        for window in self.windows:
            self._place_opening(window, WINDOW_CHAR)
        
        # Add furniture
        for furniture in self.furniture_items:
            x1 = int(furniture.x * ASCII_SCALE)
            y1 = int(furniture.y * ASCII_SCALE)
            x2 = int((furniture.x + furniture.length) * ASCII_SCALE)
            y2 = int((furniture.y + furniture.width) * ASCII_SCALE)
            
            # Ensure within bounds
            x1, x2 = max(0, x1), min(cols, x2)
            y1, y2 = max(0, y1), min(rows, y2)
            
            # Fill furniture area
            self.layout_grid[y1:y2, x1:x2] = FURNITURE_CHAR
    
    def _place_opening(self, opening, char):
        """Place a door or window on the grid"""
        wall = opening['wall']
        position = int(opening['position'] * ASCII_SCALE)
        width = int(opening['width'] * ASCII_SCALE)
        
        rows, cols = self.layout_grid.shape
        
        if wall == 'north':
            start = max(0, position - width // 2)
            end = min(cols, position + width // 2)
            self.layout_grid[0, start:end] = char
        elif wall == 'south':
            start = max(0, position - width // 2)
            end = min(cols, position + width // 2)
            self.layout_grid[-1, start:end] = char
        elif wall == 'east':
            start = max(0, position - width // 2)
            end = min(rows, position + width // 2)
            self.layout_grid[start:end, -1] = char
        elif wall == 'west':
            start = max(0, position - width // 2)
            end = min(rows, position + width // 2)
            self.layout_grid[start:end, 0] = char
    
    def get_ascii_layout(self):
        """
        Generate ASCII representation of the layout
        
        Returns:
            str: ASCII layout
        """
        lines = []
        lines.append(f"\n{self.room.name} Layout")
        lines.append(f"Dimensions: {self.room.length}' × {self.room.width}'")
        lines.append(f"Scale: {ASCII_SCALE} characters per foot\n")
        
        # Add legend
        lines.append("Legend:")
        lines.append(f"  {WALL_CHAR} = Wall")
        lines.append(f"  {FLOOR_CHAR} = Floor")
        lines.append(f"  {DOOR_CHAR} = Door")
        lines.append(f"  {WINDOW_CHAR} = Window")
        lines.append(f"  {FURNITURE_CHAR} = Furniture")
        lines.append("")
        
        # Add grid
        for row in self.layout_grid:
            lines.append(''.join(row))
        
        # Add furniture list
        lines.append("\nFurniture Items:")
        for i, furniture in enumerate(self.furniture_items, 1):
            lines.append(f"  {i}. {furniture.name} "
                        f"({furniture.length}' × {furniture.width}') "
                        f"at position ({furniture.x:.1f}, {furniture.y:.1f})")
        
        return '\n'.join(lines)
    
    def calculate_circulation_space(self):
        """
        Calculate available circulation/walkway space
        
        Returns:
            float: Percentage of floor space available for circulation
        """
        total_floor_area = self.room.get_floor_area()
        
        furniture_area = sum(f.length * f.width for f in self.furniture_items)
        
        circulation_area = total_floor_area - furniture_area
        circulation_percentage = (circulation_area / total_floor_area) * 100
        
        return {
            'total_floor_area': total_floor_area,
            'furniture_area': furniture_area,
            'circulation_area': circulation_area,
            'circulation_percentage': circulation_percentage
        }
    
    def validate_layout(self):
        """
        Validate the current layout
        
        Returns:
            dict: Validation results with issues and recommendations
        """
        issues = []
        recommendations = []
        
        circulation = self.calculate_circulation_space()
        
        # Check circulation space
        if circulation['circulation_percentage'] < 40:
            issues.append("Insufficient circulation space")
            recommendations.append("Remove or resize furniture to allow better flow")
        elif circulation['circulation_percentage'] > 70:
            recommendations.append("Room has extra space for additional furniture")
        
        # Check furniture placement
        for furniture in self.furniture_items:
            # Check if too close to walls
            if furniture.x < 1 or furniture.y < 1:
                issues.append(f"{furniture.name} is too close to wall")
        
        # Check for adequate walkways
        min_walkway = 3.0  # feet
        # This is a simplified check
        
        return {
            'is_valid': len(issues) == 0,
            'issues': issues,
            'recommendations': recommendations,
            'circulation_info': circulation
        }
    
    def clear_furniture(self):
        """Remove all furniture from the layout"""
        self.furniture_items = []
        self._update_grid()
    
    def get_furniture_list(self):
        """Get list of all furniture items"""
        return [(f.name, f.length, f.width, f.x, f.y) for f in self.furniture_items]


def generate_room_layout(room, furniture_list=None):
    """
    Generate a complete room layout
    
    Args:
        room: Room object
        furniture_list (list): List of furniture to place
    
    Returns:
        LayoutEngine: Configured layout engine
    """
    engine = LayoutEngine(room)
    
    # Default furniture by room type
    default_furniture = {
        'living_room': [
            ('Sofa', 7, 3),
            ('Coffee Table', 4, 2),
            ('TV Stand', 5, 1.5),
            ('Armchair', 3, 3)
        ],
        'bedroom': [
            ('Bed', 6.5, 5),
            ('Nightstand', 2, 1.5),
            ('Dresser', 4, 2)
        ],
        'office': [
            ('Desk', 5, 2.5),
            ('Office Chair', 2, 2),
            ('Bookshelf', 3, 1)
        ]
    }
    
    if furniture_list is None:
        furniture_list = default_furniture.get(room.room_type, [])
    
    # Add furniture
    for item in furniture_list:
        if len(item) == 3:
            name, length, width = item
            engine.add_furniture(name, length, width)
        elif len(item) == 5:
            name, length, width, x, y = item
            engine.add_furniture(name, length, width, x, y)
    
    # Add default door
    engine.add_door('west', room.width / 2, 3)
    
    # Add windows if room is large enough
    if room.length > 12:
        engine.add_window('north', room.length / 2, 4)
    
    return engine


def place_furniture(room, furniture_name, length, width):
    """
    Place a single furniture item optimally
    
    Args:
        room: Room object
        furniture_name (str): Name of furniture
        length (float): Furniture length
        width (float): Furniture width
    
    Returns:
        tuple: (x, y) position or (None, None) if cannot place
    """
    engine = LayoutEngine(room)
    
    # Copy existing furniture from room if available
    if hasattr(room, 'furniture') and room.furniture:
        for item in room.furniture:
            engine.add_furniture(
                item.get('name', 'Item'),
                item.get('length', 2),
                item.get('width', 2),
                item.get('x', 0),
                item.get('y', 0)
            )
    
    # Try to place new furniture
    x, y = engine._find_best_position(length, width)
    
    return x, y


def optimize_layout(room, furniture_list):
    """
    Optimize furniture placement for best circulation
    
    Args:
        room: Room object
        furniture_list (list): List of furniture tuples (name, length, width)
    
    Returns:
        LayoutEngine: Optimized layout
    """
    best_engine = None
    best_circulation = 0
    
    # Try different arrangements
    attempts = 10
    
    for attempt in range(attempts):
        engine = LayoutEngine(room)
        
        # Shuffle furniture order for variety
        shuffled = furniture_list.copy()
        np.random.shuffle(shuffled)
        
        # Place furniture
        for name, length, width in shuffled:
            engine.add_furniture(name, length, width)
        
        # Evaluate circulation
        circulation = engine.calculate_circulation_space()
        
        if circulation['circulation_percentage'] > best_circulation:
            best_circulation = circulation['circulation_percentage']
            best_engine = engine
    
    return best_engine if best_engine else LayoutEngine(room)