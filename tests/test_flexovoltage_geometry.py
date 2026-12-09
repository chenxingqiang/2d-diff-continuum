"""维度审计里曲率与裸 flexovoltage 的解析关系。"""

import math
import unittest

from computations.audit.dimensional_flexovoltage import (
    circular_arc_curvature,
    gaussian_peak_curvature,
    open_circuit_flexovoltage,
    sinusoid_peak_curvature,
)


class GeometryTests(unittest.TestCase):
    def test_sinusoid_peak_matches_second_derivative(self):
        height = 1.5e-9
        length = 40e-9
        self.assertAlmostEqual(
            sinusoid_peak_curvature(height, length),
            height * (2 * math.pi / length) ** 2,
        )

    def test_gaussian_peak_matches_fwhm_definition(self):
        height = 1e-9
        fwhm = 20e-9
        self.assertAlmostEqual(
            gaussian_peak_curvature(height, fwhm),
            8 * math.log(2) * height / fwhm**2,
        )

    def test_circular_arc_uses_sagitta_radius(self):
        height = 2e-9
        chord = 50e-9
        radius = chord**2 / (8 * height) + height / 2
        self.assertAlmostEqual(circular_arc_curvature(height, chord), 1 / radius)

    def test_shallow_arc_is_not_radius_equal_chord(self):
        height = 1e-9
        chord = 50e-9
        radius = 1 / circular_arc_curvature(height, chord)
        shallow = chord**2 / (8 * height)
        self.assertGreater(radius, chord)
        self.assertAlmostEqual(radius, shallow + height / 2)

    def test_flexovoltage_is_phi_times_curvature(self):
        phi = -0.9e-10
        curvature = 1 / 10e-9
        self.assertAlmostEqual(open_circuit_flexovoltage(phi, curvature), phi * curvature)

    def test_rejects_nonpositive_length(self):
        with self.assertRaises(ValueError):
            sinusoid_peak_curvature(1e-9, 0.0)


if __name__ == "__main__":
    unittest.main()
