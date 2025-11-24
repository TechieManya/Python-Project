"""
Design suggestion and recommendation engine for the Interior Design Project
"""

import numpy as np
from utils.constants import (
    ROOM_ESSENTIALS,
    DESIGN_STYLES,
    MATERIAL_CATEGORIES,
    BUDGET_RANGES,
    COLOR_CATEGORIES
)


def suggest_color_palette(room_type, design_style='modern'):
    """
    Suggest color palette based on room type and design style
    
    Args:
        room_type (str): Type of room
        design_style (str): Desired design style
    
    Returns:
        dict: Color palette recommendations
    """
    # Color palettes by design style
    palettes = {
        'modern': {
            'primary': '#2C3E50',
            'secondary': '#ECF0F1',
            'accent': '#3498DB',
            'description': 'Clean, sophisticated, and minimalist'
        },
        'traditional': {
            'primary': '#8B4513',
            'secondary': '#F5DEB3',
            'accent': '#CD853F',
            'description': 'Warm, classic, and timeless'
        },
        'minimalist': {
            'primary': '#FFFFFF',
            'secondary': '#F5F5F5',
            'accent': '#000000',
            'description': 'Simple, clean, and uncluttered'
        },
        'industrial': {
            'primary': '#4A4A4A',
            'secondary': '#D3D3D3',
            'accent': '#FF6B35',
            'description': 'Raw, urban, and edgy'
        },
        'scandinavian': {
            'primary': '#FFFFFF',
            'secondary': '#E8E8E8',
            'accent': '#A8DADC',
            'description': 'Light, airy, and functional'
        },
        'bohemian': {
            'primary': '#E07A5F',
            'secondary': '#F4F1DE',
            'accent': '#3D405B',
            'description': 'Eclectic, vibrant, and artistic'
        }
    }
    
    palette = palettes.get(design_style, palettes['modern'])
    
    # Room-specific adjustments
    if room_type == 'bedroom':
        palette['suggestion'] = 'Use calming colors for better sleep'
    elif room_type == 'kitchen':
        palette['suggestion'] = 'Bright colors enhance energy and appetite'
    elif room_type == 'bathroom':
        palette['suggestion'] = 'Cool tones create a spa-like atmosphere'
    elif room_type == 'office':
        palette['suggestion'] = 'Blues and greens improve focus and productivity'
    else:
        palette['suggestion'] = 'Neutral tones create a versatile space'
    
    return palette


def suggest_furniture_layout(room, furniture_list=None):
    """
    Suggest furniture layout based on room dimensions and type
    
    Args:
        room: Room object
        furniture_list (list): Optional list of specific furniture items
    
    Returns:
        dict: Furniture placement recommendations
    """
    if furniture_list is None:
        furniture_list = ROOM_ESSENTIALS.get(room.room_type, [])
    
    floor_area = room.get_floor_area()
    aspect_ratio = room.get_aspect_ratio()
    
    # Determine layout strategy
    if aspect_ratio > 1.5:
        layout_type = 'linear'
        description = 'Arrange furniture along the longer wall'
    elif room.is_square():
        layout_type = 'centered'
        description = 'Create a centered focal point'
    else:
        layout_type = 'balanced'
        description = 'Balance furniture on opposite sides'
    
    # Calculate spacing recommendations
    walkway_width = 3.0  # feet
    furniture_spacing = 2.0  # feet between items
    
    recommendations = {
        'layout_type': layout_type,
        'description': description,
        'furniture_items': furniture_list,
        'spacing_guidelines': {
            'walkway_width': walkway_width,
            'furniture_spacing': furniture_spacing,
            'wall_clearance': 1.0
        }
    }
    
    # Room-specific suggestions
    if room.room_type == 'living_room':
        recommendations['focal_point'] = 'TV or fireplace'
        recommendations['seating_distance'] = '8-10 feet from focal point'
    elif room.room_type == 'bedroom':
        recommendations['focal_point'] = 'Bed centered on main wall'
        recommendations['bed_clearance'] = '2-3 feet on each side'
    elif room.room_type == 'dining_room':
        recommendations['focal_point'] = 'Table centered in room'
        recommendations['chair_clearance'] = '3 feet from table edge'
    
    # Calculate furniture capacity
    usable_area = floor_area * 0.6  # 60% of floor should be furniture-free
    recommendations['max_furniture_coverage'] = floor_area - usable_area
    
    return recommendations


