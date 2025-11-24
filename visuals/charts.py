"""
Chart generation utilities using matplotlib for the Interior Design Project
"""

import matplotlib.pyplot as plt
import numpy as np
from utils.constants import CHART_COLORS, CHART_DPI, CHART_FIGSIZE, OUTPUTS_DIR
import os


def setup_plot_style():
    """Configure matplotlib style settings"""
    plt.style.use('seaborn-v0_8-darkgrid')
    plt.rcParams['figure.facecolor'] = 'white'
    plt.rcParams['axes.facecolor'] = '#f8f9fa'
    plt.rcParams['font.size'] = 10


def plot_cost_breakdown(cost_data, room_name="Room", save=True):
    """
    Create a pie chart showing cost breakdown
    
    Args:
        cost_data (dict): Dictionary with cost categories and amounts
        room_name (str): Name of the room
        save (bool): Whether to save the chart
    
    Returns:
        str: Path to saved file or None
    """
    setup_plot_style()
    
    fig, ax = plt.subplots(figsize=CHART_FIGSIZE, dpi=CHART_DPI)
    
    # Extract data
    labels = []
    values = []
    
    for category, amount in cost_data.items():
        if amount > 0:  # Only include non-zero costs
            labels.append(category.replace('_', ' ').title())
            values.append(amount)
    
    if not values:
        print("No cost data to plot")
        return None
    
    # Create pie chart
    colors = CHART_COLORS[:len(values)]
    wedges, texts, autotexts = ax.pie(
        values,
        labels=labels,
        autopct='%1.1f%%',
        colors=colors,
        startangle=90,
        textprops={'fontsize': 9}
    )
    
    # Enhance appearance
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    
    ax.set_title(f'Cost Breakdown - {room_name}', fontsize=14, fontweight='bold', pad=20)
    
    # Add total cost annotation
    total = sum(values)
    plt.figtext(0.5, 0.02, f'Total Cost: ${total:,.2f}', 
                ha='center', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    
    # Save if requested
    if save:
        filepath = os.path.join(OUTPUTS_DIR, 'cost_breakdown.png')
        plt.savefig(filepath, dpi=CHART_DPI, bbox_inches='tight')
        print(f"Chart saved: {filepath}")
        plt.close()
        return filepath
    else:
        plt.show()
        return None


def plot_area_comparison(room, save=True):
    """
    Create a bar chart comparing different areas
    
    Args:
        room: Room object
        save (bool): Whether to save the chart
    
    Returns:
        str: Path to saved file or None
    """
    setup_plot_style()
    
    fig, ax = plt.subplots(figsize=CHART_FIGSIZE, dpi=CHART_DPI)
    
    # Calculate areas
    areas = {
        'Floor': room.get_floor_area(),
        'Walls': room.get_wall_area(),
        'Ceiling': room.get_ceiling_area(),
        'Total Surface': room.get_total_surface_area()
    }
    
    categories = list(areas.keys())
    values = list(areas.values())
    
    # Create bar chart
    bars = ax.bar(categories, values, color=CHART_COLORS[:len(categories)], 
                   edgecolor='black', linewidth=1.2, alpha=0.8)
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'{height:.1f} sq ft',
                ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    ax.set_ylabel('Area (Square Feet)', fontsize=11, fontweight='bold')
    ax.set_title(f'Area Comparison - {room.name}', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='y', alpha=0.3)
    
    # Room dimensions annotation
    dims_text = f'Dimensions: {room.length}\' × {room.width}\' × {room.height}\''
    plt.figtext(0.5, 0.02, dims_text, ha='center', fontsize=10)
    
    plt.tight_layout()
    
    # Save if requested
    if save:
        filepath = os.path.join(OUTPUTS_DIR, 'area_chart.png')
        plt.savefig(filepath, dpi=CHART_DPI, bbox_inches='tight')
        print(f"Chart saved: {filepath}")
        plt.close()
        return filepath
    else:
        plt.show()
        return None


def plot_budget_allocation(budget_data, total_budget, save=True):
    """
    Create a horizontal bar chart showing budget allocation
    
    Args:
        budget_data (dict): Budget allocation by category
        total_budget (float): Total budget amount
        save (bool): Whether to save the chart
    
    Returns:
        str: Path to saved file or None
    """
    setup_plot_style()
    
    fig, ax = plt.subplots(figsize=(10, 7), dpi=CHART_DPI)
    
    # Extract data
    categories = []
    amounts = []
    percentages = []
    
    for category, data in budget_data.items():
        if isinstance(data, dict) and 'amount' in data:
            categories.append(category.replace('_', ' ').title())
            amounts.append(data['amount'])
            percentages.append(data.get('percentage', 0))
        elif isinstance(data, (int, float)):
            categories.append(category.replace('_', ' ').title())
            amounts.append(data)
            percentages.append((data / total_budget) * 100 if total_budget > 0 else 0)
    
    # Sort by amount
    sorted_indices = np.argsort(amounts)[::-1]
    categories = [categories[i] for i in sorted_indices]
    amounts = [amounts[i] for i in sorted_indices]
    percentages = [percentages[i] for i in sorted_indices]
    
    # Create horizontal bar chart
    y_pos = np.arange(len(categories))
    bars = ax.barh(y_pos, amounts, color=CHART_COLORS[:len(categories)],
                   edgecolor='black', linewidth=1.2, alpha=0.8)
    
    # Add value labels
    for i, (bar, amount, pct) in enumerate(zip(bars, amounts, percentages)):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
                f' ${amount:,.0f} ({pct:.1f}%)',
                ha='left', va='center', fontsize=9, fontweight='bold')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(categories)
    ax.set_xlabel('Amount ($)', fontsize=11, fontweight='bold')
    ax.set_title('Budget Allocation by Category', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    
    # Total budget annotation
    plt.figtext(0.5, 0.02, f'Total Budget: ${total_budget:,.2f}',
                ha='center', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    
    # Save if requested
    if save:
        filepath = os.path.join(OUTPUTS_DIR, 'budget_allocation.png')
        plt.savefig(filepath, dpi=CHART_DPI, bbox_inches='tight')
        print(f"Chart saved: {filepath}")
        plt.close()
        return filepath
    else:
        plt.show()
        return None


def plot_material_comparison(material_costs, area, save=True):
    """
    Create a bar chart comparing material costs
    
    Args:
        material_costs (dict): Dictionary of materials and their costs
        area (float): Area being covered
        save (bool): Whether to save the chart
    
    Returns:
        str: Path to saved file or None
    """
    setup_plot_style()
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6), dpi=CHART_DPI)
    
    materials = list(material_costs.keys())
    total_costs = [material_costs[m]['total_cost'] for m in materials]
    cost_per_sqft = [material_costs[m]['cost_per_sqft'] for m in materials]
    
    # Format material names
    materials_formatted = [m.replace('_', ' ').title() for m in materials]
    
    # Chart 1: Total Cost
    bars1 = ax1.bar(materials_formatted, total_costs, color=CHART_COLORS[:len(materials)],
                    edgecolor='black', linewidth=1.2, alpha=0.8)
    
    for bar in bars1:
        height = bar.get_height()
        ax1.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:.0f}',
                ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    ax1.set_ylabel('Total Cost ($)', fontsize=11, fontweight='bold')
    ax1.set_title('Total Material Costs', fontsize=12, fontweight='bold')
    ax1.tick_params(axis='x', rotation=45)
    ax1.grid(axis='y', alpha=0.3)
    
    # Chart 2: Cost per Square Foot
    bars2 = ax2.bar(materials_formatted, cost_per_sqft, color=CHART_COLORS[:len(materials)],
                    edgecolor='black', linewidth=1.2, alpha=0.8)
    
    for bar in bars2:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:.2f}',
                ha='center', va='bottom', fontsize=9, fontweight='bold')
    
    ax2.set_ylabel('Cost per Sq Ft ($)', fontsize=11, fontweight='bold')
    ax2.set_title('Cost per Square Foot', fontsize=12, fontweight='bold')
    ax2.tick_params(axis='x', rotation=45)
    ax2.grid(axis='y', alpha=0.3)
    
    # Overall title
    fig.suptitle('Material Cost Comparison', fontsize=14, fontweight='bold', y=0.98)
    
    # Area annotation
    plt.figtext(0.5, 0.02, f'Area: {area:.1f} sq ft',
                ha='center', fontsize=10)
    
    plt.tight_layout()
    
    # Save if requested
    if save:
        filepath = os.path.join(OUTPUTS_DIR, 'material_comparison.png')
        plt.savefig(filepath, dpi=CHART_DPI, bbox_inches='tight')
        print(f"Chart saved: {filepath}")
        plt.close()
        return filepath
    else:
        plt.show()
        return None


