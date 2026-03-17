import tkinter as tk
from tkinter import colorchooser, messagebox

root = tk.Tk()
root.title("Main Menu")
root.geometry("400x300")

root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(0, weight=1)
root.grid_columnconfigure(1, weight=1)
root.grid_columnconfigure(1, weight=1)

title = tk.Label(root, text="Main menu", relief="solid", borderwidth=1, font=("Arial", 20))
title.grid(row=0, column=0, columnspan=2,pady=20)

def to_do():
    to_do_window = tk.Toplevel()
    to_do_window.title("To Do List")
    to_do_window.geometry("400x350")

    task_entry = tk.Entry(to_do_window, width=25,font=("Arial", 12))
    task_entry.pack(pady=10)

    task_list = tk.Listbox(to_do_window, width=35, height=12)
    task_list.pack(pady=10)

    def add_task():
        task = task_entry.get()
        if task != "":
            task_list.insert(tk.END, task)
            task_entry.delete(0, tk.END)

    def delete_task():
        task_list.delete(0, tk.ANCHOR)

    to_do_btn_frame = tk.Frame(to_do_window)
    to_do_btn_frame.pack(pady=5)
    
    add_task_btn = tk.Button(to_do_btn_frame, text="Add Task", font=("Arial", 12), command=add_task)
    add_task_btn.grid(row=0, column=0, padx=5)

    delete_task_btn = tk.Button(to_do_btn_frame, text="Delete Task", font=("Arial", 12), command=delete_task)
    delete_task_btn.grid(row=0, column=1, padx=5)

    close_to_do_btn = tk.Button(to_do_window, text="Close", font=("Arial", 12), command=to_do_window.destroy)
    close_to_do_btn.pack(pady=10)

def paint():
    paint_window = tk.Toplevel()
    paint_window.title("Paint")
    paint_window.geometry("400x400")

    canvas = tk.Canvas(paint_window, bg="white",width="350",height="250")
    canvas.pack(pady=10)

    current_color = "black"
    brush_size = 3
    last_x = None
    last_y = None

    def choose_color():
        nonlocal current_color
        color = colorchooser.askcolor()[1]
        if color:
            current_color = color
            color_preview.config(bg=current_color)

    def eraser():
        nonlocal current_color
        current_color = "white"
        color_preview.config(bg="white")

    def change_size(value):
        nonlocal brush_size
        brush_size = int(value)

    def start_draw(event):
        nonlocal last_x, last_y
        last_x = event.x
        last_y = event.y

    def draw(event):
        nonlocal last_x, last_y
        if last_x and last_y:
            canvas.create_line(
                last_x, last_y,
                event.x, event.y,
                width=brush_size,
                fill=current_color,
                capstyle=tk.ROUND,
                smooth=True
            )
        last_x = event.x
        last_y = event.y

    canvas.bind("<Button-1>", start_draw)
    canvas.bind("<B1-Motion>", draw)

    controls = tk.Frame(paint_window)
    controls.pack(pady=5)

    tk.Button(controls, text="Choose Color", font=("Arial", 12), command=choose_color).grid(row=0, column=0, padx=5)

    tk.Button(controls, text="Eraser",font=("Arial", 12), command=eraser).grid(row=0, column=1, padx=5)

    size_slider = tk.Scale(
        controls,
        from_=1,
        to=15,
        orient="horizontal",
        font=("Arial", 12),
        label="Brush Size",
        command=change_size
    )
    size_slider.set(3)
    size_slider.grid(row=0, column=2, padx=10)

    color_preview = tk.Label(controls, bg=current_color, width=3, height=1, relief="solid")
    color_preview.grid(row=0, column=3, padx=10)

    def clear_canvas():
        canvas.delete("all")

    bottom = tk.Frame(paint_window)
    bottom.pack(pady=5)

    tk.Button(bottom, text="Clear", font=("Arial", 12),command=clear_canvas).grid(row=0, column=0, padx=5)
    tk.Button(bottom, text="Close", font=("Arial", 12), command=paint_window.destroy).grid(row=0, column=1, padx=5)

