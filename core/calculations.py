"""
Cost and area calculation utilities for the Interior Design Project
"""

import numpy as np
from utils.constants import (
    LABOR_RATE_PER_SQFT,
    BASE_MATERIAL_COSTS,
    PAINT_COVERAGE_PER_GALLON,
    WASTE_FACTOR,
    TAX_RATE,
    FEATURE_MULTIPLIERS,
    TIME_ESTIMATES
)


def calculate_floor_area(length, width):
    """
    Calculate floor area
    
    Args:
        length (float): Room length in feet
        width (float): Room width in feet
    
    Returns:
        float: Floor area in square feet
    """
    return length * width


def calculate_wall_area(length, width, height, openings=0):
    """
    Calculate total wall area minus openings (doors, windows)
    
    Args:
        length (float): Room length in feet
        width (float): Room width in feet
        height (float): Room height in feet
        openings (float): Total area of doors and windows in sq ft
    
    Returns:
        float: Net wall area in square feet
    """
    perimeter = 2 * (length + width)
    total_wall_area = perimeter * height
    return max(0, total_wall_area - openings)


def calculate_ceiling_area(length, width):
    """
    Calculate ceiling area
    
    Args:
        length (float): Room length in feet
        width (float): Room width in feet
    
    Returns:
        float: Ceiling area in square feet
    """
    return length * width


def calculate_total_area(length, width, height):
    """
    Calculate total surface area (floor + walls + ceiling)
    
    Args:
        length (float): Room length in feet
        width (float): Room width in feet
        height (float): Room height in feet
    
    Returns:
        dict: Breakdown of areas
    """
    floor = calculate_floor_area(length, width)
    walls = calculate_wall_area(length, width, height)
    ceiling = calculate_ceiling_area(length, width)
    
    return {
        'floor': floor,
        'walls': walls,
        'ceiling': ceiling,
        'total': floor + walls + ceiling
    }


def calculate_material_cost(material_type, area, cost_per_sqft=None):
    """
    Calculate material cost for a given area
    
    Args:
        material_type (str): Type of material
        area (float): Area to cover in square feet
        cost_per_sqft (float): Optional custom cost per sq ft
    
    Returns:
        float: Total material cost
    """
    if cost_per_sqft is None:
        cost_per_sqft = BASE_MATERIAL_COSTS.get(material_type, 5.0)
    
    # Apply waste factor
    adjusted_area = area * WASTE_FACTOR
    
    return adjusted_area * cost_per_sqft


def calculate_labor_cost(labor_type, area):
    """
    Calculate labor cost for installation
    
    Args:
        labor_type (str): Type of labor (e.g., 'flooring_installation')
        area (float): Area to work on in square feet
    
    Returns:
        float: Total labor cost
    """
    rate = LABOR_RATE_PER_SQFT.get(labor_type, 5.0)
    return area * rate


def calculate_flooring_cost(length, width, material_type='hardwood', include_labor=True):
    """
    Calculate total flooring cost
    
    Args:
        length (float): Room length
        width (float): Room width
        material_type (str): Flooring material type
        include_labor (bool): Include labor costs
    
    Returns:
        dict: Cost breakdown
    """
    area = calculate_floor_area(length, width)
    
    material_cost = calculate_material_cost(material_type, area)
    labor_cost = calculate_labor_cost('flooring_installation', area) if include_labor else 0
    
    subtotal = material_cost + labor_cost
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    
    return {
        'area': area,
        'material_cost': material_cost,
        'labor_cost': labor_cost,
        'subtotal': subtotal,
        'tax': tax,
        'total': total
    }


