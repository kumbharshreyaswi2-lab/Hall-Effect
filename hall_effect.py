import numpy as np
import matplotlib.pyplot as plt
from matplotlib.widgets import Slider, RadioButtons, Button
from matplotlib.animation import FuncAnimation

# ==========================================
# 3D VIRTUAL HALL EFFECT SIMULATION
# ==========================================

fig = plt.figure(figsize=(12, 8))
fig.suptitle(
    "3D VIRTUAL HALL EFFECT SIMULATION",
    fontsize=16,
    fontweight="bold"
)

# 3D Graph
ax = fig.add_axes(
    [0.04, 0.25, 0.65, 0.68],
    projection="3d"
)

ax.set_xlim(-3.5, 3.5)
ax.set_ylim(-2, 2)
ax.set_zlim(-1.5, 1.5)

ax.set_xlabel("Current Direction (X)")
ax.set_ylabel("Hall Voltage Direction (Y)")
ax.set_zlabel("Magnetic Field (Z)")

ax.set_title("Semiconductor Slab")

# ==========================================
# DRAW SEMICONDUCTOR SLAB
# ==========================================

x = [-3, 3]
y = [-1.2, 1.2]
z = [-0.3, 0.3]

for yy in y:
    for zz in z:
        ax.plot(x, [yy, yy], [zz, zz], color="cyan")

for xx in x:
    for yy in y:
        ax.plot([xx, xx], [yy, yy], z, color="cyan")

for xx in x:
    for zz in z:
        ax.plot([xx, xx], y, [zz, zz], color="cyan")

# ==========================================
# CURRENT ARROW
# ==========================================

ax.quiver(
    -2.5, 0, 0,
    2, 0, 0,
    color="orange",
    linewidth=3,
    arrow_length_ratio=0.15
)

ax.text(
    -2.5, 0.2, 0.5,
    "CURRENT (I)",
    color="orange"
)

# ==========================================
# MAGNETIC FIELD
# ==========================================

for xx in [-2, 0, 2]:
    for yy in [-0.8, 0.8]:
        ax.quiver(
            xx, yy, 0.4,
            0, 0, 0.8,
            color="purple",
            arrow_length_ratio=0.2
        )

ax.text(
    0, 1.5, 1.2,
    "MAGNETIC FIELD (B)",
    color="purple"
)

# ==========================================
# HALL VOLTAGE ARROW
# ==========================================

hall_arrow = None

ax.text(
    0, 1.1, -1,
    "HALL VOLTAGE (+Y for P, -Y for N)",
    color="green"
)

# ==========================================
# PARTICLE POSITIONS
# ==========================================

number = 20

particle_x = np.linspace(-2.7, 2.7, number)
particle_y = np.zeros(number)
particle_z = np.zeros(number)

particles = ax.scatter(
    particle_x,
    particle_y,
    particle_z,
    color="deepskyblue",
    s=45
)

charges = ax.scatter(
    [], [], [],
    s=65,
    color="red"
)

# ==========================================
# INITIAL VALUES
# ==========================================

current = 2.0
magnetic_field = 0.5
density = 1.0
thickness = 1.0

material = "N-type"

q = 1.602e-19

# ==========================================
# HALL COEFFICIENT CALCULATION
# ==========================================

def calculate_hall_coefficient():

    n = density * 1e22

    if material == "N-type":
        return -1 / (n * q)

    else:
        return 1 / (n * q)


# ==========================================
# HALL VOLTAGE CALCULATION
# ==========================================

def calculate_voltage():

    t = thickness * 1e-3

    hall_coefficient = calculate_hall_coefficient()

    voltage = (
        hall_coefficient
        * current
        * magnetic_field
        / t
    )

    return voltage


# ==========================================
# RESULT DISPLAY
# ==========================================

result_text = fig.text(
    0.73, 0.25, "",
    fontsize=10,
    bbox=dict(
        facecolor="lightyellow",
        alpha=0.8
    )
)


def update_result():

    voltage = calculate_voltage()

    hall_coefficient = calculate_hall_coefficient()

    if voltage > 0:
        polarity = "Positive (+)"

    elif voltage < 0:
        polarity = "Negative (-)"

    else:
        polarity = "Zero"

    result_text.set_text(

        f"Material: {material}\n\n"

        f"Current: {current:.2f} A\n"

        f"Magnetic Field: {magnetic_field:.2f} T\n"

        f"Carrier Density: {density:.1f} x 10^22\n"

        f"Thickness: {thickness:.1f} mm\n\n"

        f"Hall Voltage:\n"
        f"{voltage * 1000:+.4f} mV\n\n"

        f"Polarity: {polarity}\n\n"

        f"Hall Coefficient:\n"
        f"{hall_coefficient:+.3e} m^3/C"
    )


