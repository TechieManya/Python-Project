"""
Interior Design Project - Main Application
A comprehensive tool for room planning, cost estimation, and design visualization
"""

import sys
import os
from datetime import datetime

# Import core modules
from core.room import Room
from core.calculations import (
    calculate_total_cost,
    calculate_flooring_cost,
    calculate_painting_cost,
    calculate_project_timeline,
    compare_material_costs,
    calculate_budget_distribution,
    estimate_paint_quantity
)
from core.suggestions import (
    suggest_color_palette,
    suggest_furniture_layout,
    suggest_materials,
    suggest_budget_allocation,
    get_design_recommendations
)
from core.layout_engine import (
    LayoutEngine,
    generate_room_layout,
    optimize_layout
)

# Import utilities
from utils.constants import (
    ROOM_TYPES,
    DESIGN_STYLES,
    MATERIAL_CATEGORIES,
    SUCCESS_MESSAGES,
    APP_NAME,
    APP_VERSION
)
from utils.input_validation import (
    validate_dimension,
    validate_room_type,
    validate_design_style,
    validate_budget,
    get_validated_input,
    validate_menu_choice
)
from utils.file_manager import (
    ensure_directories,
    save_json_file,
    export_room_data,
    save_report,
    append_to_log
)

# Import visualization modules
from visuals.charts import (
    plot_cost_breakdown,
    plot_area_comparison,
    plot_budget_allocation,
    plot_material_comparison,
    plot_timeline_chart
)
from visuals.ascii_layout import (
    generate_ascii_room,
    draw_furniture_layout,
    create_floor_plan,
    generate_report_header
)