def calculate_painting_cost(length, width, height, openings=0, include_labor=True):
    """
    Calculate wall painting cost
    
    Args:
        length (float): Room length
        width (float): Room width
        height (float): Room height
        openings (float): Area of doors/windows
        include_labor (bool): Include labor costs
    
    Returns:
        dict: Cost breakdown
    """
    wall_area = calculate_wall_area(length, width, height, openings)
    
    material_cost = calculate_material_cost('paint', wall_area)
    labor_cost = calculate_labor_cost('painting', wall_area) if include_labor else 0
    
    subtotal = material_cost + labor_cost
    tax = subtotal * TAX_RATE
    total = subtotal + tax
    
    return {
        'area': wall_area,
        'material_cost': material_cost,
        'labor_cost': labor_cost,
        'subtotal': subtotal,
        'tax': tax,
        'total': total
    }


def calculate_total_cost(room, materials_dict, features=None):
    """
    Calculate comprehensive room renovation cost
    
    Args:
        room: Room object
        materials_dict (dict): Dictionary of materials and costs
        features (list): List of special features
    
    Returns:
        dict: Detailed cost breakdown
    """
    # Initialize costs
    total_material = 0
    total_labor = 0
    breakdown = {}
    
    # Floor costs
    if room.flooring_type:
        floor_costs = calculate_flooring_cost(
            room.length, 
            room.width, 
            room.flooring_type
        )
        breakdown['flooring'] = floor_costs
        total_material += floor_costs['material_cost']
        total_labor += floor_costs['labor_cost']
    
    # Wall costs
    if room.wall_finish:
        wall_costs = calculate_painting_cost(
            room.length,
            room.width,
            room.height
        )
        breakdown['walls'] = wall_costs
        total_material += wall_costs['material_cost']
        total_labor += wall_costs['labor_cost']
    
    # Apply feature multipliers
    feature_multiplier = 1.0
    if features:
        for feature in features:
            if feature in FEATURE_MULTIPLIERS:
                feature_multiplier *= FEATURE_MULTIPLIERS[feature]
    
    # Calculate totals
    subtotal = (total_material + total_labor) * feature_multiplier
    tax = subtotal * TAX_RATE
    grand_total = subtotal + tax
    
    return {
        'material_total': total_material * feature_multiplier,
        'labor_total': total_labor * feature_multiplier,
        'feature_multiplier': feature_multiplier,
        'subtotal': subtotal,
        'tax': tax,
        'grand_total': grand_total,
        'breakdown': breakdown
    }


def estimate_paint_quantity(wall_area, coats=2):
    """
    Estimate paint quantity needed in gallons
    
    Args:
        wall_area (float): Total wall area in sq ft
        coats (int): Number of paint coats
    
    Returns:
        dict: Paint requirements
    """
    total_coverage_needed = wall_area * coats * WASTE_FACTOR
    gallons_needed = np.ceil(total_coverage_needed / PAINT_COVERAGE_PER_GALLON)
    
    return {
        'wall_area': wall_area,
        'coats': coats,
        'gallons_needed': gallons_needed,
        'coverage_per_gallon': PAINT_COVERAGE_PER_GALLON
    }


def calculate_budget_distribution(total_budget, room_type='living_room'):
    """
    Distribute budget across categories based on room type
    
    Args:
        total_budget (float): Total available budget
        room_type (str): Type of room
    
    Returns:
        dict: Budget allocation by category
    """
    # Default distribution percentages
    distributions = {
        'living_room': {'flooring': 0.30, 'furniture': 0.35, 'decor': 0.20, 'lighting': 0.15},
        'bedroom': {'flooring': 0.25, 'furniture': 0.40, 'decor': 0.20, 'lighting': 0.15},
        'kitchen': {'flooring': 0.20, 'cabinets': 0.35, 'appliances': 0.25, 'lighting': 0.20},
        'bathroom': {'flooring': 0.25, 'fixtures': 0.40, 'vanity': 0.20, 'lighting': 0.15}
    }
    
    # Get distribution for room type or use living_room as default
    dist = distributions.get(room_type, distributions['living_room'])
    
    # Calculate dollar amounts
    allocation = {}
    for category, percentage in dist.items():
        allocation[category] = total_budget * percentage
    
    return allocation


