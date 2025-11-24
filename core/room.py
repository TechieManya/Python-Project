"""
Room class and management for the Interior Design Project
"""

import numpy as np
from datetime import datetime


class Room:
    """
    Represents a room with dimensions, type, and design properties
    """
    
    def __init__(self, length, width, height, room_type="living_room", name="Untitled Room"):
        """
        Initialize a Room object
        
        Args:
            length (float): Room length in feet
            width (float): Room width in feet
            height (float): Room height in feet
            room_type (str): Type of room
            name (str): Name/identifier for the room
        """
        self.length = float(length)
        self.width = float(width)
        self.height = float(height)
        self.room_type = room_type.lower()
        self.name = name
        
        # Design properties
        self.flooring_type = None
        self.wall_finish = None
        self.ceiling_type = None
        self.design_style = None
        self.color_palette = {}
        
        # Cost properties
        self.material_costs = {}
        self.labor_costs = {}
        self.total_cost = 0.0
        
        # Features and furniture
        self.features = []
        self.furniture = []
        
        # Metadata
        self.created_at = datetime.now()
        self.last_modified = datetime.now()
    
    def get_floor_area(self):
        """Calculate floor area in square feet"""
        return self.length * self.width
    
    def get_wall_area(self):
        """Calculate total wall area in square feet"""
        perimeter = 2 * (self.length + self.width)
        return perimeter * self.height
    
    def get_ceiling_area(self):
        """Calculate ceiling area in square feet"""
        return self.length * self.width
    
    def get_total_surface_area(self):
        """Calculate total surface area (walls + ceiling + floor)"""
        return self.get_floor_area() + self.get_wall_area() + self.get_ceiling_area()
    
    def get_volume(self):
        """Calculate room volume in cubic feet"""
        return self.length * self.width * self.height
    
    def set_flooring(self, flooring_type):
        """Set flooring type"""
        self.flooring_type = flooring_type
        self.last_modified = datetime.now()
    
    def set_wall_finish(self, wall_finish):
        """Set wall finish type"""
        self.wall_finish = wall_finish
        self.last_modified = datetime.now()
    
    def set_ceiling(self, ceiling_type):
        """Set ceiling type"""
        self.ceiling_type = ceiling_type
        self.last_modified = datetime.now()
    
    def set_design_style(self, style):
        """Set design style"""
        self.design_style = style
        self.last_modified = datetime.now()
    
    def set_color_palette(self, palette):
        """
        Set color palette
        
        Args:
            palette (dict): Dictionary with 'primary', 'secondary', 'accent' colors
        """
        self.color_palette = palette
        self.last_modified = datetime.now()
    
    def add_feature(self, feature):
        """Add a room feature"""
        if feature not in self.features:
            self.features.append(feature)
            self.last_modified = datetime.now()
    
    def remove_feature(self, feature):
        """Remove a room feature"""
        if feature in self.features:
            self.features.remove(feature)
            self.last_modified = datetime.now()
    
    def add_furniture(self, furniture_item):
        """
        Add furniture item
        
        Args:
            furniture_item (dict): Dictionary with furniture details
        """
        self.furniture.append(furniture_item)
        self.last_modified = datetime.now()
    
    def remove_furniture(self, furniture_name):
        """Remove furniture item by name"""
        self.furniture = [f for f in self.furniture if f.get('name') != furniture_name]
        self.last_modified = datetime.now()
    
    def get_furniture_count(self):
        """Get total number of furniture items"""
        return len(self.furniture)
    
    def update_material_cost(self, material, cost):
        """
        Update material cost
        
        Args:
            material (str): Material name
            cost (float): Cost amount
        """
        self.material_costs[material] = float(cost)
        self._recalculate_total_cost()
        self.last_modified = datetime.now()
    
    def update_labor_cost(self, labor_type, cost):
        """
        Update labor cost
        
        Args:
            labor_type (str): Type of labor
            cost (float): Cost amount
        """
        self.labor_costs[labor_type] = float(cost)
        self._recalculate_total_cost()
        self.last_modified = datetime.now()
    
    def _recalculate_total_cost(self):
        """Recalculate total cost from materials and labor"""
        material_total = sum(self.material_costs.values())
        labor_total = sum(self.labor_costs.values())
        self.total_cost = material_total + labor_total
    
    def get_total_cost(self):
        """Get total project cost"""
        return self.total_cost
    
    def get_cost_breakdown(self):
        """
        Get detailed cost breakdown
        
        Returns:
            dict: Cost breakdown by category
        """
        return {
            'materials': self.material_costs.copy(),
            'labor': self.labor_costs.copy(),
            'material_total': sum(self.material_costs.values()),
            'labor_total': sum(self.labor_costs.values()),
            'grand_total': self.total_cost
        }
    
    def get_dimensions_array(self):
        """Get dimensions as numpy array [length, width, height]"""
        return np.array([self.length, self.width, self.height])
    
    def get_aspect_ratio(self):
        """Calculate room aspect ratio (length/width)"""
        return self.length / self.width if self.width > 0 else 0
    
    def is_square(self, tolerance=0.1):
        """Check if room is approximately square"""
        ratio = self.get_aspect_ratio()
        return abs(ratio - 1.0) < tolerance
    
    def get_perimeter(self):
        """Calculate room perimeter"""
        return 2 * (self.length + self.width)
    
    def to_dict(self):
        """
        Convert room to dictionary for serialization
        
        Returns:
            dict: Room data as dictionary
        """
        return {
            'name': self.name,
            'dimensions': {
                'length': self.length,
                'width': self.width,
                'height': self.height
            },
            'room_type': self.room_type,
            'flooring_type': self.flooring_type,
            'wall_finish': self.wall_finish,
            'ceiling_type': self.ceiling_type,
            'design_style': self.design_style,
            'color_palette': self.color_palette,
            'features': self.features,
            'furniture': self.furniture,
            'costs': self.get_cost_breakdown(),
            'areas': {
                'floor': self.get_floor_area(),
                'walls': self.get_wall_area(),
                'ceiling': self.get_ceiling_area(),
                'total_surface': self.get_total_surface_area()
            },
            'volume': self.get_volume(),
            'created_at': self.created_at.isoformat(),
            'last_modified': self.last_modified.isoformat()
        }
    
    @classmethod
    def from_dict(cls, data):
        """
        Create Room from dictionary
        
        Args:
            data (dict): Room data dictionary
        
        Returns:
            Room: New Room instance
        """
        dims = data.get('dimensions', {})
        room = cls(
            length=dims.get('length', 10),
            width=dims.get('width', 10),
            height=dims.get('height', 8),
            room_type=data.get('room_type', 'living_room'),
            name=data.get('name', 'Untitled Room')
        )
        
        room.flooring_type = data.get('flooring_type')
        room.wall_finish = data.get('wall_finish')
        room.ceiling_type = data.get('ceiling_type')
        room.design_style = data.get('design_style')
        room.color_palette = data.get('color_palette', {})
        room.features = data.get('features', [])
        room.furniture = data.get('furniture', [])
        
        costs = data.get('costs', {})
        room.material_costs = costs.get('materials', {})
        room.labor_costs = costs.get('labor', {})
        room._recalculate_total_cost()
        
        return room
    
    def __str__(self):
        """String representation of the room"""
        return (f"{self.name} ({self.room_type})\n"
                f"Dimensions: {self.length}' × {self.width}' × {self.height}'\n"
                f"Floor Area: {self.get_floor_area():.2f} sq ft\n"
                f"Total Cost: ${self.total_cost:,.2f}")
    
    def __repr__(self):
        """Developer representation"""
        return f"Room(length={self.length}, width={self.width}, height={self.height}, type='{self.room_type}')"