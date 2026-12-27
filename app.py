
from decimal import Decimal, DecimalException, localcontext

from flask import Flask, redirect, render_template, request, url_for


app = Flask(__name__)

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


@app.route("/", methods=["GET", "POST"])
def index():

    values = {
        "plate_format": "24",
        "number_plates": "1",
        "wells_per_plate": "24",
        "target_cells": "",
        "final_volume": "",
        "volume_unit": "uL",
        "stock_concentration": "",
        "extra_volume": "10",
    }

    errors = []
    results = None

    if request.method == "POST":

        values.update({
            key: request.form.get(key, "")
            for key in values
        })

        # Validate plate format
        plate_format = values["plate_format"]

        if plate_format not in PLATE_FORMATS:
            errors.append("Please select a valid plate format.")
            plate_capacity = None
        else:
            plate_capacity = PLATE_FORMATS[plate_format]

        # Validate number of plates
        number_plates = parse_positive_integer(
            values["number_plates"],
            "Number of plates",
            errors
        )

        # Validate number of wells per plate
        wells_per_plate = parse_positive_integer(
            values["wells_per_plate"],
            "Number of wells per plate",
            errors
        )

        if (
            plate_capacity is not None
            and wells_per_plate is not None
            and wells_per_plate > plate_capacity
        ):
            errors.append(
                f"A {plate_format}-well plate can contain at most "
                f"{plate_capacity} wells."
            )

        # Validate experimental parameters
        target_cells = parse_positive_decimal(
            values["target_cells"],
            "Target cells per well",
            errors
        )

        final_volume = parse_positive_decimal(
            values["final_volume"],
            "Final volume per well",
            errors
        )

        stock_concentration = parse_positive_decimal(
            values["stock_concentration"],
            "Stock cell concentration",
            errors
        )

        # Validate volume unit
        if values["volume_unit"] not in {"uL", "mL"}:
            errors.append(
                "Choose a supported final volume unit (µL or mL)."
            )

        # Validate extra volume
        extra_volume = parse_nonnegative_decimal(
            values["extra_volume"],
            "Extra volume percentage",
            errors
        )

        # Perform calculations
        if not errors:

            try:
                with localcontext() as context:
                    context.prec = 50

                    # Total number of wells across all plates
                    total_wells = number_plates * wells_per_plate

                    # Convert volume to mL
                    final_volume_per_well_ml = final_volume

                    if values["volume_unit"] == "uL":
                        final_volume_per_well_ml /= Decimal("1000")

                    # Calculate the required amount without extra volume
                    total_cells = target_cells * total_wells

                    total_volume_ml = (
                        final_volume_per_well_ml * total_wells
                    )

                    # Apply extra volume to the complete suspension
                    extra_factor = (
                        Decimal("1") + extra_volume / Decimal("100")
                    )

                    prepared_cells = total_cells * extra_factor

                    prepared_volume_ml = (
                        total_volume_ml * extra_factor
                    )

                    # Calculate cell suspension volume
                    suspension_volume_ml = (
                        prepared_cells / stock_concentration
                    )

                    # Calculate culture medium volume
                    medium_volume_ml = (
                        prepared_volume_ml - suspension_volume_ml
                    )

                    # Check whether the stock is concentrated enough
                    if suspension_volume_ml > prepared_volume_ml:
                        errors.append(
                            "The required cell suspension volume exceeds "
                            "the total final volume. Increase the final "
                            "volume or use a more concentrated cell stock."
                        )

                    else:

                        # Final concentration remains unchanged
                        final_concentration = (
                            total_cells / total_volume_ml
                        )

                        results = {
                            "plate_format": plate_format,
                            "number_plates": number_plates,
                            "wells_per_plate": wells_per_plate,
                            "total_wells": total_wells,

                            "extra_volume": format_number(extra_volume),

                            "total_cells": format_number(total_cells),
                            "prepared_cells": format_number(prepared_cells),

                            "suspension": volume_display(
                                suspension_volume_ml
                            ),

                            "medium": volume_display(
                                medium_volume_ml
                            ),

                            "nominal_volume": volume_display(
                                total_volume_ml
                            ),

                            "final_volume": volume_display(
                                prepared_volume_ml
                            ),

                            "final_concentration": format_number(
                                final_concentration
                            ),
                        }

            except (DecimalException, OverflowError):
                errors.append(
                    "These values are outside the calculator's "
                    "numeric range. Please enter smaller, realistic values."
                )

    return render_template(
        "index.html",
        values=values,
        errors=errors,
        results=results
    )


@app.route("/reset", methods=["GET"])
def reset():
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