def calculate_material_quantity(area, material_type, unit='sqft'):
    """
    Calculate material quantity needed
    
    Args:
        area (float): Area to cover
        material_type (str): Type of material
        unit (str): Unit of measurement
    
    Returns:
        dict: Quantity calculations
    """
    # Apply waste factor
    adjusted_area = area * WASTE_FACTOR
    
    # Convert to different units if needed
    quantities = {
        'square_feet': adjusted_area,
        'square_yards': adjusted_area / 9,
        'square_meters': adjusted_area * 0.092903
    }
    
    return {
        'base_area': area,
        'adjusted_area': adjusted_area,
        'waste_factor': WASTE_FACTOR,
        'quantities': quantities
    }


def calculate_cost_per_sqft(total_cost, area):
    """
    Calculate cost per square foot
    
    Args:
        total_cost (float): Total project cost
        area (float): Total area
    
    Returns:
        float: Cost per square foot
    """
    return total_cost / area if area > 0 else 0


def calculate_roi_estimate(investment, room_type='living_room'):
    """
    Estimate return on investment for renovations
    
    Args:
        investment (float): Total investment amount
        room_type (str): Type of room
    
    Returns:
        dict: ROI estimates
    """
    # ROI percentages by room type (typical industry estimates)
    roi_rates = {
        'kitchen': 0.75,
        'bathroom': 0.65,
        'living_room': 0.55,
        'bedroom': 0.50,
        'office': 0.45,
        'basement': 0.60
    }
    
    roi_rate = roi_rates.get(room_type, 0.50)
    estimated_value_added = investment * roi_rate
    
    return {
        'investment': investment,
        'roi_rate': roi_rate,
        'estimated_value_added': estimated_value_added,
        'total_value': investment + estimated_value_added
    }


def calculate_project_timeline(room, tasks=None):
    """
    Estimate project timeline in hours
    
    Args:
        room: Room object
        tasks (list): List of tasks to perform
    
    Returns:
        dict: Timeline estimates
    """
    if tasks is None:
        tasks = ['flooring', 'painting']
    
    total_hours = 0
    task_breakdown = {}
    
    # Calculate time for each task
    if 'flooring' in tasks:
        floor_area = room.get_floor_area()
        hours = floor_area * TIME_ESTIMATES.get('flooring', 0.5)
        task_breakdown['flooring'] = hours
        total_hours += hours
    
    if 'painting' in tasks:
        wall_area = room.get_wall_area()
        hours = wall_area * TIME_ESTIMATES.get('painting', 0.1)
        task_breakdown['painting'] = hours
        total_hours += hours
    
    # Convert to days (8 hour workdays)
    days = np.ceil(total_hours / 8)
    
    return {
        'total_hours': total_hours,
        'estimated_days': days,
        'task_breakdown': task_breakdown
    }


def compare_material_costs(area, materials_list):
    """
    Compare costs across different material options
    
    Args:
        area (float): Area to cover
        materials_list (list): List of material types to compare
    
    Returns:
        dict: Cost comparison
    """
    comparisons = {}
    
    for material in materials_list:
        cost = calculate_material_cost(material, area)
        cost_per_sqft = BASE_MATERIAL_COSTS.get(material, 5.0)
        
        comparisons[material] = {
            'total_cost': cost,
            'cost_per_sqft': cost_per_sqft,
            'area_covered': area
        }
    
    # Find cheapest and most expensive
    sorted_materials = sorted(comparisons.items(), key=lambda x: x[1]['total_cost'])
    
    return {
        'comparisons': comparisons,
        'cheapest': sorted_materials[0][0] if sorted_materials else None,
        'most_expensive': sorted_materials[-1][0] if sorted_materials else None,
        'price_range': {
            'min': sorted_materials[0][1]['total_cost'] if sorted_materials else 0,
            'max': sorted_materials[-1][1]['total_cost'] if sorted_materials else 0
        }
    }