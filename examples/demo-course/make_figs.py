"""Draw the figures used by the demo problems into fig/. Run: python make_figs.py"""
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

x = np.linspace(-0.2, 1.3, 300)
fig, ax = plt.subplots(figsize=(3, 3))
ax.plot(x, x, label="$y=x$")
ax.plot(x, x**2, label="$y=x^2$")
xs = np.linspace(0, 1, 100)
ax.fill_between(xs, xs**2, xs, alpha=0.25)
ax.plot([0, 1], [0, 1], "ko", ms=4)
ax.axhline(0, color="k", lw=0.8); ax.axvline(0, color="k", lw=0.8)
ax.set_aspect("equal"); ax.set_xlim(-0.2, 1.3); ax.set_ylim(-0.2, 1.3)
ax.legend(frameon=False, loc="upper left")
fig.tight_layout(); fig.savefig("fig/area.png", dpi=160)
