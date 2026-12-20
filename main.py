import tkinter as tk
from tkinter import ttk

def NOT(A):
    return not A

def AND(A, B):
    return A and B

def OR(A, B):
    return A or B


applications = {
    "NOT": {
        "description": "Automatic Streetlight System",
        "a": "Daylight",
        "b": "",
        "function": NOT
    },
    "AND": {
        "description": "Computer Login System",
        "a": "Correct Username",
        "b": "Correct Password",
        "function": AND
    },
    "OR": {
        "description": "Home Security Alarm System",
        "a": "Door Sensor",
        "b": "Window Sensor",
        "function": OR
    }
}

root = tk.Tk()
root.title("Digital Logic Design - DLD")
root.geometry("750x680")
root.configure(bg="#172033")
root.resizable(False, False)

values = {"A": False, "B": False}
selected_gate = tk.StringVar(value="NOT")

tk.Label(
    root,
    text="DIGITAL LOGIC DESIGN",
    font=("Arial", 23, "bold"),
    bg="#172033",
    fg="white"
).pack(pady=(18, 3))

tk.Label(
    root,
    text="REAL-LIFE APPLICATIONS OF LOGIC GATES",
    font=("Arial", 11),
    bg="#172033",
    fg="#8fa9d6"
).pack(pady=3)

selection_frame = tk.Frame(root, bg="#172033")
selection_frame.pack(pady=15)

tk.Label(
    selection_frame,
    text="Select Logic Gate:",
    font=("Arial", 12, "bold"),
    bg="#172033",
    fg="white"
).pack(side="left", padx=10)

gate_menu = ttk.Combobox(
    selection_frame,
    textvariable=selected_gate,
    values=["NOT", "AND", "OR"],
    state="readonly",
    width=15,
    font=("Arial", 12)
)

gate_menu.pack(side="left")

tk.Label(
    root,
    text="Application:",
    font=("Arial", 11, "bold"),
    bg="#172033",
    fg="#8fa9d6"
).pack(pady=(5, 0))

application_label = tk.Label(
    root,
    text="Automatic Streetlight System",
    font=("Arial", 16, "bold"),
    bg="#172033",
    fg="#facc15"
)

application_label.pack(pady=5)

input_frame = tk.Frame(root, bg="#172033")
input_frame.pack(pady=15)

def toggle_input(name):
    values[name] = not values[name]
    update_display()

button_a = tk.Button(
    input_frame,
    text="INPUT A: 0",
    font=("Arial", 12, "bold"),
    width=19,
    height=2,
    bg="#334155",
    fg="white",
    command=lambda: toggle_input("A")
)

button_a.grid(row=0, column=0, padx=10, pady=5)

button_b = tk.Button(
    input_frame,
    text="INPUT B: 0",
    font=("Arial", 12, "bold"),
    width=19,
    height=2,
    bg="#334155",
    fg="white",
    command=lambda: toggle_input("B")
)

button_b.grid(row=0, column=1, padx=10, pady=5)

input_a_label = tk.Label(
    root,
    text="Daylight",
    font=("Arial", 11),
    bg="#172033",
    fg="white"
)

input_a_label.pack()

input_b_label = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg="#172033",
    fg="white"
)

input_b_label.pack()

lamp = tk.Canvas(
    root,
    width=230,
    height=220,
    bg="#172033",
    highlightthickness=0
)

lamp.pack(pady=5)

def draw_lamp(is_on):
    lamp.delete("all")

    if is_on:
        bulb_color = "#ffeb3b"
        glow_color = "#fff176"
        status = "LIGHT ON"
    else:
        bulb_color = "#475569"
        glow_color = "#334155"
        status = "LIGHT OFF"

    if is_on:
        lamp.create_oval(
            40, 15, 190, 165,
            fill="#4b4a32",
            outline=""
        )

    lamp.create_oval(
        72, 25, 158, 125,
        fill=bulb_color,
        outline="#f8fafc",
        width=3
    )

    lamp.create_rectangle(
        100, 115, 130, 145,
        fill="#94a3b8",
        outline="white",
        width=2
    )

    lamp.create_rectangle(
        96, 145, 134, 157,
        fill="#64748b",
        outline="white"
    )

    lamp.create_line(
        100, 160, 130, 160,
        fill="white",
        width=3
    )

    if is_on:
        lamp.create_line(
            115, 8, 115, 0,
            fill=glow_color,
            width=4
        )

        lamp.create_line(
            60, 35, 48, 23,
            fill=glow_color,
            width=4
        )

        lamp.create_line(
            170, 35, 182, 23,
            fill=glow_color,
            width=4
        )

        lamp.create_line(
            48, 85, 35, 85,
            fill=glow_color,
            width=4
        )

        lamp.create_line(
            182, 85, 195, 85,
            fill=glow_color,
            width=4
        )

    lamp.create_text(
        115, 195,
        text=status,
        fill=bulb_color,
        font=("Arial", 17, "bold")
    )

output_label = tk.Label(
    root,
    text="OUTPUT: 0",
    font=("Arial", 19, "bold"),
    bg="#172033",
    fg="white"
)

output_label.pack(pady=5)

result_label = tk.Label(
    root,
    text="",
    font=("Arial", 12, "bold"),
    bg="#172033",
    fg="#facc15"
)

result_label.pack(pady=5)

def update_display():
    gate = selected_gate.get()
    info = applications[gate]

    A = values["A"]
    B = values["B"]

    if gate == "NOT":
        result = NOT(A)
    elif gate == "AND":
        result = AND(A, B)
    else:
        result = OR(A, B)

    application_label.config(
        text=info["description"]
    )

    input_a_label.config(
        text=info["a"] + ": " + str(int(A))
    )

    input_b_label.config(
        text=info["b"] + ": " + str(int(B))
    )

    button_a.config(
        text="INPUT A: " + str(int(A)),
        bg="#16a34a" if A else "#334155"
    )

    button_b.config(
        text="INPUT B: " + str(int(B)),
        bg="#16a34a" if B else "#334155",
        state="disabled" if gate == "NOT" else "normal"
    )

    output_label.config(
        text="OUTPUT: " + str(int(result))
    )

    if gate == "NOT":
        message = "Streetlight: " + (
            "ON" if result else "OFF"
        )
    elif gate == "AND":
        message = "Login: " + (
            "SUCCESSFUL" if result else "FAILED"
        )
    else:
        message = "Security Alarm: " + (
            "ACTIVATED" if result else "OFF"
        )

    result_label.config(text=message)
    draw_lamp(result)

def change_gate(event=None):
    values["A"] = False
    values["B"] = False
    update_display()

gate_menu.bind(
    "<<ComboboxSelected>>",
    change_gate
)

def reset_inputs():
    values["A"] = False
    values["B"] = False
    update_display()

reset_button = tk.Button(
    root,
    text="RESET INPUTS",
    font=("Arial", 11, "bold"),
    width=18,
    bg="#dc2626",
    fg="white",
    command=reset_inputs
)

reset_button.pack(pady=12)

update_display()
root.mainloop()
