# Cell Seeding Calculator

## Project Overview

The Cell Seeding Calculator is a web application designed to help researchers and laboratory students calculate the volumes and cell concentrations required for cell seeding experiments.

The application simplifies cell seeding calculations by allowing users to enter their experimental parameters and automatically calculate the required cell suspension and culture medium volumes.

The goal is to reduce manual calculations, minimize pipetting errors, and make cell seeding experiments easier to plan.

## Main Features

### 1. User Input

Users will be able to enter the following parameters:

- **Target cell number per well:** The desired number of cells in each well.
- **Number of wells:** The total number of wells to be seeded.
- **Final volume per well:** The desired volume in each well (µL or mL).
- **Stock cell concentration:** The concentration of the available cell suspension (cells/mL).

### 2. Calculations

Based on the user inputs, the application will automatically calculate:

- **Total number of cells required:** Target cells per well multiplied by the number of wells.
- **Total final volume:** Final volume per well multiplied by the number of wells.
- **Required cell suspension volume:** Total required cells divided by stock cell concentration.
- **Culture medium volume:** Total final volume minus the required cell suspension volume.
- **Final cell concentration:** Total required cells divided by total final volume.

### 3. Results Display

The application will display the calculated results in a clear and organized format.

Results should include:
- Total number of cells required.
- Total cell suspension volume to take from the stock.
- Total culture medium volume to add.
- Final volume of the complete cell suspension.
- Final cell concentration.

All volume results should be displayed in µL and mL where appropriate.

### 4. Input Validation

The application should validate all user inputs.

- All numerical values must be positive.
- Empty fields should not be accepted.
- The number of wells must be a positive integer.
- The stock concentration must be greater than zero.
- The calculated cell suspension volume cannot exceed the total final volume.

If invalid inputs are provided, the application should display a clear and helpful error message.

### 5. User Interface

The application should have a simple, clean, and user-friendly interface.

The interface should include:
- A title: Cell Seeding Calculator.
- Clearly labeled input fields.
- A Calculate button.
- A results section.
- An error message section when necessary.
- A Reset button to clear all inputs and results.

The design should be modern, intuitive, and suitable for use in a biological research laboratory.

## Technical Requirements

The application should be developed using:

- **Python:** Main programming language.
- **Flask:** Web application framework.
- **HTML:** Structure of the web interface.
- **CSS:** Styling and layout.

## Project Structure

The project should have the following structure:

```text
Cell-Seeding-Calculator/
│
├── README.md
├── app.py
├── requirements.txt
├── .gitignore
│
├── templates/
│   └── index.html
│
└── static/
    └── style.css
```

## Application Workflow

1. The user opens the web application.
2. The user enters the experimental parameters.
3. The user clicks the Calculate button.
4. Flask processes the inputs and performs the calculations.
5. The application displays the results.
6. The user can reset the calculator and perform another calculation.

## Future Improvements

Possible future features include:

- Support for different cell culture plate formats (6, 12, 24, 48 and 96 wells).
- An option to include extra volume to account for pipetting losses.
- Saving or downloading calculation results.
- A visual summary of the experimental setup.

## Installation and Usage

1. Clone or download the repository.
2. Install the required Python packages:

```bash
pip install -r requirements.txt
```

3. Run the Flask application:

```bash
python app.py
```

4. Open the local application in a web browser at:

```text
http://127.0.0.1:5000
```

## Disclaimer

This application is intended as a calculation aid for laboratory planning. Users should verify the calculated volumes and concentrations before performing experiments.