def suggest_materials(room_type, budget_range='medium', style='modern'):
    """
    Suggest materials based on room type, budget, and style
    
    Args:
        room_type (str): Type of room
        budget_range (str): Budget category (low, medium, high, luxury)
        style (str): Design style
    
    Returns:
        dict: Material recommendations
    """
    suggestions = {
        'flooring': [],
        'wall_finish': [],
        'lighting': [],
        'priorities': []
    }
    
    # Flooring suggestions by budget
    flooring_options = {
        'low': ['vinyl', 'laminate', 'carpet'],
        'medium': ['laminate', 'tile', 'engineered_hardwood'],
        'high': ['hardwood', 'tile', 'natural_stone'],
        'luxury': ['hardwood', 'marble', 'custom_tile']
    }
    
    # Wall finish suggestions
    wall_options = {
        'low': ['paint'],
        'medium': ['paint', 'wallpaper'],
        'high': ['paint', 'wallpaper', 'wood_paneling'],
        'luxury': ['wallpaper', 'wood_paneling', 'stone']
    }
    
    suggestions['flooring'] = flooring_options.get(budget_range, flooring_options['medium'])
    suggestions['wall_finish'] = wall_options.get(budget_range, wall_options['medium'])
    
    # Room-specific recommendations
    if room_type == 'kitchen':
        suggestions['flooring'] = ['tile', 'vinyl', 'hardwood']
        suggestions['wall_finish'] = ['paint', 'tile_backsplash']
        suggestions['priorities'] = ['durable', 'easy_to_clean', 'water_resistant']
    elif room_type == 'bathroom':
        suggestions['flooring'] = ['tile', 'vinyl', 'natural_stone']
        suggestions['wall_finish'] = ['paint', 'tile', 'moisture_resistant']
        suggestions['priorities'] = ['waterproof', 'slip_resistant', 'mold_resistant']
    elif room_type == 'bedroom':
        suggestions['flooring'] = ['carpet', 'hardwood', 'laminate']
        suggestions['wall_finish'] = ['paint', 'wallpaper']
        suggestions['priorities'] = ['comfort', 'sound_absorption', 'warmth']
    elif room_type == 'living_room':
        suggestions['flooring'] = ['hardwood', 'tile', 'carpet']
        suggestions['wall_finish'] = ['paint', 'accent_wall']
        suggestions['priorities'] = ['durability', 'aesthetics', 'easy_maintenance']
    
    # Style-specific adjustments
    if style == 'industrial':
        suggestions['special_features'] = ['exposed_brick', 'concrete', 'metal_accents']
    elif style == 'scandinavian':
        suggestions['special_features'] = ['light_wood', 'white_walls', 'natural_textiles']
    elif style == 'traditional':
        suggestions['special_features'] = ['crown_molding', 'wainscoting', 'hardwood']
    
    return suggestions


def suggest_budget_allocation(total_budget, room_type='living_room'):
    """
    Suggest how to allocate budget across different categories
    
    Args:
        total_budget (float): Total available budget
        room_type (str): Type of room
    
    Returns:
        dict: Budget allocation recommendations
    """
    # Default allocation percentages by room type
    allocations = {
        'living_room': {
            'flooring': 0.25,
            'furniture': 0.35,
            'lighting': 0.15,
            'decor': 0.15,
            'contingency': 0.10
        },
        'bedroom': {
            'flooring': 0.20,
            'furniture': 0.40,
            'lighting': 0.10,
            'decor': 0.20,
            'contingency': 0.10
        },
        'kitchen': {
            'flooring': 0.15,
            'cabinets': 0.35,
            'appliances': 0.25,
            'lighting': 0.15,
            'contingency': 0.10
        },
        'bathroom': {
            'flooring': 0.20,
            'fixtures': 0.35,
            'vanity': 0.20,
            'lighting': 0.15,
            'contingency': 0.10
        },
        'office': {
            'flooring': 0.20,
            'furniture': 0.40,
            'lighting': 0.15,
            'storage': 0.15,
            'contingency': 0.10
        }
    }
    
    allocation = allocations.get(room_type, allocations['living_room'])
    
    # Calculate dollar amounts
    budget_breakdown = {}
    for category, percentage in allocation.items():
        budget_breakdown[category] = {
            'percentage': percentage * 100,
            'amount': total_budget * percentage
        }
    
    # Add recommendations
    recommendations = []
    if total_budget < 5000:
        recommendations.append('Focus on essential items first')
        recommendations.append('Consider phased renovation')
    elif total_budget < 15000:
        recommendations.append('Good budget for quality materials')
        recommendations.append('Room for some custom features')
    else:
        recommendations.append('Excellent budget for premium finishes')
        recommendations.append('Consider hiring professional designer')
    
    return {
        'total_budget': total_budget,
        'allocation': budget_breakdown,
        'recommendations': recommendations
    }


