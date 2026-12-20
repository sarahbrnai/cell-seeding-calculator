from decimal import Decimal, DecimalException, localcontext

from flask import Flask, redirect, render_template, request, url_for


app = Flask(__name__)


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


def format_number(value):
	"""Display up to eight significant digits without unnecessary zeros."""
	rounded = Decimal(format(value, ".8g"))
	result = format(rounded, "f")
	if "." in result:
		result = result.rstrip("0").rstrip(".")
	return result or "0"


@app.route("/", methods=["GET", "POST"])
def index():
	values = {
		"target_cells": "",
		"wells": "",
		"final_volume": "",
		"volume_unit": "uL",
		"stock_concentration": "",
	}
	errors = []
	results = None

	if request.method == "POST":
		values.update({key: request.form.get(key, "") for key in values})
		if values["volume_unit"] not in {"uL", "mL"}:
			values["volume_unit"] = "uL"
			errors.append("Choose a supported final volume unit (µL or mL).")

		target_cells = parse_positive_decimal(
			values["target_cells"], "Target cells per well", errors
		)
		raw_wells = values["wells"].strip()
		wells = None
		if not raw_wells:
			errors.append("Number of wells is required.")
		else:
			try:
				wells_value = Decimal(raw_wells)
				if not wells_value.is_finite() or wells_value <= 0:
					errors.append("Number of wells must be a positive integer.")
				elif wells_value != wells_value.to_integral_value():
					errors.append("Number of wells must be a whole number.")
				else:
					wells = int(wells_value)
			except (DecimalException, ValueError, OverflowError):
				errors.append("Number of wells must be a positive whole number.")

		final_volume = parse_positive_decimal(
			values["final_volume"], "Final volume per well", errors
		)
		stock_concentration = parse_positive_decimal(
			values["stock_concentration"], "Stock cell concentration", errors
		)

		if not errors:
			try:
				with localcontext() as context:
					context.prec = 50

					# Convert the entered well volume to mL before applying the
					# cell-concentration equation, which is expressed per mL.
					final_volume_per_well_ml = final_volume
					if values["volume_unit"] == "uL":
						final_volume_per_well_ml /= Decimal("1000")

					total_cells = target_cells * wells
					total_volume_ml = final_volume_per_well_ml * wells
					suspension_volume_ml = total_cells / stock_concentration
					medium_volume_ml = total_volume_ml - suspension_volume_ml

					# A negative medium volume means the stock is too dilute
					# to deliver the target cell count in the requested volume.
					if suspension_volume_ml > total_volume_ml:
						errors.append(
							"The required cell suspension volume exceeds the total "
							"final volume. Increase the final volume or use a more "
							"concentrated cell stock."
						)
					else:
						final_concentration = total_cells / total_volume_ml

						def volume_display(volume_ml):
							volume_ul = volume_ml * Decimal("1000")
							return {
								"ul": format_number(volume_ul),
								"ml": format_number(volume_ml),
							}

						results = {
							"total_cells": format_number(total_cells),
							"suspension": volume_display(suspension_volume_ml),
							"medium": volume_display(medium_volume_ml),
							"final_volume": volume_display(total_volume_ml),
							"final_concentration": format_number(final_concentration),
						}
			except DecimalException:
				errors.append(
					"These values are outside the calculator's numeric range. "
					"Please enter smaller, realistic values."
				)

	return render_template("index.html", values=values, errors=errors, results=results)


@app.route("/reset", methods=["GET"])
def reset():
	return redirect(url_for("index"))


if __name__ == "__main__":
	app.run(debug=True, port=5001)
