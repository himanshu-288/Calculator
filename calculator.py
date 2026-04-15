import tkinter as tk
from tkinter import font as tkfont
import tkinter.messagebox as messagebox
import webbrowser
import os


class Calculator:
    """A full-featured calculator application with Tkinter GUI."""
    
    def __init__(self, root):
        """Initialize the calculator."""
        self.root = root
        self.root.title("Calculator")
        self.root.geometry("400x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#f0f0f0")
        
        # Set up window icon appearance
        self.root.iconbitmap(default='')
        
        # Application state
        self.current_input = ""
        self.operator = None
        self.first_operand = None
        self.should_reset_display = False
        
        # Define color scheme
        self.colors = {
            "display_bg": "#ffffff",
            "display_fg": "#000000",
            "button_bg": "#e0e0e0",
            "button_fg": "#000000",
            "operator_bg": "#ff9500",
            "operator_fg": "#ffffff",
            "equals_bg": "#4CAF50",
            "equals_fg": "#ffffff",
            "clear_bg": "#f44336",
            "clear_fg": "#ffffff",
        }
        
        self.setup_ui()
    
    def setup_ui(self):
        """Set up the user interface."""
        # Create menu bar
        self.create_menu_bar()
        
        # Create main frame
        main_frame = tk.Frame(self.root, bg="#f0f0f0")
        main_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Display frame
        self.create_display(main_frame)
        
        # Buttons frame
        self.create_buttons(main_frame)
    
    def create_menu_bar(self):
        """Create the menu bar with browser option."""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Open in Browser", command=self.open_in_browser)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.root.quit)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
    
    def open_in_browser(self):
        """Open the HTML calculator in the default browser."""
        try:
            # Get the path to the HTML file
            html_file = os.path.join(os.path.dirname(__file__), "calculator.html")
            
            if not os.path.exists(html_file):
                messagebox.showerror("Error", "calculator.html file not found in the same directory!")
                return
            
            # Convert to file:// URL
            file_url = f"file:///{os.path.abspath(html_file).replace(chr(92), '/')}"
            
            # Open in default browser
            webbrowser.open(file_url)
            messagebox.showinfo("Success", "Opening calculator in your default browser!")
        
        except Exception as e:
            messagebox.showerror("Error", f"Failed to open browser: {str(e)}")
    
    def show_about(self):
        """Show about dialog."""
        about_text = """🧮 Calculator v1.1

A full-featured calculator with:
• Desktop GUI (Tkinter)
• Web version (HTML/CSS/JS)
• All basic operations
• Error handling

Choose 'Open in Browser' from 
the File menu to try the web version!

Made with Python ❤️"""
        messagebox.showinfo("About Calculator", about_text)
        """Create the display screen."""
        display_frame = tk.Frame(parent, bg=self.colors["display_bg"], highlightbackground="#999", highlightthickness=2)
        display_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.display_var = tk.StringVar(value="0")
        
        display_font = tkfont.Font(family="Arial", size=24, weight="bold")
        
        self.display = tk.Label(
            display_frame,
            textvariable=self.display_var,
            font=display_font,
            bg=self.colors["display_bg"],
            fg=self.colors["display_fg"],
            anchor="e",
            padx=15,
            pady=20
        )
        self.display.pack(fill=tk.BOTH, expand=True)
    
    def create_buttons(self, parent):
        """Create all calculator buttons."""
        buttons_frame = tk.Frame(parent, bg="#f0f0f0")
        buttons_frame.pack(fill=tk.BOTH, expand=True)
        
        # Button layout
        button_layout = [
            ["C", "DEL", "%", "/"],
            ["7", "8", "9", "*"],
            ["4", "5", "6", "-"],
            ["1", "2", "3", "+"],
            ["0", ".", "="],
        ]
        
        for row_idx, row in enumerate(button_layout):
            row_frame = tk.Frame(buttons_frame, bg="#f0f0f0")
            row_frame.pack(fill=tk.BOTH, expand=True, pady=5)
            
            for col_idx, btn_text in enumerate(row):
                self.create_button(row_frame, btn_text, row_idx, col_idx, len(row))
    
    def create_button(self, parent, text, row, col, row_len):
        """Create a single button with appropriate styling."""
        btn = tk.Button(
            parent,
            text=text,
            font=tkfont.Font(family="Arial", size=16, weight="bold"),
            bg=self.get_button_color(text),
            fg=self.get_button_text_color(text),
            activebackground=self.get_active_color(text),
            bd=0,
            padx=10,
            pady=15,
            cursor="hand2"
        )
        
        # Handle column spanning for "0" and "=" buttons
        if text == "0":
            btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=3)
            # Skip next column for "0" button
            spacer = tk.Frame(parent, bg="#f0f0f0")
            spacer.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=3)
        elif text == "=":
            btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=3)
        else:
            btn.pack(side=tk.LEFT, fill=tk.BOTH, expand=True, padx=3)
        
        # Bind button click event
        btn.config(command=lambda: self.on_button_click(text))
    
    def get_button_color(self, text):
        """Get the background color for a button."""
        if text == "C":
            return self.colors["clear_bg"]
        elif text in ["/", "*", "-", "+", "%"]:
            return self.colors["operator_bg"]
        elif text == "=":
            return self.colors["equals_bg"]
        else:
            return self.colors["button_bg"]
    
    def get_button_text_color(self, text):
        """Get the text color for a button."""
        if text == "C" or text == "=" or text in ["/", "*", "-", "+", "%"]:
            return "#ffffff"
        else:
            return self.colors["button_fg"]
    
    def get_active_color(self, text):
        """Get the active/pressed color for a button."""
        base_color = self.get_button_color(text)
        # Darken the color slightly when pressed
        return self.darken_color(base_color)
    
    @staticmethod
    def darken_color(color):
        """Darken a hex color."""
        # Simple darkening by reducing intensity
        color_map = {
            "#ff9500": "#e67e00",
            "#4CAF50": "#388e3c",
            "#f44336": "#c62828",
            "#e0e0e0": "#bdbdbd",
        }
        return color_map.get(color, color)
    
    def on_button_click(self, btn_text):
        """Handle button click events."""
        if btn_text == "C":
            self.clear()
        elif btn_text == "DEL":
            self.delete_last()
        elif btn_text == "=":
            self.calculate()
        elif btn_text in ["+", "-", "*", "/", "%"]:
            self.set_operator(btn_text)
        elif btn_text == ".":
            self.add_decimal()
        else:
            # Number buttons
            self.add_number(btn_text)
    
    def add_number(self, num):
        """Add a number to the current input."""
        if self.should_reset_display:
            self.current_input = num
            self.should_reset_display = False
        else:
            if self.current_input == "0":
                self.current_input = num
            else:
                self.current_input += num
        
        self.update_display()
    
    def add_decimal(self):
        """Add a decimal point."""
        if self.should_reset_display:
            self.current_input = "0."
            self.should_reset_display = False
        elif "." not in self.current_input:
            self.current_input += "."
        
        self.update_display()
    
    def set_operator(self, op):
        """Set an operator and store the first operand."""
        try:
            if self.current_input == "":
                return
            
            if self.first_operand is not None and self.operator is not None:
                # Calculate intermediate result
                self.calculate_intermediate()
            else:
                self.first_operand = float(self.current_input)
            
            self.operator = op
            self.should_reset_display = True
            self.current_input = ""
        
        except ValueError:
            messagebox.showerror("Error", "Invalid input")
            self.clear()
    
    def calculate_intermediate(self):
        """Calculate intermediate result when chaining operations."""
        try:
            second_operand = float(self.current_input)
            result = self.perform_operation(self.first_operand, second_operand, self.operator)
            self.first_operand = result
            self.current_input = str(result)
            self.update_display()
        except (ValueError, ZeroDivisionError):
            messagebox.showerror("Error", "Invalid calculation")
            self.clear()
    
    def calculate(self):
        """Calculate the result."""
        try:
            if self.operator is None or self.current_input == "":
                return
            
            second_operand = float(self.current_input)
            result = self.perform_operation(self.first_operand, second_operand, self.operator)
            
            # Format result: remove unnecessary decimals
            if result == int(result):
                self.current_input = str(int(result))
            else:
                self.current_input = str(round(result, 10))
            
            self.operator = None
            self.first_operand = None
            self.should_reset_display = True
            self.update_display()
        
        except (ValueError, ZeroDivisionError) as e:
            messagebox.showerror("Error", "Cannot divide by zero" if isinstance(e, ZeroDivisionError) else "Invalid input")
            self.clear()
    
    @staticmethod
    def perform_operation(a, b, op):
        """Perform the mathematical operation."""
        if op == "+":
            return a + b
        elif op == "-":
            return a - b
        elif op == "*":
            return a * b
        elif op == "/":
            if b == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            return a / b
        elif op == "%":
            return a % b
        else:
            raise ValueError("Unknown operator")
    
    def delete_last(self):
        """Delete the last character from input."""
        if len(self.current_input) > 0:
            self.current_input = self.current_input[:-1]
        
        if self.current_input == "":
            self.current_input = "0"
        
        self.update_display()
    
    def clear(self):
        """Clear all data and reset the calculator."""
        self.current_input = ""
        self.operator = None
        self.first_operand = None
        self.should_reset_display = False
        self.update_display()
    
    def update_display(self):
        """Update the display with current input."""
        display_text = self.current_input if self.current_input else "0"
        self.display_var.set(display_text)


def main():
    """Main entry point."""
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()


if __name__ == "__main__":
    main()