def get_design_recommendations(room, budget=None, style=None):
    """
    Get comprehensive design recommendations for a room
    
    Args:
        room: Room object
        budget (float): Optional budget constraint
        style (str): Optional design style preference
    
    Returns:
        dict: Comprehensive recommendations
    """
    # Determine budget range
    if budget:
        if budget < 5000:
            budget_range = 'low'
        elif budget < 15000:
            budget_range = 'medium'
        elif budget < 50000:
            budget_range = 'high'
        else:
            budget_range = 'luxury'
    else:
        budget_range = 'medium'
    
    # Get style or use default
    design_style = style or room.design_style or 'modern'
    
    # Generate recommendations
    recommendations = {
        'color_palette': suggest_color_palette(room.room_type, design_style),
        'furniture_layout': suggest_furniture_layout(room),
        'materials': suggest_materials(room.room_type, budget_range, design_style),
        'budget_allocation': suggest_budget_allocation(budget or 10000, room.room_type) if budget else None
    }
    
    # Add general tips
    floor_area = room.get_floor_area()
    
    tips = []
    if floor_area < 100:
        tips.append('Use light colors to make the space feel larger')
        tips.append('Choose multi-functional furniture')
        tips.append('Maximize vertical storage')
    elif floor_area > 300:
        tips.append('Create distinct zones within the space')
        tips.append('Use area rugs to define areas')
        tips.append('Consider statement lighting fixtures')
    
    if room.height > 10:
        tips.append('Use vertical elements to draw the eye up')
        tips.append('Consider dramatic lighting')
    
    recommendations['tips'] = tips
    
    return recommendations


def suggest_lighting_plan(room, budget_range='medium'):
    """
    Suggest lighting plan based on room characteristics
    
    Args:
        room: Room object
        budget_range (str): Budget category
    
    Returns:
        dict: Lighting recommendations
    """
    floor_area = room.get_floor_area()
    
    # Calculate recommended lumens (20-30 lumens per sq ft for living spaces)
    target_lumens = floor_area * 25
    
    # Lighting layers
    plan = {
        'ambient_lighting': {
            'type': 'ceiling_fixture',
            'quantity': max(1, int(floor_area / 100)),
            'lumens_per_fixture': target_lumens / max(1, int(floor_area / 100))
        },
        'task_lighting': {
            'type': 'table_lamps',
            'quantity': 2 if floor_area > 150 else 1,
            'recommendation': 'Position near work/reading areas'
        },
        'accent_lighting': {
            'type': 'wall_sconces',
            'quantity': 2,
            'recommendation': 'Highlight architectural features'
        }
    }
    
    # Room-specific adjustments
    if room.room_type == 'kitchen':
        plan['task_lighting']['type'] = 'under_cabinet'
        plan['task_lighting']['recommendation'] = 'Illuminate work surfaces'
    elif room.room_type == 'bedroom':
        plan['ambient_lighting']['recommendation'] = 'Use dimmers for flexibility'
    elif room.room_type == 'bathroom':
        plan['task_lighting']['type'] = 'vanity_lights'
        plan['task_lighting']['recommendation'] = 'Flank mirror for even lighting'
    
    return plan


def suggest_window_treatments(room, privacy_level='medium'):
    """
    Suggest window treatment options
    
    Args:
        room: Room object
        privacy_level (str): Desired privacy (low, medium, high)
    
    Returns:
        dict: Window treatment recommendations
    """
    treatments = {
        'low': ['sheer_curtains', 'valances'],
        'medium': ['blinds', 'light_curtains', 'roman_shades'],
        'high': ['blackout_curtains', 'cellular_shades', 'shutters']
    }
    
    recommendations = {
        'options': treatments.get(privacy_level, treatments['medium']),
        'considerations': []
    }
    
    if room.room_type == 'bedroom':
        recommendations['considerations'].append('Blackout option for better sleep')
    elif room.room_type == 'living_room':
        recommendations['considerations'].append('Balance privacy with natural light')
    elif room.room_type == 'bathroom':
        recommendations['considerations'].append('Moisture-resistant materials')
    
    return recommendations


def calculate_priority_score(feature, room_type, budget):
    """
    Calculate priority score for a design feature
    
    Args:
        feature (str): Design feature
        room_type (str): Type of room
        budget (float): Available budget
    
    Returns:
        float: Priority score (0-10)
    """
    # Base scores for features
    base_scores = {
        'flooring': 9,
        'painting': 8,
        'lighting': 7,
        'furniture': 6,
        'decor': 4
    }
    
    score = base_scores.get(feature, 5)
    
    # Adjust based on room type
    if room_type == 'kitchen' and feature == 'flooring':
        score += 1
    elif room_type == 'bedroom' and feature == 'furniture':
        score += 1
    
    # Adjust based on budget
    if budget < 5000 and feature in ['decor', 'accent_wall']:
        score -= 2
    
    return min(10, max(0, score))