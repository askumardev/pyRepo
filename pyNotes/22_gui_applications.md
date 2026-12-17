# 22. GUI and Desktop Applications

## Concepts

- Event-driven programming
- Tkinter widgets
- Layout management
- Input validation
- Dialog boxes and menus
- Threading in GUI applications

## Example

```python
import tkinter as tk

window = tk.Tk()
window.title("Hello")
tk.Label(window, text="Python GUI").pack()
tk.Button(window, text="Close", command=window.destroy).pack()
window.mainloop()
```

## Practice

- Calculator
- Countdown timer
- File manager
- Form application
