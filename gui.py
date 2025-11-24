"""
Interior Design Project - Tkinter GUI Application
A graphical user interface for room planning, cost estimation, and design visualization
"""

import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext, filedialog
from datetime import datetime
import matplotlib.pyplot as plt
from matplotlib.backends.backend_tkagg import FigureCanvasTkAgg

# Import core modules
from core.room import Room
from core.calculations import (
    calculate_total_cost,
    calculate_flooring_cost,
    calculate_painting_cost,
    calculate_project_timeline,
    compare_material_costs,
    estimate_paint_quantity
)
from core.suggestions import (
    suggest_color_palette,
    suggest_furniture_layout,
    suggest_materials,
    get_design_recommendations
)
from core.layout_engine import (
    LayoutEngine,
    generate_room_layout
)

# Import utilities
from utils.constants import (
    ROOM_TYPES,
    DESIGN_STYLES,
    MATERIAL_CATEGORIES,
    APP_NAME,
    APP_VERSION
)
from utils.file_manager import (
    ensure_directories,
    export_room_data,
    save_report
)

# Import visualization modules
from visuals.ascii_layout import generate_ascii_room, generate_report_header


class InteriorDesignGUI:
    """Main GUI Application"""
    
    def __init__(self, root):
        """Initialize the GUI"""
        self.root = root
        self.root.title(f"{APP_NAME} v{APP_VERSION}")
        self.root.geometry("1000x700")
        self.root.resizable(True, True)
        
        # Application data
        self.current_room = None
        self.rooms = []
        self.layout_engine = None
        
        # Ensure directories exist
        ensure_directories()
        
        # Create GUI
        self.create_menu_bar()
        self.create_widgets()
        
        # Status bar
        self.status_var = tk.StringVar(value="Ready")
        self.create_status_bar()
    
    def create_menu_bar(self):
        """Create menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="New Room", command=self.show_create_room)
        file_menu.add_command(label="Export Room", command=self.export_room)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Tools menu
        tools_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Tools", menu=tools_menu)
        tools_menu.add_command(label="Calculate Costs", command=self.show_cost_calculator)
        tools_menu.add_command(label="Generate Layout", command=self.show_layout_generator)
        tools_menu.add_command(label="Design Recommendations", command=self.show_recommendations)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
    
    def create_widgets(self):
        """Create main widgets"""
        # Main container
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Left panel - Controls
        left_panel = ttk.LabelFrame(main_frame, text="Controls", padding="10")
        left_panel.grid(row=0, column=0, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), padx=(0, 5))
        
        # Room creation section
        ttk.Label(left_panel, text="Quick Room Setup", font=('Arial', 10, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 10))
        
        ttk.Button(left_panel, text="Create New Room", command=self.show_create_room, width=20).grid(row=1, column=0, columnspan=2, pady=5)
        
        ttk.Separator(left_panel, orient='horizontal').grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Action buttons
        ttk.Label(left_panel, text="Actions", font=('Arial', 10, 'bold')).grid(row=3, column=0, columnspan=2, pady=(0, 10))
        
        ttk.Button(left_panel, text="View Details", command=self.show_room_details, width=20).grid(row=4, column=0, columnspan=2, pady=2)
        ttk.Button(left_panel, text="Calculate Costs", command=self.show_cost_calculator, width=20).grid(row=5, column=0, columnspan=2, pady=2)
        ttk.Button(left_panel, text="Generate Layout", command=self.show_layout_generator, width=20).grid(row=6, column=0, columnspan=2, pady=2)
        ttk.Button(left_panel, text="Get Recommendations", command=self.show_recommendations, width=20).grid(row=7, column=0, columnspan=2, pady=2)
        ttk.Button(left_panel, text="Create Report", command=self.generate_report, width=20).grid(row=8, column=0, columnspan=2, pady=2)
        
        ttk.Separator(left_panel, orient='horizontal').grid(row=9, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=10)
        
        # Current room info
        ttk.Label(left_panel, text="Current Room", font=('Arial', 10, 'bold')).grid(row=10, column=0, columnspan=2, pady=(0, 5))
        
        self.room_info_label = ttk.Label(left_panel, text="No room selected", wraplength=180)
        self.room_info_label.grid(row=11, column=0, columnspan=2, pady=5)
        
        # Right panel - Output area
        right_panel = ttk.LabelFrame(main_frame, text="Output", padding="10")
        right_panel.grid(row=0, column=1, rowspan=2, sticky=(tk.W, tk.E, tk.N, tk.S))
        right_panel.columnconfigure(0, weight=1)
        right_panel.rowconfigure(0, weight=1)
        
        # Text output area
        self.output_text = scrolledtext.ScrolledText(right_panel, wrap=tk.WORD, width=70, height=30, font=('Courier', 9))
        self.output_text.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Welcome message
        self.display_welcome()
    
    def create_status_bar(self):
        """Create status bar"""
        status_bar = ttk.Label(self.root, textvariable=self.status_var, relief=tk.SUNKEN, anchor=tk.W)
        status_bar.grid(row=1, column=0, sticky=(tk.W, tk.E))
    
    def display_welcome(self):
        """Display welcome message"""
        welcome = f"""
{'='*70}
{APP_NAME} v{APP_VERSION}
{'='*70}

