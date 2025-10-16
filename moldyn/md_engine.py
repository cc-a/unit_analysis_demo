import numpy as np
from typing import Annotated

from .unit_types import (
    kg,
    kg_per_second_squared,
    scalar,
    seconds,
    meters,
    meters_per_second,
    newtons,
    joules,
)


class HarmonicOscillatorMD:
    def __init__(
        self,
        mass: kg[float],
        k: kg_per_second_squared[float],
        dt: seconds[float],
        initial_positions: meters[np.ndarray],
        initial_velocities: meters_per_second[np.ndarray],
    ):
        self.mass = mass
        self.k = k
        self.dt = dt
        self.positions: meters[np.ndarray] = initial_positions.copy()
        self.velocities: meters_per_second[np.ndarray] = initial_velocities.copy()
        self.n_particles = self.positions.shape[0]

    def compute_forces(self, positions: meters[np.ndarray]) -> newtons[np.ndarray]:
        # For two particles, the force is -k * (x1 - x2) for each, with opposite sign
        # F1 = -k * (x1 - x2)
        # F2 = -k * (x2 - x1) = k * (x1 - x2)
        delta = positions[0] - positions[1]
        force: newtons[np.ndarray] = np.zeros_like(positions)
        force[0] = -self.k * delta
        force[1] = self.k * delta
        return force

    def velocity_verlet_step(self) -> None:
        # Calculate forces at current positions
        forces = self.compute_forces(self.positions)
        # Update positions
        scale: scalar[float] = 0.5
        self.positions += (
            self.velocities * self.dt + scale * forces / self.mass * self.dt**2
        )
        # Calculate new forces
        new_forces = self.compute_forces(self.positions)
        # Update velocities
        self.velocities += scale * (forces + new_forces) / self.mass * self.dt

    def kinetic_energy(self) -> joules[float]:
        # KE = 0.5 * m * v^2 for each particle
        scale: scalar[float] = 0.5
        summed_squares: Annotated[float, "unit:m^2.s^-2"] = np.sum(self.velocities**2)
        return scale * self.mass * summed_squares

    def potential_energy(self) -> joules[float]:
        # PE = 0.5 * k * (x1 - x2)^2
        scale: scalar[float] = 0.5
        delta = self.positions[0] - self.positions[1]
        return scale * self.k * delta**2

    def total_energy(self) -> joules[float]:
        return self.kinetic_energy() + self.potential_energy()

    def run(self, n_steps: int) -> joules[np.ndarray]:
        energies: joules[list[float]] = []
        for step in range(n_steps):
            self.velocity_verlet_step()
            energies.append(self.total_energy())
            if step % 100 == 0:
                print(
                    f"Step {step}: "
                    f"Positions = {self.positions}, "
                    f"Velocities = {self.velocities}, "
                    f"Total Energy = {energies[-1]}"
                )
        energies_arr: joules[np.ndarray] = np.array(energies)
        return energies_arr
