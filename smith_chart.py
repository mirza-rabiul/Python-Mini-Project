
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle

# ==========================================
# CUSTOM SMITH CHART
# ==========================================

fig, ax = plt.subplots(figsize=(11, 11))

ax.set_aspect('equal')
ax.set_xlim(-1.05, 1.05)
ax.set_ylim(-1.05, 1.05)

# ==========================================
# 1. UNIT CIRCLE
# ==========================================

unit_circle = Circle(
    (0, 0), 1,
    fill=False,
    color='black',
    linewidth=2
)

ax.add_patch(unit_circle)

# Clipping boundary
clip_circle = Circle(
    (0, 0), 1,
    transform=ax.transData
)

# ==========================================
# 2. RESISTANCE CIRCLES (20)
# ==========================================

# Equal spacing of circle centers
r_positions = np.linspace(0.05, 0.95, 20)

for c in r_positions:

    # Convert center coordinate to resistance
    r = c / (1 - c)

    center = r / (1 + r)
    radius = 1 / (1 + r)

    circle = Circle(
        (center, 0),
        radius,
        fill=False,
        color='blue',
        linewidth=0.8,
        alpha=0.75
    )

    circle.set_clip_path(clip_circle)
    ax.add_patch(circle)

# ==========================================
# 3. REACTANCE CIRCLES (20)
# ==========================================

# Equal angular spacing
angles = np.linspace(0.05, np.pi - 0.05, 10)

for angle in angles:

    # Reactance value
    xv = 1 / np.tan(angle / 2)

    for sign in [1, -1]:

        xval = sign * xv

        center = (1, 1 / xval)
        radius = abs(1 / xval)

        circle = Circle(
            center,
            radius,
            fill=False,
            color='red',
            linewidth=0.8,
            alpha=0.75
        )

        circle.set_clip_path(clip_circle)
        ax.add_patch(circle)

# ==========================================
# 4. REAL AND IMAGINARY AXES
# ==========================================

ax.axhline(
    0,
    color='black',
    linewidth=0.8
)

ax.axvline(
    0,
    color='gray',
    linewidth=0.5,
    linestyle='--'
)

# ==========================================
# 5. CUSTOM IMPEDANCE POINT
# ==========================================

# Normalized impedance
z = 0.5 + 1.0j

# Reflection coefficient
gamma = (z - 1) / (z + 1)

ax.scatter(
    gamma.real,
    gamma.imag,
    color='green',
    s=100,
    zorder=5,
    label='Load Impedance'
)

ax.annotate(
    f'Z = {z.real}+j{z.imag}',
    (gamma.real, gamma.imag),
    xytext=(10, 10),
    textcoords='offset points',
    fontsize=11
)

# ==========================================
# 6. VSWR CIRCLE
# ==========================================

rho = abs(gamma)

vswr_circle = Circle(
    (0, 0),
    rho,
    fill=False,
    color='green',
    linestyle='--',
    linewidth=1.5,
    label='VSWR Circle'
)

vswr_circle.set_clip_path(clip_circle)
ax.add_patch(vswr_circle)

# ==========================================
# 7. GRAPH SETTINGS
# ==========================================

ax.set_title(
    'Custom Smith Chart',
    fontsize=18,
    fontweight='bold'
)

ax.set_xlabel('Real(Γ)', fontsize=12)
ax.set_ylabel('Imaginary(Γ)', fontsize=12)

ax.grid(False)
ax.legend(loc='upper right')

plt.tight_layout()

# ==========================================
# 8. SAVE AND SHOW
# ==========================================

plt.savefig(
    'custom_smith_chart.png',
    dpi=300,
    bbox_inches='tight'
)

plt.show()
