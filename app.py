
import csv
from decimal import DecimalException
from io import BytesIO, StringIO

from flask import (
    Flask,
    redirect,
    render_template,
    request,
    send_file,
    url_for,
)

from calculations import (
    PLATE_FORMATS,
    calculate_seeding,
    calculate_serial_dilution,
    format_number,
    parse_nonnegative_decimal,
    parse_positive_decimal,
    parse_positive_integer,
)


app = Flask(__name__)


# Standard plate dimensions: rows x columns.
STANDARD_PLATE_DIMENSIONS = {
    "6": (2, 3),
    "12": (3, 4),
    "24": (4, 6),
    "48": (6, 8),
    "96": (8, 12),
}


# Fields used by the Experiment Note feature.
EXPERIMENT_NOTE_FIELDS = {
    "experiment_title": "Experiment title",
    "experiment_date": "Experiment date",
    "cell_line": "Cell line",
    "passage_number": "Passage number",
    "experiment_notes": "Additional notes",
}


# Supported concentration units.
CONCENTRATION_UNITS = [
    "µg/mL",
    "ng/mL",
    "mg/mL",
    "µg/µL",
    "ng/µL",
    "M",
    "mM",
    "µM",
    "nM",
    "pM",
    "cells/mL",
]


def get_experiment_note(form_data):
    """Collect optional experiment note fields."""

    return {
        key: form_data.get(key, "").strip()
        for key in EXPERIMENT_NOTE_FIELDS
    }


def get_default_values():
    """Return the default cell seeding calculator input values."""

    return {
        "plate_format": "24",
        "number_plates": "1",
        "wells_per_plate": "24",
        "custom_rows": "4",
        "custom_columns": "8",
        "target_cells": "",
        "final_volume": "",
        "volume_unit": "uL",
        "stock_concentration": "",
        "extra_volume": "10",
    }


def get_default_serial_values():
    """Return the default serial dilution calculator input values."""

    return {
        "initial_concentration": "40",
        "concentration_unit": "µg/mL",
        "dilution_factor": "5",
        "number_of_steps": "6",
        "final_volume": "200",
        "volume_unit": "uL",
        "extra_volume": "0",
    }


def calculate_form_data(form_data):
    """Validate inputs and calculate the cell seeding volumes."""

    values = get_default_values()

    values.update({
        key: form_data.get(key, values[key])
        for key in values
    })

    errors = []
    results = None

    plate_format = values["plate_format"]

    # Determine plate capacity and dimensions.
    if plate_format == "custom":

        plate_rows = parse_positive_integer(
            values["custom_rows"],
            "Custom plate rows",
            errors,
        )

        plate_columns = parse_positive_integer(
            values["custom_columns"],
            "Custom plate columns",
            errors,
        )

        if plate_rows is not None and plate_columns is not None:
            plate_capacity = plate_rows * plate_columns
        else:
            plate_capacity = None

        plate_label = (
            f"Custom ({plate_rows} x {plate_columns})"
            if plate_rows is not None and plate_columns is not None
            else "Custom"
        )

    elif plate_format in PLATE_FORMATS:

        plate_capacity = PLATE_FORMATS[plate_format]

        plate_rows, plate_columns = (
            STANDARD_PLATE_DIMENSIONS[plate_format]
        )

        plate_label = f"{plate_format}-well"

    else:

        errors.append("Please select a valid plate format.")

        plate_capacity = None
        plate_rows = None
        plate_columns = None
        plate_label = "Unknown"

    # Validate number of plates.
    number_plates = parse_positive_integer(
        values["number_plates"],
        "Number of plates",
        errors,
    )

    # Validate number of wells used per plate.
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
            f"This plate can contain at most "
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

    # Calculate only when all inputs are valid.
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
                "plate_label": plate_label,
                "plate_rows": plate_rows,
                "plate_columns": plate_columns,
                "plate_capacity": plate_capacity,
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

    return values, errors, results


