# 🖼️ GUI Calculator

A full-featured calculator application built with Python's Tkinter library. This project demonstrates GUI design, event handling, and object-oriented programming principles.

## Features

### Core Functionality
- ✨ **All Basic Operations**: Addition, Subtraction, Multiplication, Division, and Modulo
- 🔢 **Number Input**: 0-9 digit support with decimal point capability
- 🧮 **Chain Operations**: Seamlessly chain multiple calculations
- 🗑️ **Delete Function**: Remove the last character with DEL button
- 🔄 **Clear Function**: Reset calculator completely with C button

### GUI Design
- 🎨 **Color-Coded Buttons**: 
  - Red: Clear button
  - Orange: Operation buttons (+, -, *, /, %)
  - Green: Equals button
  - Gray: Number buttons
- 📱 **Responsive Layout**: Fixed-size window (400x500) with proper button scaling
- 🖥️ **Large Display**: Easy-to-read output screen with bold Arial font
- 🎯 **Intuitive Layout**: Standard calculator button arrangement

### Technical Features
- ✅ **Error Handling**: Division by zero protection and input validation
- 🔗 **Operation Chaining**: Calculate intermediate results while chaining operations
- 🎯 **Smart Display**: Automatically formats numbers (removes unnecessary decimals)
- 🖱️ **Event Handling**: Click-based input with visual feedback on button press

## How to Run

### Requirements
- Python 3.x (Tkinter is included with standard Python installations)

### Running the Calculator
```bash
python calculator.py
```

## Usage Guide

### Basic Operations
1. **Enter a Number**: Click number buttons (0-9) to enter values
2. **Select Operation**: Click an operator button (+, -, *, /, %)
3. **Enter Second Number**: Enter the next number
4. **Get Result**: Click the equals (=) button

### Examples
- `5 + 3 =` → **8**
- `10 - 4 =` → **6**
- `7 * 8 =` → **56**
- `20 / 4 =` → **5.0**
- `17 % 5 =` → **2**

### Button Functions
- **C**: Clear everything and reset the calculator
- **DEL**: Delete the last digit entered
- **=**: Calculate and display the result
- **.**: Add a decimal point to your number

### Advanced Features
- **Decimal Support**: Enter decimal numbers for precise calculations
- **Chain Operations**: You can input `5 + 3 * 2 =` and the calculator intelligently handles chaining
- **No Leading Zeros**: Automatically prevents entering unnecessary leading zeros

## Code Architecture

### Class Structure
```
Calculator
├── __init__()          # Initialize calculator state and UI
├── setup_ui()          # Create main UI elements
├── create_display()    # Build the display screen
├── create_buttons()    # Build button grid
├── create_button()     # Create individual button with styling
├── on_button_click()   # Main event handler for button clicks
├── add_number()        # Add digit to input
├── add_decimal()       # Add decimal point
├── set_operator()      # Set mathematical operator
├── calculate()         # Compute the result
├── perform_operation() # Execute mathematical operation
├── delete_last()       # Remove last character
├── clear()             # Reset calculator
└── update_display()    # Refresh display output
```

### Key Concepts Demonstrated

1. **Event Handling**: 
   - Lambda functions for binding button clicks
   - Dynamic event routing based on button type

2. **GUI Design**:
   - Frame-based layout management
   - Color schemes and styling
   - Font customization
   - Button state management

3. **State Management**:
   - Tracking current input, operator, and first operand
   - Display reset logic
   - Error state handling

4. **Object-Oriented Programming**:
   - Encapsulation of calculator logic
   - Separation of concerns (UI, logic, calculations)
   - Reusable button creation method

## Customization

You can easily customize the calculator:

### Change Color Scheme
Edit the `colors` dictionary in `__init__()`:
```python
self.colors = {
    "display_bg": "#ffffff",
    "display_fg": "#000000",
    "button_bg": "#e0e0e0",
    # ... more colors
}
```

### Add More Operations
1. Add to button layout in `create_buttons()`
2. Add case in `perform_operation()`
3. Handle in `on_button_click()`

### Modify Window Size
Change `geometry()` parameter:
```python
self.root.geometry("400x500")  # width x height
```

## Future Enhancement Ideas

- 📊 History of calculations
- 🔬 Scientific mode (trigonometry, logarithms)
- 💾 Save/Load previous calculations
- ⌨️ Keyboard input support
- 🌙 Dark mode theme
- 🔊 Sound effects on button press

## Dependencies
- **tkinter**: Standard Python GUI library (no installation needed)
- **Python 3.x**

## License
Free to use and modify!

---

Built to demonstrate GUI design and event handling in Python. 🎉