def plot_timeline_chart(timeline_data, save=True):
    """
    Create a Gantt-style timeline chart for project tasks
    
    Args:
        timeline_data (dict): Dictionary with task names and hours
        save (bool): Whether to save the chart
    
    Returns:
        str: Path to saved file or None
    """
    setup_plot_style()
    
    fig, ax = plt.subplots(figsize=(10, 6), dpi=CHART_DPI)
    
    tasks = list(timeline_data.keys())
    hours = list(timeline_data.values())
    
    # Format task names
    tasks_formatted = [t.replace('_', ' ').title() for t in tasks]
    
    # Create horizontal bar chart
    y_pos = np.arange(len(tasks))
    bars = ax.barh(y_pos, hours, color=CHART_COLORS[:len(tasks)],
                   edgecolor='black', linewidth=1.2, alpha=0.8)
    
    # Add hour labels
    for bar in bars:
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
                f' {width:.1f} hrs',
                ha='left', va='center', fontsize=9, fontweight='bold')
    
    ax.set_yticks(y_pos)
    ax.set_yticklabels(tasks_formatted)
    ax.set_xlabel('Time (Hours)', fontsize=11, fontweight='bold')
    ax.set_title('Project Timeline Estimate', fontsize=14, fontweight='bold', pad=20)
    ax.grid(axis='x', alpha=0.3)
    
    # Total time annotation
    total_hours = sum(hours)
    total_days = np.ceil(total_hours / 8)
    plt.figtext(0.5, 0.02, f'Total Time: {total_hours:.1f} hours (~{total_days:.0f} days)',
                ha='center', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    
    # Save if requested
    if save:
        filepath = os.path.join(OUTPUTS_DIR, 'timeline_chart.png')
        plt.savefig(filepath, dpi=CHART_DPI, bbox_inches='tight')
        print(f"Chart saved: {filepath}")
        plt.close()
        return filepath
    else:
        plt.show()
        return None


def plot_room_dimensions_3d(room, save=True):
    """
    Create a 3D visualization of room dimensions
    
    Args:
        room: Room object
        save (bool): Whether to save the chart
    
    Returns:
        str: Path to saved file or None
    """
    setup_plot_style()
    
    fig = plt.figure(figsize=(10, 8), dpi=CHART_DPI)
    ax = fig.add_subplot(111, projection='3d')
    
    # Define room corners
    length, width, height = room.length, room.width, room.height
    
    # Draw room edges
    # Bottom face
    ax.plot([0, length], [0, 0], [0, 0], 'k-', linewidth=2)
    ax.plot([length, length], [0, width], [0, 0], 'k-', linewidth=2)
    ax.plot([length, 0], [width, width], [0, 0], 'k-', linewidth=2)
    ax.plot([0, 0], [width, 0], [0, 0], 'k-', linewidth=2)
    
    # Top face
    ax.plot([0, length], [0, 0], [height, height], 'k-', linewidth=2)
    ax.plot([length, length], [0, width], [height, height], 'k-', linewidth=2)
    ax.plot([length, 0], [width, width], [height, height], 'k-', linewidth=2)
    ax.plot([0, 0], [width, 0], [height, height], 'k-', linewidth=2)
    
    # Vertical edges
    ax.plot([0, 0], [0, 0], [0, height], 'k-', linewidth=2)
    ax.plot([length, length], [0, 0], [0, height], 'k-', linewidth=2)
    ax.plot([length, length], [width, width], [0, height], 'k-', linewidth=2)
    ax.plot([0, 0], [width, width], [0, height], 'k-', linewidth=2)
    
    # Labels
    ax.set_xlabel('Length (ft)', fontsize=11, fontweight='bold')
    ax.set_ylabel('Width (ft)', fontsize=11, fontweight='bold')
    ax.set_zlabel('Height (ft)', fontsize=11, fontweight='bold')
    ax.set_title(f'3D Room Dimensions - {room.name}', fontsize=14, fontweight='bold', pad=20)
    
    # Set equal aspect ratio
    max_dim = max(length, width, height)
    ax.set_xlim([0, max_dim])
    ax.set_ylim([0, max_dim])
    ax.set_zlim([0, max_dim])
    
    plt.tight_layout()
    
    # Save if requested
    if save:
        filepath = os.path.join(OUTPUTS_DIR, 'room_3d_view.png')
        plt.savefig(filepath, dpi=CHART_DPI, bbox_inches='tight')
        print(f"Chart saved: {filepath}")
        plt.close()
        return filepath
    else:
        plt.show()
        return None