Welcome to the Interior Design Planning Tool!

Get started by creating a new room using the "Create New Room" button
on the left panel.

Features:
  • Create and manage multiple rooms
  • Calculate renovation costs
  • Generate furniture layouts
  • Get design recommendations
  • Export reports and visualizations

{'='*70}
"""
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, welcome)
    
    def update_status(self, message):
        """Update status bar"""
        self.status_var.set(message)
        self.root.update_idletasks()
    
    def update_room_info(self):
        """Update room info label"""
        if self.current_room:
            info = f"{self.current_room.name}\n"
            info += f"Type: {self.current_room.room_type.replace('_', ' ').title()}\n"
            info += f"Size: {self.current_room.length}' × {self.current_room.width}' × {self.current_room.height}'\n"
            info += f"Area: {self.current_room.get_floor_area():.1f} sq ft"
            self.room_info_label.config(text=info)
        else:
            self.room_info_label.config(text="No room selected")
    
    def show_create_room(self):
        """Show create room dialog"""
        dialog = tk.Toplevel(self.root)
        dialog.title("Create New Room")
        dialog.geometry("400x450")
        dialog.transient(self.root)
        dialog.grab_set()
        
        # Center the dialog
        dialog.update_idletasks()
        x = (dialog.winfo_screenwidth() // 2) - (dialog.winfo_width() // 2)
        y = (dialog.winfo_screenheight() // 2) - (dialog.winfo_height() // 2)
        dialog.geometry(f"+{x}+{y}")
        
        frame = ttk.Frame(dialog, padding="20")
        frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Room name
        ttk.Label(frame, text="Room Name:").grid(row=0, column=0, sticky=tk.W, pady=5)
        name_entry = ttk.Entry(frame, width=30)
        name_entry.grid(row=0, column=1, pady=5)
        name_entry.insert(0, "My Room")
        
        # Room type
        ttk.Label(frame, text="Room Type:").grid(row=1, column=0, sticky=tk.W, pady=5)
        room_type_var = tk.StringVar(value="living_room")
        room_type_combo = ttk.Combobox(frame, textvariable=room_type_var, values=ROOM_TYPES, width=28)
        room_type_combo.grid(row=1, column=1, pady=5)
        
        # Dimensions
        ttk.Label(frame, text="Length (feet):").grid(row=2, column=0, sticky=tk.W, pady=5)
        length_entry = ttk.Entry(frame, width=30)
        length_entry.grid(row=2, column=1, pady=5)
        length_entry.insert(0, "15")
        
        ttk.Label(frame, text="Width (feet):").grid(row=3, column=0, sticky=tk.W, pady=5)
        width_entry = ttk.Entry(frame, width=30)
        width_entry.grid(row=3, column=1, pady=5)
        width_entry.insert(0, "12")
        
        ttk.Label(frame, text="Height (feet):").grid(row=4, column=0, sticky=tk.W, pady=5)
        height_entry = ttk.Entry(frame, width=30)
        height_entry.grid(row=4, column=1, pady=5)
        height_entry.insert(0, "9")
        
        # Design style
        ttk.Label(frame, text="Design Style:").grid(row=5, column=0, sticky=tk.W, pady=5)
        style_var = tk.StringVar(value="modern")
        style_combo = ttk.Combobox(frame, textvariable=style_var, values=DESIGN_STYLES, width=28)
        style_combo.grid(row=5, column=1, pady=5)
        
        # Flooring type
        ttk.Label(frame, text="Flooring Type:").grid(row=6, column=0, sticky=tk.W, pady=5)
        flooring_var = tk.StringVar(value="hardwood")
        flooring_combo = ttk.Combobox(frame, textvariable=flooring_var, values=MATERIAL_CATEGORIES['flooring'], width=28)
        flooring_combo.grid(row=6, column=1, pady=5)
        
        def create_room():
            try:
                name = name_entry.get().strip() or "Untitled Room"
                room_type = room_type_var.get()
                length = float(length_entry.get())
                width = float(width_entry.get())
                height = float(height_entry.get())
                style = style_var.get()
                flooring = flooring_var.get()
                
                # Validate dimensions
                if length < 5 or length > 50:
                    messagebox.showerror("Invalid Input", "Length must be between 5 and 50 feet")
                    return
                if width < 5 or width > 50:
                    messagebox.showerror("Invalid Input", "Width must be between 5 and 50 feet")
                    return
                if height < 7 or height > 20:
                    messagebox.showerror("Invalid Input", "Height must be between 7 and 20 feet")
                    return
                
                # Create room
                room = Room(length, width, height, room_type, name)
                room.set_design_style(style)
                room.set_flooring(flooring)
                
                self.current_room = room
                self.rooms.append(room)
                self.layout_engine = None
                
                self.update_room_info()
                self.update_status(f"Created room: {name}")
                
                # Display room details
                self.display_text(f"✓ Room Created Successfully!\n\n{room}")
                
                dialog.destroy()
                
            except ValueError:
                messagebox.showerror("Invalid Input", "Please enter valid numbers for dimensions")
        
        # Buttons
        button_frame = ttk.Frame(frame)
        button_frame.grid(row=7, column=0, columnspan=2, pady=20)
        
        ttk.Button(button_frame, text="Create", command=create_room).grid(row=0, column=0, padx=5)
        ttk.Button(button_frame, text="Cancel", command=dialog.destroy).grid(row=0, column=1, padx=5)
    
    def show_room_details(self):
        """Show room details"""
        if not self.current_room:
            messagebox.showwarning("No Room", "Please create a room first")
            return
        
        output = f"\n{'='*70}\n"
        output += f"ROOM DETAILS\n"
        output += f"{'='*70}\n\n"
        output += str(self.current_room) + "\n\n"
        output += f"Areas:\n"
        output += f"  Floor: {self.current_room.get_floor_area():.2f} sq ft\n"
        output += f"  Walls: {self.current_room.get_wall_area():.2f} sq ft\n"
        output += f"  Ceiling: {self.current_room.get_ceiling_area():.2f} sq ft\n"
        output += f"  Total Surface: {self.current_room.get_total_surface_area():.2f} sq ft\n"
        output += f"  Volume: {self.current_room.get_volume():.2f} cu ft\n\n"
        
        if self.current_room.design_style:
            output += f"Design Style: {self.current_room.design_style.replace('_', ' ').title()}\n"
        if self.current_room.flooring_type:
            output += f"Flooring: {self.current_room.flooring_type.replace('_', ' ').title()}\n"
        
        output += "\n" + generate_ascii_room(self.current_room, show_dimensions=False)
        
        self.display_text(output)
        self.update_status("Displayed room details")
    
    def show_cost_calculator(self):
        """Show cost calculator dialog"""
        if not self.current_room:
            messagebox.showwarning("No Room", "Please create a room first")
            return
        
        dialog = tk.Toplevel(self.root)
        dialog.title("Cost Calculator")
        dialog.geometry("500x400")
        dialog.transient(self.root)
        
        frame = ttk.Frame(dialog, padding="20")
        frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        ttk.Label(frame, text="Cost Calculator", font=('Arial', 12, 'bold')).grid(row=0, column=0, columnspan=2, pady=(0, 20))
        
        # Calculation type
        ttk.Label(frame, text="Calculation Type:").grid(row=1, column=0, sticky=tk.W, pady=5)
        calc_type_var = tk.StringVar(value="flooring")
        calc_type_combo = ttk.Combobox(frame, textvariable=calc_type_var, 
                                       values=["flooring", "painting", "total"], width=30)
        calc_type_combo.grid(row=1, column=1, pady=5)
        
        # Material type (for flooring)
        ttk.Label(frame, text="Material:").grid(row=2, column=0, sticky=tk.W, pady=5)
        material_var = tk.StringVar(value="hardwood")
        material_combo = ttk.Combobox(frame, textvariable=material_var, 
                                      values=MATERIAL_CATEGORIES['flooring'], width=30)
        material_combo.grid(row=2, column=1, pady=5)
        
        # Include labor
        include_labor_var = tk.BooleanVar(value=True)
        ttk.Checkbutton(frame, text="Include Labor Costs", variable=include_labor_var).grid(row=3, column=0, columnspan=2, pady=10)
        
        # Result text
        result_text = scrolledtext.ScrolledText(frame, wrap=tk.WORD, width=55, height=12, font=('Courier', 9))
        result_text.grid(row=4, column=0, columnspan=2, pady=10)
        
        def calculate():
            calc_type = calc_type_var.get()
            material = material_var.get()
            include_labor = include_labor_var.get()
            
            result_text.delete(1.0, tk.END)
            
            try:
                if calc_type == "flooring":
                    costs = calculate_flooring_cost(
                        self.current_room.length,
                        self.current_room.width,
                        material,
                        include_labor
                    )
                    
                    output = f"FLOORING COST CALCULATION\n"
                    output += f"{'='*50}\n\n"
                    output += f"Material: {material.title()}\n"
                    output += f"Area: {costs['area']:.2f} sq ft\n\n"
                    output += f"Material Cost: ${costs['material_cost']:,.2f}\n"
                    output += f"Labor Cost:    ${costs['labor_cost']:,.2f}\n"
                    output += f"Subtotal:      ${costs['subtotal']:,.2f}\n"
                    output += f"Tax (8%):      ${costs['tax']:,.2f}\n"
                    output += f"{'-'*50}\n"
                    output += f"TOTAL:         ${costs['total']:,.2f}\n"
                    
                elif calc_type == "painting":
                    costs = calculate_painting_cost(
                        self.current_room.length,
                        self.current_room.width,
                        self.current_room.height,
                        0,
                        include_labor
                    )
                    
                    output = f"PAINTING COST CALCULATION\n"
                    output += f"{'='*50}\n\n"
                    output += f"Wall Area: {costs['area']:.2f} sq ft\n\n"
                    output += f"Material Cost: ${costs['material_cost']:,.2f}\n"
                    output += f"Labor Cost:    ${costs['labor_cost']:,.2f}\n"
                    output += f"Subtotal:      ${costs['subtotal']:,.2f}\n"
                    output += f"Tax (8%):      ${costs['tax']:,.2f}\n"
                    output += f"{'-'*50}\n"
                    output += f"TOTAL:         ${costs['total']:,.2f}\n"
                    
                    # Paint estimate
                    wall_area = costs['area']
                    paint_est = estimate_paint_quantity(wall_area, 2)
                    output += f"\nPaint Required: {paint_est['gallons_needed']:.0f} gallons (2 coats)\n"
                
                elif calc_type == "total":
                    if not self.current_room.flooring_type:
                        self.current_room.set_flooring('hardwood')
                    if not self.current_room.wall_finish:
                        self.current_room.set_wall_finish('paint')
                    
                    costs = calculate_total_cost(self.current_room, {}, [])
                    
                    output = f"TOTAL PROJECT COST\n"
                    output += f"{'='*50}\n\n"
                    output += f"Material Total: ${costs['material_total']:,.2f}\n"
                    output += f"Labor Total:    ${costs['labor_total']:,.2f}\n"
                    output += f"Subtotal:       ${costs['subtotal']:,.2f}\n"
                    output += f"Tax (8%):       ${costs['tax']:,.2f}\n"
                    output += f"{'-'*50}\n"
                    output += f"GRAND TOTAL:    ${costs['grand_total']:,.2f}\n"
                
                result_text.insert(tk.END, output)
                self.update_status(f"Calculated {calc_type} cost")
                
            except Exception as e:
                result_text.insert(tk.END, f"Error: {str(e)}")
        
        ttk.Button(frame, text="Calculate", command=calculate).grid(row=5, column=0, columnspan=2, pady=10)
    
    def show_layout_generator(self):
        """Show layout generator"""
        if not self.current_room:
            messagebox.showwarning("No Room", "Please create a room first")
            return
        
        if not self.layout_engine:
            self.layout_engine = generate_room_layout(self.current_room)
        
        output = self.layout_engine.get_ascii_layout()
        
        # Validation
        validation = self.layout_engine.validate_layout()
        output += f"\n\nLayout Validation:\n"
        output += f"  Valid: {'Yes' if validation['is_valid'] else 'No'}\n"
        output += f"  Circulation: {validation['circulation_info']['circulation_percentage']:.1f}%\n"
        
        if validation['issues']:
            output += f"\n  Issues:\n"
            for issue in validation['issues']:
                output += f"    - {issue}\n"
        
        if validation['recommendations']:
            output += f"\n  Recommendations:\n"
            for rec in validation['recommendations']:
                output += f"    - {rec}\n"
        
        self.display_text(output)
        self.update_status("Generated room layout")
    
    def show_recommendations(self):
        """Show design recommendations"""
        if not self.current_room:
            messagebox.showwarning("No Room", "Please create a room first")
            return
        
        style = self.current_room.design_style or 'modern'
        recommendations = get_design_recommendations(self.current_room, None, style)
        
        output = f"\n{'='*70}\n"
        output += f"DESIGN RECOMMENDATIONS\n"
        output += f"{'='*70}\n\n"
        
        # Color Palette
        output += f"COLOR PALETTE\n"
        output += f"{'-'*70}\n"
        palette = recommendations['color_palette']
        output += f"Style: {palette.get('description', 'N/A')}\n"
        output += f"  Primary: {palette['primary']}\n"
        output += f"  Secondary: {palette['secondary']}\n"
        output += f"  Accent: {palette['accent']}\n"
        output += f"  Suggestion: {palette.get('suggestion', 'N/A')}\n\n"
        
        # Materials
        output += f"MATERIAL SUGGESTIONS\n"
        output += f"{'-'*70}\n"
        materials = recommendations['materials']
        output += f"Flooring: {', '.join(materials['flooring'])}\n"
        output += f"Wall Finish: {', '.join(materials['wall_finish'])}\n"
        if 'priorities' in materials:
            output += f"Priorities: {', '.join(materials['priorities'])}\n"
        output += "\n"
        
        # Furniture Layout
        output += f"FURNITURE LAYOUT\n"
        output += f"{'-'*70}\n"
        layout = recommendations['furniture_layout']
        output += f"Layout Type: {layout['layout_type']}\n"
        output += f"Description: {layout['description']}\n"
        output += f"Essential Items: {', '.join(layout['furniture_items'])}\n\n"
        
        # Tips
        if recommendations['tips']:
            output += f"DESIGN TIPS\n"
            output += f"{'-'*70}\n"
            for tip in recommendations['tips']:
                output += f"  • {tip}\n"
        
        self.display_text(output)
        self.update_status("Generated design recommendations")
    
    def generate_report(self):
        """Generate and save report"""
        if not self.current_room:
            messagebox.showwarning("No Room", "Please create a room first")
            return
        
        # Generate report
        report_lines = []
        report_lines.append(generate_report_header(self.current_room))
        
        if self.layout_engine:
            report_lines.append("\n\nFURNITURE LAYOUT")
            report_lines.append("="*70)
            report_lines.append(self.layout_engine.get_ascii_layout())
        
        report_content = '\n'.join(report_lines)
        
        # Save report
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"room_report_{timestamp}.txt"
        
        if save_report(filename, report_content):
            messagebox.showinfo("Success", f"Report saved: reports/outputs/{filename}")
            self.update_status(f"Report saved: {filename}")
        else:
            messagebox.showerror("Error", "Failed to save report")
        
        # Export room data
        export_room_data(self.current_room)
        
        self.display_text(report_content)
    
    def export_room(self):
        """Export room data"""
        if not self.current_room:
            messagebox.showwarning("No Room", "Please create a room first")
            return
        
        if export_room_data(self.current_room):
            messagebox.showinfo("Success", "Room data exported to JSON")
            self.update_status("Room data exported")
        else:
            messagebox.showerror("Error", "Failed to export room data")
    
    def display_text(self, text):
        """Display text in output area"""
        self.output_text.delete(1.0, tk.END)
        self.output_text.insert(tk.END, text)
    
    def show_about(self):
        """Show about dialog"""
        about_text = f"{APP_NAME}\nVersion {APP_VERSION}\n\n"
        about_text += "A comprehensive tool for interior design planning,\n"
        about_text += "cost estimation, and layout visualization.\n\n"
        about_text += "© 2024 Interior Design Planner"
        
        messagebox.showinfo("About", about_text)


def main():
    """Main entry point"""
    root = tk.Tk()
    app = InteriorDesignGUI(root)
    root.mainloop()


if __name__ == "__main__":
    main()