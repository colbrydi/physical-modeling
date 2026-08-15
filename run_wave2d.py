#!/usr/bin/env python3
"""Entry-point script for the 2D wave model demo."""

from __future__ import annotations

import argparse
from pathlib import Path

from wave2d import Wave2DConfig, save_movie, save_snapshot, simulate_wave


def main() -> None:
    parser = argparse.ArgumentParser(description="Run a simple 2D wave-equation simulation.")
    parser.add_argument("--nx", type=int, default=128, help="Number of grid points in x.")
    parser.add_argument("--ny", type=int, default=128, help="Number of grid points in y.")
    parser.add_argument("--nt", type=int, default=200, help="Number of time steps.")
    parser.add_argument("--dt", type=float, default=0.01, help="Time-step size.")
    parser.add_argument("--c", type=float, default=1.0, help="Wave speed.")
    parser.add_argument("--output-dir", type=str, default="results", help="Directory to save outputs.")
    parser.add_argument("--movie", action="store_true", help="Generate a movie from the simulation history.")
    args = parser.parse_args()

    config = Wave2DConfig(
        nx=args.nx,
        ny=args.ny,
        nt=args.nt,
        dt=args.dt,
        c=args.c,
        output_dir=args.output_dir,
    )

    history, final_state, _ = simulate_wave(config)
    Path(config.output_dir).mkdir(parents=True, exist_ok=True)
    save_snapshot(final_state, f"{config.output_dir}/final_state.png")

    if args.movie:
        save_movie(history, f"{config.output_dir}/wave2d_movie.mp4")

    print(f"Simulation complete. Outputs saved in {config.output_dir}")


if __name__ == "__main__":
    main()
