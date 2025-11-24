"""
Constants and configuration values for the Interior Design Project
"""

# Room Types
ROOM_TYPES = [
    "living_room",
    "bedroom",
    "kitchen",
    "bathroom",
    "dining_room",
    "office",
    "hallway",
    "basement"
]

# Design Styles
DESIGN_STYLES = [
    "modern",
    "traditional",
    "minimalist",
    "industrial",
    "scandinavian",
    "bohemian",
    "rustic",
    "contemporary"
]

# Material Categories
MATERIAL_CATEGORIES = {
    "flooring": ["hardwood", "tile", "carpet", "laminate", "vinyl", "concrete"],
    "wall_finish": ["paint", "wallpaper", "wood_paneling", "brick", "stone"],
    "ceiling": ["standard_paint", "textured", "coffered", "suspended"],
    "lighting": ["recessed", "pendant", "chandelier", "track", "wall_sconce"],
    "furniture": ["sofa", "bed", "table", "chairs", "cabinet", "shelving"]
}

# Cost Factors
LABOR_RATE_PER_SQFT = {
    "flooring_installation": 5.0,
    "painting": 2.5,
    "electrical": 8.0,
    "carpentry": 12.0,
    "plumbing": 10.0
}

# Base material costs per square foot (USD)
BASE_MATERIAL_COSTS = {
    "hardwood": 8.0,
    "tile": 6.0,
    "carpet": 3.5,
    "laminate": 4.0,
    "vinyl": 3.0,
    "concrete": 5.0,
    "paint": 0.5,
    "wallpaper": 2.0,
    "wood_paneling": 7.0
}

# Measurement Units
UNITS = {
    "metric": {
        "length": "meters",
        "area": "square meters",
        "volume": "cubic meters"
    },
    "imperial": {
        "length": "feet",
        "area": "square feet",
        "volume": "cubic feet"
    }
}

# Default unit system
DEFAULT_UNIT_SYSTEM = "imperial"

# Dimension Constraints (in feet)
MIN_DIMENSION = 5.0
MAX_DIMENSION = 50.0
MIN_HEIGHT = 7.0
MAX_HEIGHT = 20.0

# Budget Ranges (USD)
BUDGET_RANGES = {
    "low": (0, 5000),
    "medium": (5000, 15000),
    "high": (15000, 50000),
    "luxury": (50000, float('inf'))
}

# Color Categories
COLOR_CATEGORIES = [
    "neutral",
    "warm",
    "cool",
    "bold",
    "pastel",
    "earth_tones",
    "monochrome"
]

# File Paths
DATA_DIR = "data"
REPORTS_DIR = "reports"
OUTPUTS_DIR = "reports/outputs"
SAMPLE_ROOMS_FILE = "data/sample_rooms.json"
MATERIAL_COSTS_FILE = "data/material_costs.csv"
COLOR_PALETTES_FILE = "data/color_palettes.json"
HISTORY_LOG_FILE = "reports/history_log.txt"

# Chart Settings
CHART_STYLE = "seaborn-v0_8-darkgrid"
CHART_DPI = 100
CHART_FIGSIZE = (10, 6)
CHART_COLORS = ['#FF6B6B', '#4ECDC4', '#45B7D1', '#FFA07A', '#98D8C8', '#F7DC6F']

# ASCII Layout Settings
ASCII_SCALE = 2  # characters per foot
WALL_CHAR = "#"
FLOOR_CHAR = "."
DOOR_CHAR = "D"
WINDOW_CHAR = "W"
FURNITURE_CHAR = "F"

# Application Settings
APP_NAME = "Interior Design Planner"
APP_VERSION = "1.0.0"
MAX_ROOMS = 10
AUTO_SAVE = True

# Calculation Constants
PAINT_COVERAGE_PER_GALLON = 400  # square feet
WASTE_FACTOR = 1.1  # 10% waste allowance
TAX_RATE = 0.08  # 8% sales tax

# Room Feature Multipliers (affect cost)
FEATURE_MULTIPLIERS = {
    "high_ceiling": 1.2,
    "custom_lighting": 1.3,
    "built_in_storage": 1.4,
    "premium_fixtures": 1.5,
    "smart_home": 1.25
}

# Suggested Items by Room Type
ROOM_ESSENTIALS = {
    "living_room": ["sofa", "coffee_table", "tv_stand", "lighting", "rug"],
    "bedroom": ["bed", "nightstand", "dresser", "closet", "lighting"],
    "kitchen": ["cabinets", "countertop", "appliances", "sink", "lighting"],
    "bathroom": ["vanity", "toilet", "shower", "mirror", "lighting"],
    "dining_room": ["table", "chairs", "buffet", "lighting", "rug"],
    "office": ["desk", "chair", "shelving", "lighting", "storage"],
    "hallway": ["lighting", "storage", "flooring"],
    "basement": ["flooring", "lighting", "insulation", "storage"]
}

# Priority Levels
PRIORITY_LEVELS = {
    "essential": 1,
    "important": 2,
    "nice_to_have": 3,
    "optional": 4
}

# Time Estimates (in hours)
TIME_ESTIMATES = {
    "flooring": 0.5,  # per square foot
    "painting": 0.1,  # per square foot
    "lighting_install": 2.0,  # per fixture
    "furniture_assembly": 3.0  # per piece
}

# Validation Messages
ERROR_MESSAGES = {
    "invalid_dimension": "Dimension must be between {} and {} feet",
    "invalid_room_type": "Invalid room type. Choose from: {}",
    "invalid_budget": "Budget must be a positive number",
    "invalid_style": "Invalid design style. Choose from: {}",
    "file_not_found": "File not found: {}",
    "invalid_input": "Invalid input. Please try again."
}

# Success Messages
SUCCESS_MESSAGES = {
    "room_created": "✓ Room created successfully!",
    "calculation_complete": "✓ Cost calculation completed!",
    "report_generated": "✓ Report generated successfully!",
    "data_saved": "✓ Data saved successfully!"
}