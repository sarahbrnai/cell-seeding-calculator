import unittest
from decimal import Decimal

from calculations import (
    calculate_seeding,
    parse_positive_decimal,
    volume_display,
)


class TestCalculations(unittest.TestCase):

    def test_calculation_with_extra_volume(self):
        results = calculate_seeding(
            number_plates=1,
            wells_per_plate=1,
            target_cells=Decimal("100000"),
            final_volume=Decimal("500"),
            volume_unit="uL",
            stock_concentration=Decimal("1000000"),
            extra_volume=Decimal("10"),
        )

        self.assertEqual(results["total_wells"], 1)
        self.assertEqual(results["total_cells"], "100000")
        self.assertEqual(results["prepared_cells"], "110000")
        self.assertEqual(results["suspension"]["ul"], "110")
        self.assertEqual(results["medium"]["ul"], "440")
        self.assertEqual(results["final_volume"]["ul"], "550")

    def test_uL_and_mL_give_same_result(self):
        common = {
            "number_plates": 1,
            "wells_per_plate": 1,
            "target_cells": Decimal("100000"),
            "stock_concentration": Decimal("1000000"),
            "extra_volume": Decimal("0"),
        }

        result_ul = calculate_seeding(
            **common,
            final_volume=Decimal("500"),
            volume_unit="uL",
        )

        result_ml = calculate_seeding(
            **common,
            final_volume=Decimal("0.5"),
            volume_unit="mL",
        )

        self.assertEqual(
            result_ul["final_volume"]["ul"],
            result_ml["final_volume"]["ul"],
        )
        self.assertEqual(
            result_ul["suspension"]["ul"],
            result_ml["suspension"]["ul"],
        )

    def test_scientific_notation_is_accepted(self):
        errors = []

        value = parse_positive_decimal(
            "1e6",
            "Stock cell concentration",
            errors,
        )

        self.assertEqual(value, Decimal("1e6"))
        self.assertEqual(errors, [])

    def test_volume_conversion(self):
        result = volume_display(Decimal("0.5"))

        self.assertEqual(result["ul"], "500")
        self.assertEqual(result["ml"], "0.5")

    def test_low_suspension_volume_warning(self):
        results = calculate_seeding(
            number_plates=1,
            wells_per_plate=1,
            target_cells=Decimal("1000"),
            final_volume=Decimal("100"),
            volume_unit="uL",
            stock_concentration=Decimal("2000000"),
            extra_volume=Decimal("0"),
        )

        self.assertEqual(results["suspension"]["ul"], "0.5")
        self.assertTrue(results["low_suspension_volume"])

    def test_no_warning_for_adequate_suspension_volume(self):
        results = calculate_seeding(
            number_plates=1,
            wells_per_plate=1,
            target_cells=Decimal("100000"),
            final_volume=Decimal("500"),
            volume_unit="uL",
            stock_concentration=Decimal("1000000"),
            extra_volume=Decimal("0"),
        )

        self.assertFalse(results["low_suspension_volume"])

    def test_rejects_unsupported_volume_unit(self):
        with self.assertRaises(ValueError):
            calculate_seeding(
                number_plates=1,
                wells_per_plate=1,
                target_cells=Decimal("100000"),
                final_volume=Decimal("500"),
                volume_unit="liters",
                stock_concentration=Decimal("1000000"),
                extra_volume=Decimal("0"),
            )

    def test_rejects_insufficient_stock_concentration(self):
        with self.assertRaises(ValueError):
            calculate_seeding(
                number_plates=1,
                wells_per_plate=1,
                target_cells=Decimal("100000"),
                final_volume=Decimal("100"),
                volume_unit="uL",
                stock_concentration=Decimal("100000"),
                extra_volume=Decimal("0"),
            )


if __name__ == "__main__":
    unittest.main()