def calculate_serial_form_data(form_data):
    """Validate serial dilution inputs and calculate the dilution series."""

    values = get_default_serial_values()

    values.update({
        key: form_data.get(key, values[key])
        for key in values
    })

    errors = []
    results = None

    # Starting concentration.
    initial_concentration = parse_positive_decimal(
        values["initial_concentration"],
        "Initial concentration",
        errors,
    )

    # Dilution factor.
    dilution_factor = parse_positive_decimal(
        values["dilution_factor"],
        "Dilution factor",
        errors,
    )

    if dilution_factor is not None and dilution_factor <= 1:
        errors.append("Dilution factor must be greater than 1.")

    # Number of dilution steps.
    number_of_steps = parse_positive_integer(
        values["number_of_steps"],
        "Number of dilution steps",
        errors,
    )

    # Final volume in each tube.
    final_volume = parse_positive_decimal(
        values["final_volume"],
        "Final volume",
        errors,
    )

    # Extra volume.
    extra_volume = parse_nonnegative_decimal(
        values["extra_volume"],
        "Extra volume percentage",
        errors,
    )

    # Validate volume unit.
    if values["volume_unit"] not in {"uL", "mL"}:
        errors.append("Choose µL or mL as the volume unit.")

    # Validate concentration unit.
    if values["concentration_unit"] not in CONCENTRATION_UNITS:
        errors.append("Choose a supported concentration unit.")

    if not errors:
        try:
            calculation_results = calculate_serial_dilution(
                initial_concentration=initial_concentration,
                dilution_factor=dilution_factor,
                number_of_steps=number_of_steps,
                final_volume=final_volume,
                volume_unit=values["volume_unit"],
                extra_volume=extra_volume,
            )

            results = {
                **calculation_results,
                "concentration_unit": values["concentration_unit"],
                "volume_unit": values["volume_unit"],
            }

        except ValueError as error:
            errors.append(str(error))

        except (DecimalException, OverflowError):
            errors.append(
                "These values are outside the calculator's "
                "numeric range. Please enter smaller, realistic values."
            )

    return values, errors, results


def make_export_rows(values, results, experiment_note=None):
    """Prepare experiment data for CSV and Excel exports."""

    volume_unit = (
        "µL" if values["volume_unit"] == "uL" else "mL"
    )

    rows = [
        ["Section", "Parameter", "Value"],

        ["Inputs", "Plate format",
         results["plate_label"]],

        ["Inputs", "Plate rows",
         results["plate_rows"]],

        ["Inputs", "Plate columns",
         results["plate_columns"]],

        ["Inputs", "Plate capacity",
         results["plate_capacity"]],

        ["Inputs", "Number of plates",
         results["number_plates"]],

        ["Inputs", "Wells used per plate",
         results["wells_per_plate"]],

        ["Inputs", "Total wells used",
         results["total_wells"]],

        ["Inputs", "Target cells per well",
         values["target_cells"]],

        ["Inputs", "Final volume per well",
         f'{values["final_volume"]} {volume_unit}'],

        ["Inputs", "Stock cell concentration",
         f'{values["stock_concentration"]} cells/mL'],

        ["Inputs", "Extra volume",
         f'{results["extra_volume"]}%'],

        ["Results", "Cells required (without extra)",
         f'{results["total_cells"]} cells'],

        ["Results", "Cells to prepare (including extra)",
         f'{results["prepared_cells"]} cells'],

        ["Results", "Cell suspension volume",
         f'{results["suspension"]["ul"]} µL / '
         f'{results["suspension"]["ml"]} mL'],

        ["Results", "Culture medium volume",
         f'{results["medium"]["ul"]} µL / '
         f'{results["medium"]["ml"]} mL'],

        ["Results", "Nominal total volume",
         f'{results["nominal_volume"]["ul"]} µL / '
         f'{results["nominal_volume"]["ml"]} mL'],

        ["Results", "Final mix volume",
         f'{results["final_volume"]["ul"]} µL / '
         f'{results["final_volume"]["ml"]} mL'],

        ["Results", "Final cell concentration",
         f'{results["final_concentration"]} cells/mL'],

        ["Warnings", "Suspension volume below 1 µL",
         "Yes" if results["low_suspension_volume"] else "No"],
    ]

    # Add the Experiment Note section to the exported file.
    if experiment_note is not None:
        for field, label in EXPERIMENT_NOTE_FIELDS.items():
            rows.append([
                "Experiment Note",
                label,
                experiment_note.get(field, ""),
            ])

    return rows