class InteriorDesignApp:
    """Main application class for the Interior Design Planner"""
    
    def __init__(self):
        """Initialize the application"""
        self.current_room = None
        self.rooms = []
        self.layout_engine = None
        ensure_directories()
        self.log_activity("Application started")
    
    def log_activity(self, message):
        """Log activity to history file"""
        append_to_log(message)
    
    def clear_screen(self):
        """Clear the console screen"""
        os.system('cls' if os.name == 'nt' else 'clear')
    
    def display_header(self):
        """Display application header"""
        print("\n" + "="*70)
        print(f"{APP_NAME} v{APP_VERSION}".center(70))
        print("="*70)
        if self.current_room:
            print(f"Current Room: {self.current_room.name} ({self.current_room.room_type})".center(70))
            print("="*70)
        print()
    
    def main_menu(self):
        """Display and handle main menu"""
        while True:
            self.clear_screen()
            self.display_header()
            
            print("MAIN MENU")
            print("-" * 40)
            print("1. Create New Room")
            print("2. View Room Details")
            print("3. Calculate Costs")
            print("4. Generate Layout")
            print("5. Get Design Recommendations")
            print("6. Create Visualizations")
            print("7. Generate Reports")
            print("8. Manage Rooms")
            print("9. Exit")
            print("-" * 40)
            
            choice = input("\nEnter your choice (1-9): ").strip()
            
            if choice == '1':
                self.create_room()
            elif choice == '2':
                self.view_room_details()
            elif choice == '3':
                self.calculate_costs_menu()
            elif choice == '4':
                self.generate_layout_menu()
            elif choice == '5':
                self.design_recommendations()
            elif choice == '6':
                self.create_visualizations()
            elif choice == '7':
                self.generate_reports()
            elif choice == '8':
                self.manage_rooms()
            elif choice == '9':
                self.exit_application()
                break
            else:
                print("\nInvalid choice. Please try again.")
                input("Press Enter to continue...")
    
    def create_room(self):
        """Create a new room"""
        self.clear_screen()
        self.display_header()
        
        print("CREATE NEW ROOM")
        print("-" * 40)
        
        # Get room name
        name = input("Room name: ").strip() or "Untitled Room"
        
        # Get room type
        print(f"\nAvailable room types: {', '.join(ROOM_TYPES)}")
        room_type = get_validated_input(
            "Room type: ",
            validate_room_type
        )
        
        # Get dimensions
       # Get dimensions with manual validation
        print("\nEnter room dimensions:")
        
        while True:
            try:
                length_input = input("Length (feet): ").strip()
                if not length_input:
                    print("  Error: Length cannot be empty.")
                    continue
                length = float(length_input)
                if length <= 0:
                    print("  Error: Length must be greater than 0.")
                    continue
                break
            except ValueError:
                print("  Error: Please enter a valid number.")
        
        while True:
            try:
                width_input = input("Width (feet): ").strip()
                if not width_input:
                    print("  Error: Width cannot be empty.")
                    continue
                width = float(width_input)
                if width <= 0:
                    print("  Error: Width must be greater than 0.")
                    continue
                break
            except ValueError:
                print("  Error: Please enter a valid number.")
        
        while True:
            try:
                height_input = input("Height (feet): ").strip()
                if not height_input:
                    print("  Error: Height cannot be empty.")
                    continue
                height = float(height_input)
                if height <= 0:
                    print("  Error: Height must be greater than 0.")
                    continue
                break
            except ValueError:
                print("  Error: Please enter a valid number.")
        # Create room
        room = Room(length, width, height, room_type, name)
        
        # Optional: Set design style
        print(f"\nAvailable styles: {', '.join(DESIGN_STYLES)}")
        set_style = input("Set design style? (y/n): ").strip().lower()
        if set_style == 'y':
            style = get_validated_input(
                "Design style: ",
                validate_design_style
            )
            room.set_design_style(style)
        
        # Optional: Set flooring
        print(f"\nFlooring options: {', '.join(MATERIAL_CATEGORIES['flooring'])}")
        set_flooring = input("Set flooring type? (y/n): ").strip().lower()
        if set_flooring == 'y':
            flooring = input("Flooring type: ").strip()
            room.set_flooring(flooring)
        
        self.current_room = room
        self.rooms.append(room)
        
        print(f"\n{SUCCESS_MESSAGES['room_created']}")
        print(f"\n{room}")
        
        self.log_activity(f"Created room: {room.name}")
        input("\nPress Enter to continue...")
    
    def view_room_details(self):
        """View current room details"""
        if not self.current_room:
            print("\nNo room selected. Please create a room first.")
            input("Press Enter to continue...")
            return
        
        self.clear_screen()
        self.display_header()
        
        print("ROOM DETAILS")
        print("-" * 40)
        print(self.current_room)
        print("\nAreas:")
        print(f"  Floor: {self.current_room.get_floor_area():.2f} sq ft")
        print(f"  Walls: {self.current_room.get_wall_area():.2f} sq ft")
        print(f"  Ceiling: {self.current_room.get_ceiling_area():.2f} sq ft")
        print(f"  Total Surface: {self.current_room.get_total_surface_area():.2f} sq ft")
        print(f"  Volume: {self.current_room.get_volume():.2f} cu ft")
        
        if self.current_room.design_style:
            print(f"\nDesign Style: {self.current_room.design_style}")
        if self.current_room.flooring_type:
            print(f"Flooring: {self.current_room.flooring_type}")
        if self.current_room.wall_finish:
            print(f"Wall Finish: {self.current_room.wall_finish}")
        
        if self.current_room.features:
            print(f"\nFeatures: {', '.join(self.current_room.features)}")
        
        if self.current_room.furniture:
            print(f"\nFurniture ({len(self.current_room.furniture)} items):")
            for item in self.current_room.furniture:
                print(f"  - {item.get('name', 'Unknown')}")
        
        # Display ASCII layout
        print("\n" + generate_ascii_room(self.current_room, show_dimensions=False))
        
        input("\nPress Enter to continue...")
    
    def calculate_costs_menu(self):
        """Cost calculation menu"""
        if not self.current_room:
            print("\nNo room selected. Please create a room first.")
            input("Press Enter to continue...")
            return
        
        while True:
            self.clear_screen()
            self.display_header()
            
            print("COST CALCULATIONS")
            print("-" * 40)
            print("1. Calculate Flooring Cost")
            print("2. Calculate Painting Cost")
            print("3. Calculate Total Project Cost")
            print("4. Compare Material Costs")
            print("5. Estimate Paint Quantity")
            print("6. Calculate Project Timeline")
            print("7. Back to Main Menu")
            print("-" * 40)
            
            choice = input("\nEnter your choice (1-7): ").strip()
            
            if choice == '1':
                self.calculate_flooring_cost()
            elif choice == '2':
                self.calculate_painting_cost()
            elif choice == '3':
                self.calculate_total_project_cost()
            elif choice == '4':
                self.compare_materials()
            elif choice == '5':
                self.estimate_paint()
            elif choice == '6':
                self.calculate_timeline()
            elif choice == '7':
                break
            else:
                print("\nInvalid choice.")
                input("Press Enter to continue...")
    
    def calculate_flooring_cost(self):
        """Calculate flooring costs"""
        print("\n" + "="*40)
        print("FLOORING COST CALCULATION")
        print("="*40)
        
        print(f"\nAvailable materials: {', '.join(MATERIAL_CATEGORIES['flooring'])}")
        material = input("Material type: ").strip() or 'hardwood'
        
        include_labor = input("Include labor costs? (y/n): ").strip().lower() == 'y'
        
        costs = calculate_flooring_cost(
            self.current_room.length,
            self.current_room.width,
            material,
            include_labor
        )
        
        print(f"\nFlooring Cost Breakdown:")
        print(f"  Area: {costs['area']:.2f} sq ft")
        print(f"  Material Cost: ${costs['material_cost']:,.2f}")
        print(f"  Labor Cost: ${costs['labor_cost']:,.2f}")
        print(f"  Subtotal: ${costs['subtotal']:,.2f}")
        print(f"  Tax: ${costs['tax']:,.2f}")
        print(f"  TOTAL: ${costs['total']:,.2f}")
        
        self.log_activity(f"Calculated flooring cost: ${costs['total']:.2f}")
        input("\nPress Enter to continue...")
    
    def calculate_painting_cost(self):
        """Calculate painting costs"""
        print("\n" + "="*40)
        print("PAINTING COST CALCULATION")
        print("="*40)
        
        openings = float(input("\nTotal area of doors/windows (sq ft): ").strip() or 0)
        include_labor = input("Include labor costs? (y/n): ").strip().lower() == 'y'
        
        costs = calculate_painting_cost(
            self.current_room.length,
            self.current_room.width,
            self.current_room.height,
            openings,
            include_labor
        )
        
        print(f"\nPainting Cost Breakdown:")
        print(f"  Wall Area: {costs['area']:.2f} sq ft")
        print(f"  Material Cost: ${costs['material_cost']:,.2f}")
        print(f"  Labor Cost: ${costs['labor_cost']:,.2f}")
        print(f"  Subtotal: ${costs['subtotal']:,.2f}")
        print(f"  Tax: ${costs['tax']:,.2f}")
        print(f"  TOTAL: ${costs['total']:,.2f}")
        
        self.log_activity(f"Calculated painting cost: ${costs['total']:.2f}")
        input("\nPress Enter to continue...")
    
    def calculate_total_project_cost(self):
        """Calculate total project costs"""
        print("\n" + "="*40)
        print("TOTAL PROJECT COST")
        print("="*40)
        
        # Ensure room has flooring and wall finish set
        if not self.current_room.flooring_type:
            self.current_room.set_flooring('hardwood')
        if not self.current_room.wall_finish:
            self.current_room.set_wall_finish('paint')
        
        # Optional features
        print("\nAvailable features: high_ceiling, custom_lighting, built_in_storage")
        features_input = input("Enter features (comma-separated, or press Enter to skip): ").strip()
        features = [f.strip() for f in features_input.split(',')] if features_input else []
        
        costs = calculate_total_cost(self.current_room, {}, features)
        
        print(f"\nTotal Project Cost Breakdown:")
        print(f"  Material Total: ${costs['material_total']:,.2f}")
        print(f"  Labor Total: ${costs['labor_total']:,.2f}")
        print(f"  Feature Multiplier: {costs['feature_multiplier']:.2f}x")
        print(f"  Subtotal: ${costs['subtotal']:,.2f}")
        print(f"  Tax: ${costs['tax']:,.2f}")
        print(f"  GRAND TOTAL: ${costs['grand_total']:,.2f}")
        
        self.current_room.total_cost = costs['grand_total']
        
        self.log_activity(f"Calculated total project cost: ${costs['grand_total']:.2f}")
        input("\nPress Enter to continue...")
    
    def compare_materials(self):
        """Compare material costs"""
        print("\n" + "="*40)
        print("MATERIAL COST COMPARISON")
        print("="*40)
        
        area = self.current_room.get_floor_area()
        materials = ['hardwood', 'tile', 'carpet', 'laminate', 'vinyl']
        
        comparison = compare_material_costs(area, materials)
        
        print(f"\nMaterial Comparison for {area:.2f} sq ft:")
        print("-" * 40)
        for material, data in comparison['comparisons'].items():
            print(f"{material.title():15} ${data['total_cost']:8,.2f}  (${data['cost_per_sqft']:.2f}/sq ft)")
        
        print(f"\nCheapest: {comparison['cheapest'].title()}")
        print(f"Most Expensive: {comparison['most_expensive'].title()}")
        print(f"Price Range: ${comparison['price_range']['min']:,.2f} - ${comparison['price_range']['max']:,.2f}")
        
        input("\nPress Enter to continue...")
    
    def estimate_paint(self):
        """Estimate paint quantity"""
        print("\n" + "="*40)
        print("PAINT QUANTITY ESTIMATE")
        print("="*40)
        
        wall_area = self.current_room.get_wall_area()
        coats = int(input("\nNumber of coats (default 2): ").strip() or 2)
        
        estimate = estimate_paint_quantity(wall_area, coats)
        
        print(f"\nPaint Requirements:")
        print(f"  Wall Area: {estimate['wall_area']:.2f} sq ft")
        print(f"  Coats: {estimate['coats']}")
        print(f"  Gallons Needed: {estimate['gallons_needed']:.0f}")
        print(f"  Coverage: {estimate['coverage_per_gallon']} sq ft per gallon")
        
        input("\nPress Enter to continue...")
    
    def calculate_timeline(self):
        """Calculate project timeline"""
        print("\n" + "="*40)
        print("PROJECT TIMELINE")
        print("="*40)
        
        tasks_input = input("\nTasks (comma-separated, e.g., flooring,painting): ").strip()
        tasks = [t.strip() for t in tasks_input.split(',')] if tasks_input else ['flooring', 'painting']
        
        timeline = calculate_project_timeline(self.current_room, tasks)
        
        print(f"\nTimeline Estimate:")
        print(f"  Total Hours: {timeline['total_hours']:.1f}")
        print(f"  Estimated Days: {timeline['estimated_days']:.0f}")
        print(f"\nTask Breakdown:")
        for task, hours in timeline['task_breakdown'].items():
            print(f"  {task.title()}: {hours:.1f} hours")
        
        input("\nPress Enter to continue...")
    
    def generate_layout_menu(self):
        """Layout generation menu"""
        if not self.current_room:
            print("\nNo room selected. Please create a room first.")
            input("Press Enter to continue...")
            return
        
        self.clear_screen()
        self.display_header()
        
        print("LAYOUT GENERATION")
        print("-" * 40)
        print("1. Generate Default Layout")
        print("2. Add Custom Furniture")
        print("3. Optimize Layout")
        print("4. View Current Layout")
        print("5. Clear Layout")
        print("6. Back")
        print("-" * 40)
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        if choice == '1':
            self.generate_default_layout()
        elif choice == '2':
            self.add_custom_furniture()
        elif choice == '3':
            self.optimize_current_layout()
        elif choice == '4':
            self.view_current_layout()
        elif choice == '5':
            self.clear_layout()
        
        if choice != '6':
            input("\nPress Enter to continue...")
    
    def generate_default_layout(self):
        """Generate default room layout"""
        self.layout_engine = generate_room_layout(self.current_room)
        
        print("\n" + self.layout_engine.get_ascii_layout())
        
        # Validate layout
        validation = self.layout_engine.validate_layout()
        print("\nLayout Validation:")
        print(f"  Valid: {'Yes' if validation['is_valid'] else 'No'}")
        print(f"  Circulation: {validation['circulation_info']['circulation_percentage']:.1f}%")
        
        if validation['issues']:
            print("\n  Issues:")
            for issue in validation['issues']:
                print(f"    - {issue}")
        
        if validation['recommendations']:
            print("\n  Recommendations:")
            for rec in validation['recommendations']:
                print(f"    - {rec}")
        
        self.log_activity("Generated default layout")
    
    def add_custom_furniture(self):
        """Add custom furniture to layout"""
        if not self.layout_engine:
            self.layout_engine = LayoutEngine(self.current_room)
        
        print("\n" + "="*40)
        print("ADD CUSTOM FURNITURE")
        print("="*40)
        
        name = input("\nFurniture name: ").strip()
        length = float(input("Length (feet): ").strip())
        width = float(input("Width (feet): ").strip())
        
        auto_place = input("Auto-place? (y/n): ").strip().lower() == 'y'
        
        if auto_place:
            success = self.layout_engine.add_furniture(name, length, width)
        else:
            x = float(input("X position: ").strip())
            y = float(input("Y position: ").strip())
            success = self.layout_engine.add_furniture(name, length, width, x, y)
        
        if success:
            print(f"\n✓ Added {name} successfully!")
            print("\n" + self.layout_engine.get_ascii_layout())
        else:
            print(f"\n✗ Could not add {name}")
    
    def optimize_current_layout(self):
        """Optimize furniture layout"""
        if not self.layout_engine:
            print("\nNo layout to optimize. Generate a layout first.")
            return
        
        furniture_list = [(f.name, f.length, f.width) for f in self.layout_engine.furniture_items]
        
        if not furniture_list:
            print("\nNo furniture to optimize.")
            return
        
        print("\nOptimizing layout...")
        self.layout_engine = optimize_layout(self.current_room, furniture_list)
        
        print("\n" + self.layout_engine.get_ascii_layout())
        print("\n✓ Layout optimized!")
        self.log_activity("Optimized layout")
    
    def view_current_layout(self):
        """View current layout"""
        if not self.layout_engine:
            print("\nNo layout generated yet.")
            return
        
        print("\n" + self.layout_engine.get_ascii_layout())
    
    def clear_layout(self):
        """Clear current layout"""
        if self.layout_engine:
            self.layout_engine.clear_furniture()
            print("\n✓ Layout cleared!")
        else:
            print("\nNo layout to clear.")
    
    def design_recommendations(self):
        """Get design recommendations"""
        if not self.current_room:
            print("\nNo room selected. Please create a room first.")
            input("Press Enter to continue...")
            return
        
        self.clear_screen()
        self.display_header()
        
        print("DESIGN RECOMMENDATIONS")
        print("-" * 40)
        
        budget_input = input("\nEnter budget (or press Enter to skip): $").strip()
        budget = float(budget_input) if budget_input else None
        
        style = self.current_room.design_style or 'modern'
        
        recommendations = get_design_recommendations(self.current_room, budget, style)
        
        # Color Palette
        print("\n" + "="*40)
        print("COLOR PALETTE")
        print("="*40)
        palette = recommendations['color_palette']
        print(f"Style: {palette.get('description', 'N/A')}")
        print(f"  Primary: {palette['primary']}")
        print(f"  Secondary: {palette['secondary']}")
        print(f"  Accent: {palette['accent']}")
        print(f"  Suggestion: {palette.get('suggestion', 'N/A')}")
        
        # Materials
        print("\n" + "="*40)
        print("MATERIAL SUGGESTIONS")
        print("="*40)
        materials = recommendations['materials']
        print(f"Flooring: {', '.join(materials['flooring'])}")
        print(f"Wall Finish: {', '.join(materials['wall_finish'])}")
        if 'priorities' in materials:
            print(f"Priorities: {', '.join(materials['priorities'])}")
        
        # Furniture Layout
        print("\n" + "="*40)
        print("FURNITURE LAYOUT")
        print("="*40)
        layout = recommendations['furniture_layout']
        print(f"Layout Type: {layout['layout_type']}")
        print(f"Description: {layout['description']}")
        print(f"Essential Items: {', '.join(layout['furniture_items'])}")
        
        # Budget Allocation
        if recommendations['budget_allocation']:
            print("\n" + "="*40)
            print("BUDGET ALLOCATION")
            print("="*40)
            allocation = recommendations['budget_allocation']['allocation']
            for category, data in allocation.items():
                print(f"  {category.title():15} ${data['amount']:8,.2f} ({data['percentage']:.1f}%)")
        
        # Tips
        if recommendations['tips']:
            print("\n" + "="*40)
            print("DESIGN TIPS")
            print("="*40)
            for tip in recommendations['tips']:
                print(f"  • {tip}")
        
        self.log_activity("Generated design recommendations")
        input("\nPress Enter to continue...")
    
    def create_visualizations(self):
        """Create visual charts"""
        if not self.current_room:
            print("\nNo room selected. Please create a room first.")
            input("Press Enter to continue...")
            return
        
        self.clear_screen()
        self.display_header()
        
        print("CREATE VISUALIZATIONS")
        print("-" * 40)
        print("1. Area Comparison Chart")
        print("2. Cost Breakdown Chart")
        print("3. Budget Allocation Chart")
        print("4. Material Comparison Chart")
        print("5. Timeline Chart")
        print("6. Back")
        print("-" * 40)
        
        choice = input("\nEnter your choice (1-6): ").strip()
        
        try:
            if choice == '1':
                plot_area_comparison(self.current_room)
                print("\n✓ Area chart created!")
            elif choice == '2':
                costs = self.current_room.get_cost_breakdown()
                if costs['grand_total'] > 0:
                    plot_cost_breakdown(costs['materials'], self.current_room.name)
                    print("\n✓ Cost breakdown chart created!")
                else:
                    print("\nNo cost data available. Calculate costs first.")
            elif choice == '3':
                budget = float(input("\nEnter total budget: $").strip())
                allocation = calculate_budget_distribution(budget, self.current_room.room_type)
                plot_budget_allocation(allocation, budget)
                print("\n✓ Budget allocation chart created!")
            elif choice == '4':
                area = self.current_room.get_floor_area()
                materials = ['hardwood', 'tile', 'carpet', 'laminate']
                comparison = compare_material_costs(area, materials)
                plot_material_comparison(comparison['comparisons'], area)
                print("\n✓ Material comparison chart created!")
            elif choice == '5':
                timeline = calculate_project_timeline(self.current_room)
                plot_timeline_chart(timeline['task_breakdown'])
                print("\n✓ Timeline chart created!")
        except Exception as e:
            print(f"\nError creating visualization: {str(e)}")
        
        if choice != '6':
            input("\nPress Enter to continue...")
    
    def generate_reports(self):
        """Generate text reports"""
        if not self.current_room:
            print("\nNo room selected. Please create a room first.")
            input("Press Enter to continue...")
            return
        
        self.clear_screen()
        self.display_header()
        
        print("GENERATE REPORTS")
        print("-" * 40)
        
        # Generate comprehensive report
        report_lines = []
        report_lines.append(generate_report_header(self.current_room))
        
        # Cost breakdown
        if self.current_room.total_cost > 0:
            report_lines.append("\nCOST BREAKDOWN")
            report_lines.append("="*70)
            costs = self.current_room.get_cost_breakdown()
            report_lines.append(f"Material Costs: ${costs['material_total']:,.2f}")
            report_lines.append(f"Labor Costs: ${costs['labor_total']:,.2f}")
            report_lines.append(f"TOTAL: ${costs['grand_total']:,.2f}")
        
        # Layout info
        if self.layout_engine:
            report_lines.append("\n\nFURNITURE LAYOUT")
            report_lines.append("="*70)
            report_lines.append(self.layout_engine.get_ascii_layout())
        
        report_content = '\n'.join(report_lines)
        
        # Save report
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"room_report_{timestamp}.txt"
        
        if save_report(filename, report_content):
            print(f"\n✓ Report saved: reports/outputs/{filename}")
        else:
            print("\n✗ Error saving report")
        
        # Export room data
        export_room_data(self.current_room)
        print("✓ Room data exported to JSON")
        
        self.log_activity(f"Generated report: {filename}")
        input("\nPress Enter to continue...")
    
    def manage_rooms(self):
        """Manage multiple rooms"""
        if not self.rooms:
            print("\nNo rooms created yet.")
            input("Press Enter to continue...")
            return
        
        self.clear_screen()
        self.display_header()
        
        print("MANAGE ROOMS")
        print("-" * 40)
        
        for i, room in enumerate(self.rooms, 1):
            current_marker = " *" if room == self.current_room else ""
            print(f"{i}. {room.name} ({room.room_type}) - {room.get_floor_area():.1f} sq ft{current_marker}")
        
        print(f"\n{len(self.rooms)} room(s) total")
        print("\nOptions:")
        print("  Enter number to switch rooms")
        print("  Press Enter to go back")
        
        choice = input("\nChoice: ").strip()
        
        if choice.isdigit():
            idx = int(choice) - 1
            if 0 <= idx < len(self.rooms):
                self.current_room = self.rooms[idx]
                self.layout_engine = None  # Reset layout engine
                print(f"\n✓ Switched to {self.current_room.name}")
                self.log_activity(f"Switched to room: {self.current_room.name}")
        
        input("\nPress Enter to continue...")
    
    def exit_application(self):
        """Exit the application"""
        print("\nSaving data...")
        
        # Save all rooms
        rooms_data = [room.to_dict() for room in self.rooms]
        save_json_file('data/saved_rooms.json', rooms_data)
        
        self.log_activity("Application closed")
        
        print("\n" + "="*70)
        print(f"Thank you for using {APP_NAME}!".center(70))
        print("="*70)
        print()


def main():
    """Main entry point"""
    app = InteriorDesignApp()
    
    try:
        app.main_menu()
    except KeyboardInterrupt:
        print("\n\nApplication interrupted by user.")
        app.exit_application()
    except Exception as e:
        print(f"\n\nAn error occurred: {str(e)}")
        app.log_activity(f"Error: {str(e)}")
        input("Press Enter to exit...")


if __name__ == "__main__":
    main()