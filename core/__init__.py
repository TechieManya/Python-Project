"""
Core package initialization
Provides core business logic for the interior design project
"""

from .room import Room
from .calculations import (
    calculate_floor_area,
    calculate_wall_area,
    calculate_ceiling_area,
    calculate_total_area,
    calculate_material_cost,
    calculate_labor_cost,
    calculate_total_cost,
    estimate_paint_quantity,
    calculate_project_timeline
)
from .suggestions import (
    suggest_color_palette,
    suggest_furniture_layout,
    suggest_materials,
    suggest_budget_allocation,
    get_design_recommendations
)
from .layout_engine import (
    LayoutEngine,
    generate_room_layout,
    place_furniture,
    optimize_layout
)

__all__ = [
    'Room',
    'calculate_floor_area',
    'calculate_wall_area',
    'calculate_total_cost',
    'suggest_color_palette',
    'suggest_furniture_layout',
    'LayoutEngine',
    'generate_room_layout'
]