def render_main_page(
    values=None,
    errors=None,
    results=None,
    experiment_note=None,
    serial_values=None,
    serial_errors=None,
    serial_results=None,
    active_tab="calculator",
):
    """Render the main application with all calculator contexts."""

    return render_template(
        "index.html",
        values=values or get_default_values(),
        errors=errors or [],
        results=results,
        experiment_note=(
            experiment_note
            if experiment_note is not None
            else get_experiment_note({})
        ),
        serial_values=serial_values or get_default_serial_values(),
        serial_errors=serial_errors or [],
        serial_results=serial_results,
        active_tab=active_tab,
    )


@app.route("/", methods=["GET", "POST"])
def index():

    if request.method == "POST":
        values, errors, results = calculate_form_data(request.form)
        experiment_note = get_experiment_note(request.form)

    else:
        values = get_default_values()
        errors = []
        results = None
        experiment_note = get_experiment_note({})

    return render_main_page(
        values=values,
        errors=errors,
        results=results,
        experiment_note=experiment_note,
        active_tab="calculator",
    )


@app.route("/serial-dilution", methods=["POST"])
def serial_dilution():
    """Calculate a serial dilution series."""

    serial_values, serial_errors, serial_results = (
        calculate_serial_form_data(request.form)
    )

    experiment_note = get_experiment_note(request.form)

    return render_main_page(
        values=get_default_values(),
        errors=[],
        results=None,
        experiment_note=experiment_note,
        serial_values=serial_values,
        serial_errors=serial_errors,
        serial_results=serial_results,
        active_tab="serial-dilution",
    )


@app.route("/export/<file_format>", methods=["POST"])
def export_results(file_format):
    """Export calculated cell seeding results as CSV or Excel."""

    if file_format not in {"csv", "xlsx"}:
        return "Unsupported export format.", 404

    values, errors, results = calculate_form_data(request.form)

    experiment_note = get_experiment_note(request.form)

    if errors or results is None:
        return render_main_page(
            values=values,
            errors=errors or [
                "Could not calculate the submitted values."
            ],
            results=None,
            experiment_note=experiment_note,
            active_tab="calculator",
        ), 400

    rows = make_export_rows(
        values,
        results,
        experiment_note,
    )

    # CSV export.
    if file_format == "csv":

        output = StringIO()
        writer = csv.writer(output)
        writer.writerows(rows)

        csv_bytes = BytesIO(
            output.getvalue().encode("utf-8-sig")
        )

        csv_bytes.seek(0)

        return send_file(
            csv_bytes,
            mimetype="text/csv; charset=utf-8",
            as_attachment=True,
            download_name="cell_seeding_summary.csv",
        )

    # Excel export.
    try:
        from openpyxl import Workbook
        from openpyxl.styles import Font, PatternFill, Alignment

    except ImportError:
        return (
            "Excel export requires openpyxl. "
            "Install it using: python -m pip install openpyxl",
            500,
        )

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = "Seeding Summary"

    for row in rows:
        worksheet.append(row)

    # Format the header row.
    for cell in worksheet[1]:
        cell.font = Font(bold=True, color="FFFFFF")
        cell.fill = PatternFill(
            "solid",
            fgColor="315B4B",
        )
        cell.alignment = Alignment(vertical="center")

    worksheet.freeze_panes = "A2"
    worksheet.auto_filter.ref = worksheet.dimensions

    worksheet.column_dimensions["A"].width = 20
    worksheet.column_dimensions["B"].width = 42
    worksheet.column_dimensions["C"].width = 45

    # Make longer experiment notes easier to read.
    for row in worksheet.iter_rows(min_row=2):
        row[2].alignment = Alignment(
            vertical="top",
            wrap_text=True,
        )

    excel_bytes = BytesIO()
    workbook.save(excel_bytes)
    excel_bytes.seek(0)

    return send_file(
        excel_bytes,
        mimetype=(
            "application/vnd.openxmlformats-officedocument."
            "spreadsheetml.sheet"
        ),
        as_attachment=True,
        download_name="cell_seeding_summary.xlsx",
    )


@app.route("/reset", methods=["GET"])
def reset():
    return redirect(url_for("index"))


if __name__ == "__main__":
    app.run(debug=True, port=5001)
