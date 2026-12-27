from decimal import Decimal, DecimalException, localcontext


PLATE_FORMATS = {
    "6": 6,
    "12": 12,
    "24": 24,
    "48": 48,
    "96": 96,
}


def parse_positive_decimal(raw_value, label, errors):
    """Parse a required, finite positive numeric input."""
    if not raw_value or not raw_value.strip():
        errors.append(f"{label} is required.")
        return None

    try:
        value = Decimal(raw_value.strip())
    except DecimalException:
        errors.append(f"{label} must be a valid number.")
        return None

    if not value.is_finite():
        errors.append(f"{label} must be a finite number.")
        return None

    if value <= 0:
        errors.append(f"{label} must be greater than zero.")
        return None

    return value


def parse_positive_integer(raw_value, label, errors):
    """Parse a required positive whole number."""
    if not raw_value or not raw_value.strip():
        errors.append(f"{label} is required.")
        return None

    try:
        value = Decimal(raw_value.strip())

        if not value.is_finite() or value <= 0:
            errors.append(f"{label} must be a positive integer.")
            return None

        if value != value.to_integral_value():
            errors.append(f"{label} must be a whole number.")
            return None

        return int(value)

    except (DecimalException, ValueError, OverflowError):
        errors.append(f"{label} must be a positive whole number.")
        return None


def parse_nonnegative_decimal(raw_value, label, errors):
    """Parse a finite number that can be zero or positive."""
    if raw_value is None or not raw_value.strip():
        errors.append(f"{label} is required.")
        return None

    try:
        value = Decimal(raw_value.strip())
    except DecimalException:
        errors.append(f"{label} must be a valid number.")
        return None

    if not value.is_finite() or value < 0:
        errors.append(f"{label} must be zero or greater.")
        return None

    return value


def format_number(value):
    """Display up to eight significant digits without unnecessary zeros."""
    rounded = Decimal(format(value, ".8g"))
    result = format(rounded, "f")

    if "." in result:
        result = result.rstrip("0").rstrip(".")

    return result or "0"


def volume_display(volume_ml):
    """Return a volume in both microliters and milliliters."""
    volume_ul = volume_ml * Decimal("1000")

    return {
        "ul": format_number(volume_ul),
        "ml": format_number(volume_ml),
    }


def calculate_seeding(
    number_plates,
    wells_per_plate,
    target_cells,
    final_volume,
    volume_unit,
    stock_concentration,
    extra_volume,
):
    """Calculate the cell suspension and medium volumes."""

    if volume_unit not in {"uL", "mL"}:
        raise ValueError("Unsupported volume unit.")

    with localcontext() as context:
        context.prec = 50

        total_wells = number_plates * wells_per_plate

        # Convert the final volume per well to mL.
        final_volume_per_well_ml = final_volume

        if volume_unit == "uL":
            final_volume_per_well_ml /= Decimal("1000")

        total_cells = target_cells * total_wells

        total_volume_ml = (
            final_volume_per_well_ml * total_wells
        )

        # Apply extra volume to compensate for pipetting losses.
        extra_factor = (
            Decimal("1") + extra_volume / Decimal("100")
        )

        prepared_cells = total_cells * extra_factor
        prepared_volume_ml = total_volume_ml * extra_factor

        # Calculate cell suspension and medium volumes.
        suspension_volume_ml = (
            prepared_cells / stock_concentration
        )

        medium_volume_ml = (
            prepared_volume_ml - suspension_volume_ml
        )

        if suspension_volume_ml > prepared_volume_ml:
            raise ValueError(
                "The required cell suspension volume exceeds "
                "the total final volume. Increase the final "
                "volume or use a more concentrated cell stock."
            )

        final_concentration = total_cells / total_volume_ml

        # Less than 1 µL may be difficult to pipette accurately.
        low_suspension_volume = (
            suspension_volume_ml < Decimal("0.001")
        )

        return {
            "total_wells": total_wells,
            "total_cells": format_number(total_cells),
            "prepared_cells": format_number(prepared_cells),
            "suspension": volume_display(suspension_volume_ml),
            "medium": volume_display(medium_volume_ml),
            "nominal_volume": volume_display(total_volume_ml),
            "final_volume": volume_display(prepared_volume_ml),
            "final_concentration": format_number(final_concentration),
            "low_suspension_volume": low_suspension_volume,
        }