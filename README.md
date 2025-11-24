# Interior Design Project

A console-based interior design planning application that helps you calculate costs, visualize layouts, and generate design suggestions.

## Features

- **Room Management**: Create and manage different room types
- **Cost Calculations**: Calculate material costs, labor, and total project costs
- **Design Suggestions**: Get AI-powered design recommendations based on room type and budget
- **Visual Reports**: Generate charts and ASCII-based layout previews
- **Color Palettes**: Access curated color schemes for different design styles
- **Budget Analysis**: Track expenses and generate cost breakdown reports

## Requirements

```
python >= 3.8
numpy >= 1.21.0
matplotlib >= 3.5.0
```

## Installation

1. Clone or download this repository
2. Install dependencies:
```bash
pip install numpy matplotlib
```

## Project Structure

```
interior_design_project/
├── main.py                  # Main application entry point
├── data/                    # Data files
│   ├── sample_rooms.json    # Sample room configurations
│   ├── material_costs.csv   # Material pricing database
│   └── color_palettes.json  # Color scheme definitions
├── core/                    # Core business logic
│   ├── room.py             # Room class and management
│   ├── calculations.py     # Cost and area calculations
│   ├── suggestions.py      # Design recommendation engine
│   └── layout_engine.py    # Layout generation logic
├── visuals/                 # Visualization modules
│   ├── charts.py           # Matplotlib chart generation
│   └── ascii_layout.py     # ASCII layout renderer
├── utils/                   # Utility functions
│   ├── input_validation.py # User input validation
│   ├── file_manager.py     # File I/O operations
│   └── constants.py        # Application constants
├── reports/                 # Generated reports
│   └── outputs/            # Output files directory
└── tests/                   # Unit tests
```

## Usage

Run the main application:
```bash
python main.py
```

### Main Menu Options

1. **Create New Room** - Define room dimensions and type
2. **Calculate Costs** - Get material and labor cost estimates
3. **Generate Layout** - Create ASCII-based room layout
4. **Design Suggestions** - Get personalized design recommendations
5. **View Reports** - Generate and view visual charts
6. **Load Sample Room** - Load pre-configured room examples
7. **Exit** - Save and exit the application

## Example Workflow

1. Create a new room with dimensions (length × width × height)
2. Select room type (bedroom, living room, kitchen, etc.)
3. Choose materials and finishes
4. Calculate total costs
5. Generate visual reports and layout previews
6. Get design suggestions based on your preferences

## Data Files

### sample_rooms.json
Contains pre-configured room templates with standard dimensions and features.

### material_costs.csv
Database of material costs including flooring, paint, fixtures, and furniture.

### color_palettes.json
Curated color schemes for various design styles (modern, traditional, minimalist, etc.).

## Output Files

All generated reports are saved to `reports/outputs/`:
- `cost_breakdown.png` - Pie chart of cost distribution
- `area_chart.png` - Bar chart of room area analysis
- `layout_preview.txt` - ASCII representation of room layout

## Testing

Run tests:
```bash
python -m pytest tests/
```

## Contributing

Feel free to extend this project with additional features:
- 3D visualization support
- More material options
- Advanced layout algorithms
- Budget optimization suggestions

## License

MIT License - Feel free to use and modify as needed.

## Author

Interior Design Planning System v1.0