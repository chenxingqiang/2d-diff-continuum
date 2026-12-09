"""维度审计里曲率与裸 flexovoltage 的解析关系。"""

import math
import unittest

from computations.audit.dimensional_flexovoltage import (
    circular_arc_curvature,
    circular_arc_signed_peak_curvature,
    gaussian_peak_curvature,
    open_circuit_flexovoltage,
    sinusoid_peak_curvature,
    sinusoid_signed_peak_curvature,
    sweep,
)
from computations.audit.identifiability import (
    barrier_jacobian,
    column_scaled_rank,
    potential_in_covariate_span,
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

    def test_sweep_keeps_every_length_for_every_height(self):
        heights = (0.2e-9, 1e-9, 2e-9, 3e-9, 4e-9, 5e-9)
        lengths = (3e-9, 20e-9, 40e-9, 60e-9, 80e-9, 100e-9)
        profiles = ("sinusoid", "gaussian_fwhm", "circular_arc")
        rows = sweep((value for value in heights), (value for value in lengths), -0.8e-10)
        expected = {
            (profile, height * 1e9, length * 1e9)
            for profile in profiles
            for height in heights
            for length in lengths
        }
        observed = [(row["profile"], row["h_nm"], row["L_nm"]) for row in rows]
        self.assertEqual(set(observed), expected)
        self.assertEqual(len(observed), len(expected))

    def test_upward_bump_has_negative_peak_curvature(self):
        self.assertLess(sinusoid_signed_peak_curvature(2e-9, 20e-9), 0)
        self.assertAlmostEqual(
            circular_arc_signed_peak_curvature(2e-9, 20e-9),
            -circular_arc_curvature(2e-9, 20e-9),
        )

    def test_flexovoltage_collinear_with_curvature_is_rank_deficient(self):
        phi = -0.9e-10
        samples = [
            (0.0, 1.0e8, None),
            (0.02, 2.0e8, None),
            (0.04, 4.0e8, None),
            (0.01, 8.0e8, None),
        ]
        coupled = barrier_jacobian(samples, phi)
        self.assertEqual(column_scaled_rank(coupled), 3)
        self.assertTrue(potential_in_covariate_span(coupled))
        proportional_to_strain = barrier_jacobian(
            [(strain, curvature, strain) for strain, curvature, _ in samples],
            phi,
        )
        self.assertLess(column_scaled_rank(proportional_to_strain), 4)
        self.assertTrue(potential_in_covariate_span(proportional_to_strain))
        independent = barrier_jacobian(
            [
                (0.0, 1.0e8, 0.02),
                (0.02, 2.0e8, -0.01),
                (0.04, 4.0e8, 0.03),
                (0.01, 8.0e8, 0.0),
            ],
            phi,
        )
        self.assertEqual(column_scaled_rank(independent), 4)
        self.assertFalse(potential_in_covariate_span(independent))


if __name__ == "__main__":
    unittest.main()
