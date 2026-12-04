%matplotlib inline

import csv
import numpy as np
import matplotlib.pyplot as plt

planets = []
with open("planet_data.csv", "r") as file:
    reader = csv.DictReader(file)
    for row in reader:
        name = row["Planet"]
        a = float(row["a_AU"])
        b = float(row["b_AU"])
        e = np.sqrt(1 - (b**2 / a**2))
        period = np.sqrt(a**3)
        
        theta = np.linspace(0, 2*np.pi, 250)
        r = a * (1 - e**2) / (1 + e*np.cos(theta))
        x = r * np.cos(theta)
        y = r * np.sin(theta)
        planets.append({
            "name": name,
            "a": a,
            "b": b,
            "e": e,
            "period": period,
            "x": x,
            "y": y
        })

for p in planets:
    print(f"\n{p['name']}")
    print(f"  a = {p['a']:.4f} AU")
    print(f"  b = {p['b']:.4f} AU")
    print(f"  e = {p['e']:.4f}")
    print(f"  Period = {p['period']:.3f} years")

fig, ax = plt.subplots(figsize=(8, 8))
ax.scatter(0, 0,
           color='gold',
           s=25,
           label='Sun',
           zorder=5)
orbit_dots = []
max_axis = 0

for p in planets:
    ax.plot(
        p["x"],
        p["y"],
        label=f"{p['name']}"
    )
    dot, = ax.plot(
        [],
        [],
        'o',
        markersize=8
    )
    orbit_dots.append(dot)
    if p["a"] > max_axis:
        max_axis = p["a"]

ax.set_xlim(-1.3*max_axis, 1.3*max_axis)
ax.set_ylim(-1.3*max_axis, 1.3*max_axis)

ax.set_aspect('equal')
ax.grid(True)
ax.legend()
ax.set_title("Planetary Orbits")
ax.set_xlabel("x (AU)")
ax.set_ylabel("y (AU)")

from matplotlib.animation import FuncAnimation

fig, ax = plt.subplots(figsize=(8, 8))

ax.scatter(0, 0,
           color='gold',
           s=20,
           label='Sun',
           zorder=5)

orbit_dots = []

max_axis = 0

for p in planets:

    ax.plot(
        p["x"],
        p["y"],
        label=f"{p['name']}"
    )

    dot, = ax.plot(
        [],
        [],
        'o',
        markersize=8
    )

    orbit_dots.append(dot)

    if p["a"] > max_axis:
        max_axis = p["a"]

ax.set_xlim(-1.3*max_axis, 1.3*max_axis)
ax.set_ylim(-1.3*max_axis, 1.3*max_axis)

ax.set_aspect('equal')
ax.grid(True)
ax.legend()
ax.set_title("Planetary Orbits")
ax.set_xlabel("x (AU)")
ax.set_ylabel("y (AU)")


def update(frame):
    for i, p in enumerate(planets):
        orbit_index = int(
            (5 * frame / p["period"])
            % len(p["x"])
        )
        orbit_dots[i].set_data(
            [p["x"][orbit_index]],
            [p["y"][orbit_index]]
        )
    return orbit_dots

ani = FuncAnimation(
    fig,
    update,
    frames=500,
    interval=20,
    blit=False
)

from IPython.display import HTML
HTML(ani.to_jshtml())



