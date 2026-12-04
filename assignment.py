
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from IPython.display import HTML, display

# Inputs
amplitude = float(input("Enter amplitude: "))
frequency = float(input("Enter frequency in Hz: "))
phase = float(input("Enter phase in degrees: "))
damping_coefficient = float(input("Enter damping coefficient: "))

phase = np.radians(phase)

# Time
duration = 10
t = np.linspace(0, duration, 300)

# Calculation
y = amplitude * np.exp(-damping_coefficient * t) * np.cos(2 * np.pi * frequency * t + phase)

# Graph
fig, ax = plt.subplots(figsize=(10, 5))

ax.set_xlim(0, duration)
ax.set_ylim(-abs(amplitude)*1.2, abs(amplitude)*1.2)

ax.set_title("ANIMATED DAMPED COS WAVE")
ax.set_xlabel("Time in seconds")
ax.set_ylabel("Displacement")
ax.grid(True)

# Initial points
line, = ax.plot([], [], "b-", linewidth=2)
point, = ax.plot([], [], "ro")

# Animation
def update(frame):
    line.set_data(t[:frame+1], y[:frame+1])
    point.set_data([t[frame]], [y[frame]])
    return line, point

animation = FuncAnimation(
    fig,
    update,
    frames=len(t),
    interval=30,
    blit=True
)

plt.close(fig)

display(HTML(animation.to_jshtml()))
