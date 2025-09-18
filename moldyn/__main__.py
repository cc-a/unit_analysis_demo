import numpy as np

from .md_engine import HarmonicOscillatorMD
from .unit_types import (
    kg,
    kg_per_second_squared,
    seconds,
    meters,
    meters_per_second,
)

# Parameters for the harmonic oscillator
mass: kg[float] = 1.0  # Mass of each particle (kg)
k: kg_per_second_squared[float] = 1.0  # Spring constant (N/m = kg/s^2)
dt: seconds[float] = 0.01  # Time step (s)
n_steps: int = 1000  # Number of simulation steps


if __name__ == "__main__":
    # Initial conditions: particles at +1 and -1 meters, both at rest
    initial_positions: meters[np.ndarray] = np.array([1.0, -1.0])
    initial_velocities: meters_per_second[np.ndarray] = np.array([0.0, 0.0])

    engine = HarmonicOscillatorMD(
        mass=mass,
        k=k,
        dt=dt,
        initial_positions=initial_positions,
        initial_velocities=initial_velocities,
    )

    print(
        "Starting molecular dynamics simulation (harmonic oscillator, NVE ensemble)..."
    )
    energies = engine.run(n_steps=n_steps)
    print("Simulation complete.")
    print(f"Final positions: {engine.positions}")
    print(f"Final velocities: {engine.velocities}")
    print(f"Final total energy: {engine.total_energy()}")
