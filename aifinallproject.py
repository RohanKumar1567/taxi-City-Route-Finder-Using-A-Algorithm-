import tkinter as tk
from tkinter import ttk, messagebox
import matplotlib.pyplot as plt

# ----------- MAP GRAPH (Distance between cities in km) ----------
city_map = {
    "Station": {"Mall": 3, "Airport": 7, "University": 5},
    "Mall": {"Station": 3, "Park": 4, "Hospital": 6},
    "University": {"Station": 5, "Hospital": 3},
    "Hospital": {"University": 3, "Mall": 6, "Park": 2},
    "Park": {"Mall": 4, "Hospital": 2, "Airport": 8},
    "Airport": {"Station": 7, "Park": 8}
}

# ---------- Heuristic (Straight-line estimate to Airport) ----------
heuristic = {
    "Station": 7,
    "Mall": 5,
    "University": 6,
    "Hospital": 3,
    "Park": 2,
    "Airport": 0
}

# ---------- A* Algorithm ----------
def astar(start, goal):
    open_set = {start}
    came_from = {}
    g_score = {city: float("inf") for city in city_map}
    f_score = {city: float("inf") for city in city_map}

    g_score[start] = 0
    f_score[start] = heuristic[start]

    while open_set:
        current = min(open_set, key=lambda x: f_score[x])

        if current == goal:
            return reconstruct_path(came_from, current), g_score[goal]

        open_set.remove(current)

        for neighbor, dist in city_map[current].items():
            tentative_g = g_score[current] + dist
            if tentative_g < g_score[neighbor]:
                came_from[neighbor] = current
                g_score[neighbor] = tentative_g
                f_score[neighbor] = tentative_g + heuristic[neighbor]
                open_set.add(neighbor)

    return None, None


def reconstruct_path(came_from, current):
    total_path = [current]
    while current in came_from:
        current = came_from[current]
        total_path.append(current)
    return total_path[::-1]


# ---------- GUI FUNCTION ----------
def find_route():
    start = pickup_city.get()
    end = drop_city.get()

    if not start or not end:
        messagebox.showwarning("Warning", "Please select both Pickup and Drop locations!")
        return
    if start == end:
        messagebox.showwarning("Warning", "Pickup and Drop cannot be the same!")
        return

    path, distance = astar(start, end)
    if path:
        result = f"Best Taxi Route:\n{' ➜ '.join(path)}\n\nTotal Distance: {distance} km"
        messagebox.showinfo("Smart Route Found ✅", result)
        show_map(path)
    else:
        messagebox.showerror("Error", "No route found!")


# ---------- Visualization ----------
def show_map(path):
    plt.figure(figsize=(5, 4))
    x = list(range(len(path)))
    plt.plot(x, x, marker='o', color='blue')

    for i, city in enumerate(path):
        plt.text(i, i, city, fontsize=10, ha='left', va='bottom')

    plt.title("Smart Taxi Route Visualization")
    plt.xlabel("Route Step")
    plt.ylabel("Position Index")
    plt.grid(True)
    plt.show()


# ---------- GUI ----------
root = tk.Tk()
root.title("🚕 Smart Taxi Route Finder")
root.geometry("380x350")
root.config(bg="#f0f8ff")

tk.Label(root, text="🚕 Smart Taxi Route Finder", font=("Arial", 16, "bold"), bg="#f0f8ff").pack(pady=10)

tk.Label(root, text="Select Pickup Location:", bg="#f0f8ff").pack()
pickup_city = ttk.Combobox(root, values=list(city_map.keys()))
pickup_city.pack(pady=5)

tk.Label(root, text="Select Drop Location:", bg="#f0f8ff").pack()
drop_city = ttk.Combobox(root, values=list(city_map.keys()))
drop_city.pack(pady=5)

tk.Button(root, text="Find Best Route", command=find_route, bg="#90ee90", font=("Arial", 12)).pack(pady=20)

tk.Label(root, text="Developed by Rohan Kumar 🧠", bg="#f0f8ff", fg="gray").pack(side="bottom", pady=10)

root.mainloop()