def timer():
    timer_window = tk.Toplevel()
    timer_window.title("Timer")
    timer_window.geometry("350x250")

    time_left = 0
    running = False

    title = tk.Label(timer_window, text="Countdown Timer", font=("Arial", 16))
    title.pack(pady=10)

    entry = tk.Entry(timer_window, width=10, font=("Arial", 14), justify="center")
    entry.pack(pady=5)

    entry.insert(0, "60")

    time_label = tk.Label(timer_window, text="00:00", font=("Arial", 24))
    time_label.pack(pady=10)

    def update_timer():
        nonlocal time_left, running

        if running and time_left > 0:
            minutes = time_left // 60
            seconds = time_left % 60
            time_label.config(text=f"{minutes:02}:{seconds:02}")

            time_left -= 1
            timer_window.after(1000, update_timer)

        elif time_left == 0 and running:
            time_label.config(text="Time's up")

    def start_timer():
        nonlocal time_left, running
        try:
            value = entry.get().strip()
            if not value.isdigit() or int(value) < 0:
                raise ValueError
            time_left = int(value)
            running = True
            update_timer()
        except:
            time_label.config(text="Invalid")

    def stop_time():
        nonlocal running
        running = False

    btn_frame = tk.Frame(timer_window)
    btn_frame.pack(pady=10)

    start_btn = tk.Button(btn_frame, text="Start", font=("Arial", 12), command=start_timer)
    start_btn.grid(row=0, column=0, padx=5)

    stop_btn = tk.Button(btn_frame, text="Stop", font=("Arial", 12), command=stop_time)
    stop_btn.grid(row=0, column=1, padx=5)

    exit_btn = tk.Button(timer_window, text="Close", font=("Arial", 12), command=timer_window.destroy)
    exit_btn.pack(pady=5)
    
class calculator(tk.Toplevel):
    def __init__(self):
        super().__init__()
        self.title("Calculator")
        self.geometry("400x500")
        self.create_widgets()

        self.rowconfigure(0, weight=1)
        for i in range(1, 6):
            self.rowconfigure(i, weight=1)
        for i in range(4):
            self.columnconfigure(i, weight=1)

    def replace_text(self, text):
        self.display.delete(0, tk.END)
        self.display.insert(0, text)

    def append_to_display(self, text):
        entry_text = self.display.get()
        if entry_text == "0":
            self.replace_text(text)
        else:
            self.display.insert(tk.END, text)

    def calculate_expression(self):
        expression = self.display.get().replace("%", "/100")
        try:
            result = eval(expression)
            self.replace_text(result)
        except:
            messagebox.showinfo("ERROR", "Invalid Input", icon="warning", parent=self)

    def clear_text(self):
        self.replace_text("0")

    def create_widgets(self):
        self.display = tk.Entry(self, font=("Helvetica", 20), justify="right")
        self.display.insert(0, "0")
        self.display.grid(row=0, column=0, columnspan=4, sticky="nsew", padx=5, pady=5)

        buttons = [
            ("7", 1, 0), ("8", 1, 1), ("9", 1, 2), ("*", 1, 3),
            ("4", 2, 0), ("5", 2, 1), ("6", 2, 2), ("/", 2, 3),
            ("1", 3, 0), ("2", 3, 1), ("3", 3, 2), ("-", 3, 3),
            ("0", 4, 0), (".", 4, 1), ("+", 4, 2), ("=", 4, 3),
        ]

        for (text, row, col) in buttons:
            if text == "=":
               tk.Button(self, text=text, font=("Helvetica", 18), command=self.calculate_expression)\
                  .grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
               
            else:
               tk.Button(self, text=text, font=("Helvetica", 18),
                          command=lambda t=text: self.append_to_display(t))\
                  .grid(row=row, column=col, sticky="nsew", padx=2, pady=2)
               
        tk.Button(self, text="C", font=("Helvetica", 18), command=self.clear_text)\
          .grid(row=5, column=0, columnspan=4, sticky="nsew", padx=2, pady=2)

to_do_btn = tk.Button(root, text="To Do List", font=("Arial", 15), width=10, height=1, command=to_do)
to_do_btn.grid(row=1, column=0, padx=10, pady=10)

paint_btn = tk.Button(root, text="Paint", font=("Arial", 15), width=10, height=1, command=paint)
paint_btn.grid(row=1, column=1, padx=10, pady=10)

timer_btn = tk.Button(root, text="Timer", font=("Arial", 15), width=10, height=1, command=timer)
timer_btn.grid(row=2, column=0, padx=10, pady=10)

calculator_btn = tk.Button(root, text="Calculator", font=("Arial", 15), width=10, height=1, command=calculator)
calculator_btn.grid(row=2, column=1, padx=10, pady=10)

exit_btn = tk.Button(root, text="Exit", font=("Arial", 15), width=10, height=1, command=root.quit)
exit_btn.grid(row=3, column=0, columnspan=2, padx=10, pady=10)

root.mainloop()