# ==========================================
# SLIDERS
# ==========================================

ax_i = fig.add_axes([0.12, 0.17, 0.48, 0.025])
ax_b = fig.add_axes([0.12, 0.13, 0.48, 0.025])
ax_n = fig.add_axes([0.12, 0.09, 0.48, 0.025])
ax_t = fig.add_axes([0.12, 0.05, 0.48, 0.025])

slider_i = Slider(
    ax_i, "Current (A)",
    0.2, 5,
    valinit=2
)

slider_b = Slider(
    ax_b, "Magnetic Field (T)",
    0, 1.5,
    valinit=0.5
)

slider_n = Slider(
    ax_n, "Carrier Density",
    0.5, 3,
    valinit=1
)

slider_t = Slider(
    ax_t, "Thickness (mm)",
    0.5, 3,
    valinit=1
)


# ==========================================
# MATERIAL SELECTION
# ==========================================

ax_radio = fig.add_axes(
    [0.74, 0.65, 0.19, 0.15]
)

radio = RadioButtons(
    ax_radio,
    ("N-type", "P-type")
)


# ==========================================
# UPDATE SLIDERS
# ==========================================

def update_sliders(value):

    global current
    global magnetic_field
    global density
    global thickness

    current = slider_i.val
    magnetic_field = slider_b.val
    density = slider_n.val
    thickness = slider_t.val

    update_result()


slider_i.on_changed(update_sliders)
slider_b.on_changed(update_sliders)
slider_n.on_changed(update_sliders)
slider_t.on_changed(update_sliders)


# ==========================================
# CHANGE MATERIAL
# ==========================================

def change_material(label):

    global material

    material = label

    update_result()


radio.on_clicked(change_material)


# ==========================================
# RESET BUTTON
# ==========================================

ax_reset = fig.add_axes(
    [0.76, 0.52, 0.14, 0.05]
)

reset_button = Button(
    ax_reset,
    "RESET"
)


def reset(event):

    slider_i.reset()
    slider_b.reset()
    slider_n.reset()
    slider_t.reset()

    radio.set_active(0)


reset_button.on_clicked(reset)


# ==========================================
# 3D ANIMATION
# ==========================================

def animate(frame):

    global particle_x
    global hall_arrow

    if material == "N-type":

        direction = -1

        particle_color = "deepskyblue"

        charge_y = np.array(
            [-1.2] * 8 + [1.2] * 8
        )

        charge_colors = (
            ["deepskyblue"] * 8
            + ["red"] * 8
        )

    else:

        direction = 1

        particle_color = "red"

        charge_y = np.array(
            [-1.2] * 8 + [1.2] * 8
        )

        charge_colors = (
            ["red"] * 8
            + ["deepskyblue"] * 8
        )

    # Move charge carriers

    particle_x = (
        particle_x + direction * 0.07
    )

    particle_x = np.where(
        particle_x > 3,
        -3,
        particle_x
    )

    particle_x = np.where(
        particle_x < -3,
        3,
        particle_x
    )

    particles._offsets3d = (
        particle_x,
        particle_y,
        particle_z
    )

    particles.set_color(particle_color)

    # Charge separation

    charge_x = np.linspace(
        -2.5, 2.5, 8
    )

    charge_x_all = np.tile(
        charge_x, 2
    )

    charge_z = np.zeros(16)

    charges._offsets3d = (
        charge_x_all,
        charge_y,
        charge_z
    )

    charges.set_color(charge_colors)

    # Update Hall Voltage arrow

    if hall_arrow is not None:

        hall_arrow.remove()

    voltage = calculate_voltage()

    if voltage > 0:

        hall_arrow = ax.quiver(
            0, -1.6, -0.8,
            0, 2.5, 0,
            color="lime",
            linewidth=3,
            arrow_length_ratio=0.15
        )

    elif voltage < 0:

        hall_arrow = ax.quiver(
            0, 1.6, -0.8,
            0, -2.5, 0,
            color="lime",
            linewidth=3,
            arrow_length_ratio=0.15
        )

    else:

        hall_arrow = None

    return particles, charges


# ==========================================
# START SIMULATION
# ==========================================

update_result()

animation = FuncAnimation(
    fig,
    animate,
    interval=60,
    cache_frame_data=False
)

plt.show()