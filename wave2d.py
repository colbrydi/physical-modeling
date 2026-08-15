"""Starter implementation for a 2D wave-equation simulation.

This module is meant to support the course physical-modeling workflow:
- prototype in a notebook,
- refactor the working code into a reusable script,
- add tests and quality checks,
- run the project in a local environment and on the HPCC.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np


@dataclass
class Wave2DConfig:
    """Configuration for the 2D wave equation example."""

    nx: int = 128
    ny: int = 128
    dx: float = 1.0
    dy: float = 1.0
    c: float = 1.0
    dt: float = 0.01
    nt: int = 200
    output_dir: str = "results"


def initialize_wave_field(nx: int, ny: int, center_x: float | None = None, center_y: float | None = None) -> np.ndarray:
    """Create a smooth Gaussian pulse in a 2D domain."""
    x = np.linspace(0, 1, nx)
    y = np.linspace(0, 1, ny)
    xx, yy = np.meshgrid(x, y, indexing="ij")

    if center_x is None:
        center_x = 0.5
    if center_y is None:
        center_y = 0.5

    sigma = 0.08
    field = np.exp(-((xx - center_x) ** 2 + (yy - center_y) ** 2) / (2 * sigma**2))
    return field


def advance_wave(u: np.ndarray, u_prev: np.ndarray, c: float, dt: float, dx: float, dy: float) -> np.ndarray:
    """Advance the 2D wave equation by one time step using a finite-difference stencil."""
    if u.shape != u_prev.shape:
        raise ValueError("Current and previous fields must have the same shape.")

    r_x = (c * dt / dx) ** 2
    r_y = (c * dt / dy) ** 2

    u_next = np.zeros_like(u)

    u_next[1:-1, 1:-1] = (
        2 * u[1:-1, 1:-1]
        - u_prev[1:-1, 1:-1]
        + r_x * (u[2:, 1:-1] - 2 * u[1:-1, 1:-1] + u[:-2, 1:-1])
        + r_y * (u[1:-1, 2:] - 2 * u[1:-1, 1:-1] + u[1:-1, :-2])
    )

    u_next[0, :] = 0.0
    u_next[-1, :] = 0.0
    u_next[:, 0] = 0.0
    u_next[:, -1] = 0.0

    return u_next


def simulate_wave(config: Wave2DConfig) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Run the basic 2D wave simulation and return the history of the field."""
    if config.nx <= 2 or config.ny <= 2:
        raise ValueError("Grid dimensions must be greater than 2 to support a stencil.")

    if config.dt <= 0 or config.dx <= 0 or config.dy <= 0:
        raise ValueError("dt, dx, and dy must all be positive.")

    u = initialize_wave_field(config.nx, config.ny)
    u_prev = u.copy()
    history = np.zeros((config.nt, config.nx, config.ny), dtype=float)
    history[0] = u

    for step in range(1, config.nt):
        u_next = advance_wave(u, u_prev, config.c, config.dt, config.dx, config.dy)
        u_prev, u = u, u_next
        history[step] = u

    return history, u, np.arange(config.nt)


def save_snapshot(field: np.ndarray, filename: str) -> None:
    """Save a single 2D field snapshot as a PNG."""
    output_path = Path(filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    plt.figure(figsize=(6, 6))
    plt.imshow(field, cmap="viridis", origin="lower")
    plt.colorbar(label="u(x, y, t)")
    plt.title("2D wave field")
    plt.tight_layout()
    plt.savefig(output_path, dpi=150)
    plt.close()


def save_movie(history: np.ndarray, output_filename: str, fps: int = 15) -> None:
    """Save a movie from a history array using ffmpeg if available.

    This is meant to be a classroom-friendly example. The goal is to give students
    an easy way to generate a visual summary of the simulation.
    """
    output_path = Path(output_filename)
    output_path.parent.mkdir(parents=True, exist_ok=True)

    frames_dir = output_path.parent / "frames"
    frames_dir.mkdir(parents=True, exist_ok=True)

    for idx, frame in enumerate(history):
        plt.figure(figsize=(6, 6))
        plt.imshow(frame, cmap="viridis", origin="lower")
        plt.colorbar(label="u(x, y, t)")
        plt.title(f"2D wave field, step {idx}")
        plt.tight_layout()
        frame_path = frames_dir / f"frame_{idx:04d}.png"
        plt.savefig(frame_path, dpi=120)
        plt.close()

    import subprocess

    ffmpeg_cmd = [
        "ffmpeg",
        "-y",
        "-framerate",
        str(fps),
        "-i",
        str(frames_dir / "frame_%04d.png"),
        "-pix_fmt",
        "yuv420p",
        str(output_path),
    ]

    subprocess.run(ffmpeg_cmd, check=True)


if __name__ == "__main__":
    config = Wave2DConfig()
    history, final_state, _ = simulate_wave(config)
    save_snapshot(final_state, "results/final_state.png")
    save_movie(history, "results/wave2d_movie.mp4")
    print(f"Saved results to {config.output_dir}")
