from decimal import DecimalException

from flask import Flask, redirect, render_template, request, url_for

from calculations import (
    PLATE_FORMATS,
    calculate_seeding,
    format_number,
    parse_nonnegative_decimal,
    parse_positive_decimal,
    parse_positive_integer,
)


app = Flask(__name__)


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

        # Validate plate format.
        plate_format = values["plate_format"]

        if plate_format not in PLATE_FORMATS:
            errors.append("Please select a valid plate format.")
            plate_capacity = None
        else:
            plate_capacity = PLATE_FORMATS[plate_format]

        number_plates = parse_positive_integer(
            values["number_plates"],
            "Number of plates",
            errors,
        )

        wells_per_plate = parse_positive_integer(
            values["wells_per_plate"],
            "Number of wells per plate",
            errors,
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

        # Validate experimental parameters.
        target_cells = parse_positive_decimal(
            values["target_cells"],
            "Target cells per well",
            errors,
        )

        final_volume = parse_positive_decimal(
            values["final_volume"],
            "Final volume per well",
            errors,
        )

        stock_concentration = parse_positive_decimal(
            values["stock_concentration"],
            "Stock cell concentration",
            errors,
        )

        if values["volume_unit"] not in {"uL", "mL"}:
            errors.append(
                "Choose a supported final volume unit (µL or mL)."
            )

        extra_volume = parse_nonnegative_decimal(
            values["extra_volume"],
            "Extra volume percentage",
            errors,
        )

        # Perform calculations only if all inputs are valid.
        if not errors:
            try:
                calculation_results = calculate_seeding(
                    number_plates=number_plates,
                    wells_per_plate=wells_per_plate,
                    target_cells=target_cells,
                    final_volume=final_volume,
                    volume_unit=values["volume_unit"],
                    stock_concentration=stock_concentration,
                    extra_volume=extra_volume,
                )

                results = {
                    "plate_format": plate_format,
                    "number_plates": number_plates,
                    "wells_per_plate": wells_per_plate,
                    "extra_volume": format_number(extra_volume),
                    **calculation_results,
                }

            except ValueError as error:
                errors.append(str(error))

            except (DecimalException, OverflowError):
                errors.append(
                    "These values are outside the calculator's "
                    "numeric range. Please enter smaller, realistic values."
                )

    return render_template(
        "index.html",
        values=values,
        errors=errors,
        results=results,
    )


@app.route("/reset", methods=["GET"])
def reset():
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)