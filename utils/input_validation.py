"""
Input validation utilities for the Interior Design Project
"""

from .constants import (
    MIN_DIMENSION, MAX_DIMENSION, MIN_HEIGHT, MAX_HEIGHT,
    ROOM_TYPES, DESIGN_STYLES, ERROR_MESSAGES
)


def validate_dimension(value, dimension_type="length"):
    """
    Validate room dimensions
    
    Args:
        value: The dimension value to validate
        dimension_type: Type of dimension ('length', 'width', 'height')
    
    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        value = float(value)
        
        if dimension_type == "height":
            if value < MIN_HEIGHT or value > MAX_HEIGHT:
                return False, ERROR_MESSAGES["invalid_dimension"].format(MIN_HEIGHT, MAX_HEIGHT)
        else:
            if value < MIN_DIMENSION or value > MAX_DIMENSION:
                return False, ERROR_MESSAGES["invalid_dimension"].format(MIN_DIMENSION, MAX_DIMENSION)
        
        return True, ""
    except (ValueError, TypeError):
        return False, "Dimension must be a valid number"


def validate_room_type(room_type):
    """
    Validate room type selection
    
    Args:
        room_type: The room type to validate
    
    Returns:
        tuple: (is_valid, error_message)
    """
    room_type = room_type.lower().strip()
    if room_type in ROOM_TYPES:
        return True, ""
    return False, ERROR_MESSAGES["invalid_room_type"].format(", ".join(ROOM_TYPES))


def validate_design_style(style):
    """
    Validate design style selection
    
    Args:
        style: The design style to validate
    
    Returns:
        tuple: (is_valid, error_message)
    """
    style = style.lower().strip()
    if style in DESIGN_STYLES:
        return True, ""
    return False, ERROR_MESSAGES["invalid_style"].format(", ".join(DESIGN_STYLES))


def validate_budget(budget):
    """
    Validate budget input
    
    Args:
        budget: The budget value to validate
    
    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        budget = float(budget)
        if budget <= 0:
            return False, ERROR_MESSAGES["invalid_budget"]
        return True, ""
    except (ValueError, TypeError):
        return False, "Budget must be a valid positive number"


def validate_positive_number(value, field_name="Value"):
    """
    Validate that a value is a positive number
    
    Args:
        value: The value to validate
        field_name: Name of the field for error messages
    
    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        value = float(value)
        if value <= 0:
            return False, f"{field_name} must be a positive number"
        return True, ""
    except (ValueError, TypeError):
        return False, f"{field_name} must be a valid number"


def validate_choice(choice, valid_choices):
    """
    Validate that a choice is in a list of valid options
    
    Args:
        choice: The choice to validate
        valid_choices: List of valid options
    
    Returns:
        tuple: (is_valid, error_message)
    """
    choice = str(choice).strip().lower()
    valid_choices_lower = [str(c).lower() for c in valid_choices]
    
    if choice in valid_choices_lower:
        return True, ""
    return False, f"Invalid choice. Options: {', '.join(map(str, valid_choices))}"


def validate_yes_no(response):
    """
    Validate yes/no response
    
    Args:
        response: The response to validate
    
    Returns:
        tuple: (is_valid, normalized_response, error_message)
    """
    response = response.strip().lower()
    
    if response in ['y', 'yes', 'yeah', 'yep', '1', 'true']:
        return True, 'yes', ""
    elif response in ['n', 'no', 'nope', '0', 'false']:
        return True, 'no', ""
    else:
        return False, None, "Please enter 'yes' or 'no'"


def validate_percentage(value, field_name="Percentage"):
    """
    Validate percentage value (0-100)
    
    Args:
        value: The percentage to validate
        field_name: Name of the field for error messages
    
    Returns:
        tuple: (is_valid, error_message)
    """
    try:
        value = float(value)
        if value < 0 or value > 100:
            return False, f"{field_name} must be between 0 and 100"
        return True, ""
    except (ValueError, TypeError):
        return False, f"{field_name} must be a valid number"


def sanitize_string(text, max_length=100):
    """
    Sanitize string input
    
    Args:
        text: The text to sanitize
        max_length: Maximum allowed length
    
    Returns:
        str: Sanitized text
    """
    if not isinstance(text, str):
        text = str(text)
    
    # Remove leading/trailing whitespace
    text = text.strip()
    
    # Truncate if too long
    if len(text) > max_length:
        text = text[:max_length]
    
    return text


def get_validated_input(prompt, validator_func, *validator_args):
    """
    Get validated input from user with retry logic
    
    Args:
        prompt: The input prompt to display
        validator_func: Function to validate the input
        *validator_args: Additional arguments for the validator
    
    Returns:
        The validated input value
    """
    while True:
        user_input = input(prompt).strip()
        
        if not user_input:
            print("Input cannot be empty. Please try again.")
            continue
        
        is_valid, *result = validator_func(user_input, *validator_args)
        
        if is_valid:
            return result[0] if result else user_input
        else:
            error_msg = result[0] if result else "Invalid input"
            print(f"Error: {error_msg}")


def validate_menu_choice(choice, max_option):
    """
    Validate menu selection
    
    Args:
        choice: The menu choice to validate
        max_option: Maximum valid option number
    
    Returns:
        tuple: (is_valid, choice_as_int, error_message)
    """
    try:
        choice = int(choice)
        if 1 <= choice <= max_option:
            return True, choice, ""
        return False, None, f"Please enter a number between 1 and {max_option}"
    except (ValueError, TypeError):
        return False, None, "Please enter a valid number"


def validate_color_hex(color_code):
    """
    Validate hex color code
    
    Args:
        color_code: The hex color code to validate (e.g., #FF5733)
    
    Returns:
        tuple: (is_valid, error_message)
    """
    color_code = color_code.strip()
    
    if not color_code.startswith('#'):
        return False, "Color code must start with #"
    
    if len(color_code) != 7:
        return False, "Color code must be 7 characters (#RRGGBB)"
    
    try:
        int(color_code[1:], 16)
        return True, ""
    except ValueError:
        return False, "Invalid hex color code"