
# User Guide — UODA DiaML

## 1. Introduction

UODA DiaML — Diabetes Prediction & Analytics System is an interactive, web-based machine learning application developed for educational diabetes prediction, dataset exploration and model performance analysis.

The application provides a user-friendly interface through which users can enter health measurements, generate predictions, explore hypothetical scenarios, process multiple records, review prediction history and download structured PDF reports.

Users do not require programming or machine learning knowledge to operate the application.

### 1.1 Purpose of This Guide

This guide explains:

- How to access and navigate the application.
- How to explore the diabetes dataset.
- How to generate individual predictions.
- How to interpret prediction results.
- How to perform What-If simulations.
- How to upload and process batch prediction files.
- How to access saved prediction records.
- How to explore machine learning performance.
- How to generate and download reports.
- How to resolve common application issues.

### 1.2 Intended Users

The application is designed for:

- University students.
- Academic instructors.
- Machine learning learners.
- Project evaluators.
- Individuals interested in educational data analysis.
- Users exploring classification-based machine learning systems.

### 1.3 Important Notice

UODA DiaML is an educational machine learning project.

It is not a medical diagnostic system, and its predictions must not be used for clinical decisions, treatment recommendations or medical diagnosis.

---

## 2. Getting Started

### 2.1 Accessing the Application

UODA DiaML operates through a web browser.

Once the application has been deployed, users can access it through its published application URL.

For local usage, the application can be launched from the project directory using:

```bash
streamlit run app.py
```

Streamlit provides a local application address, typically:

```text
http://localhost:8501
```

Open the provided address in a web browser.

Detailed installation and deployment instructions are available in the Deployment Guide.

### 2.2 Recommended Environment

For the best experience, use:

- A modern web browser.
- A desktop or laptop computer.
- A stable internet connection when accessing the deployed application.
- A sufficiently large screen for analytical charts and tables.

The application supports browser-based interaction without requiring users to install machine learning libraries on their own devices when accessing the hosted version.

### 2.3 Application Startup

When the application opens:

1. The UODA DiaML interface is displayed.
2. The navigation sidebar becomes available.
3. The Dashboard opens automatically.
4. Users can select any available application page.

No application-level user registration or login is required.

---

## 3. Application Navigation

### 3.1 Navigation Sidebar

The sidebar provides access to all six primary application pages.

| Page | Purpose |
|---|---|
| Dashboard | Explore dataset statistics and visualizations |
| Diabetes Prediction | Generate an individual prediction |
| What-If Simulator | Compare hypothetical measurement scenarios |
| Batch Prediction | Process multiple records using CSV or Excel files |
| Prediction History | Review previously saved predictions |
| Model Analytics | Explore model performance and classification behavior |

### 3.2 Switching Between Pages

To navigate between application pages:

1. Locate the navigation sidebar.
2. Select the desired page.
3. Wait for the selected interface to load.
4. Interact with the available controls.

Users can switch between pages without restarting the application.

### 3.3 Collapsing the Sidebar

The sidebar can be collapsed to provide additional screen space.

This is particularly useful when viewing:

- Wide analytical charts.
- Batch prediction tables.
- Dataset previews.
- Prediction history.
- Model performance visualizations.

The UODA DiaML logo provides consistent application branding.

---

## 4. Dashboard

The Dashboard is the default application page.

It provides an interactive overview of the Pima Indians Diabetes dataset and allows users to investigate its measurements, outcome distribution and statistical relationships.

The Dashboard contains two primary views:

- Overview
- Data Explorer

### 4.1 Dashboard Overview

Select **Overview** to access the general dataset summary.

The Overview contains:

- Dataset Overview.
- Outcome Analysis.
- Data Quality.
- Dataset Information.

### 4.2 Dataset Overview

Six summary cards present important dataset statistics.

| Summary Card | Description |
|---|---|
| Total Records | Number of observations in the dataset |
| Positive Cases | Records with a positive diabetes outcome |
| Negative Cases | Records with a negative diabetes outcome |
| Average Glucose | Mean valid glucose measurement |
| Average BMI | Mean valid body mass index |
| Average Age | Mean participant age |

The original dataset contains:

| Property | Value |
|---|---:|
| Total Records | 768 |
| Input Features | 8 |
| Outcome Classes | 2 |
| Positive Records | 268 |
| Negative Records | 500 |

Missing zero placeholders are excluded when calculating average glucose and BMI.

These statistics describe the original dataset rather than the application's saved prediction history.

### 4.3 Outcome Analysis

The Outcome Analysis section contains two complementary visualizations.

#### Outcome Distribution

Displays the distribution of observed positive and negative outcome labels.

Users can compare the relative representation of both outcome groups.

#### Class Balance

Displays:

- Number of negative records.
- Number of positive records.
- Percentage of negative records.
- Percentage of positive records.
- Negative-to-positive class ratio.

The dataset contains more negative records than positive records.

This imbalance is important when interpreting machine learning performance.

Dataset outcome percentages must not be interpreted as diabetes prevalence in the general population.

### 4.4 Data Quality

The Data Quality section explains measurement completeness within the original dataset.

#### Missing Measurement Analysis

The following measurements may contain zero placeholders representing missing information:

- Glucose.
- Blood Pressure.
- Skin Thickness.
- Insulin.
- BMI.

The application displays the number and percentage of missing measurements for each affected feature.

#### Record Completeness

This section displays:

- Complete records.
- Records with missing measurements.
- Complete record percentage.
- Incomplete record percentage.
- Total missing measurement values.

A single record may contain multiple missing measurements.

Therefore, the total number of missing measurements is different from the number of incomplete records.

#### Detailed Data Quality Statistics

Expand **View Detailed Data Quality Statistics** to inspect:

- Measurement names.
- Missing values.
- Available values.
- Missing rates.

### 4.5 Dataset Information

Expand **About the Dataset** to view:

- Dataset name.
- Number of records.
- Number of input features.
- Number of outcome classes.
- Dataset limitations.
- Missing measurement handling.

The dataset represents a specific study population and should not be considered representative of every demographic group.

---

## 5. Data Explorer

The Data Explorer provides interactive statistical analysis of the original diabetes dataset.

To access it:

1. Open the Dashboard.
2. Select **Data Explorer**.
3. Configure the Explorer Filters.
4. Select an analytical view.

### 5.1 Explorer Filters

The Diabetes Outcome filter provides three options.

| Filter | Description |
|---|---|
| All Records | Includes both outcome groups |
| Negative Only | Includes records with Outcome 0 |
| Positive Only | Includes records with Outcome 1 |

The filter summary displays:

- Number of selected records.
- Total dataset records.
- Selected positive records.
- Selected negative records.

Select **Reset Filters** to restore the default analytical settings.

Filtering does not modify the original dataset.

### 5.2 Available Analytical Views

The Data Explorer contains five analytical views.

| View | Purpose |
|---|---|
| Distributions | Explore individual measurement distributions |
| Relationships | Investigate relationships between measurements |
| Comparisons | Compare statistical characteristics across outcome groups |
| Age Groups | Explore outcomes across age categories |
| Multivariable | Investigate multiple measurements simultaneously |

### 5.3 Distributions

The Distributions view allows users to examine the distribution of an individual measurement.

To use this view:

1. Select **Distributions**.
2. Choose a measurement from the Measurement selector.
3. Adjust the Histogram Bins slider.
4. Review the displayed descriptive statistics.
5. Explore the histogram.

The Histogram Bins slider supports values from 10 to 50, in increments of 5.

The selected measurement displays four summary statistics.

| Statistic | Meaning |
|---|---|
| Valid Records | Number of available measurements |
| Mean | Arithmetic average |
| Median | Middle value of the distribution |
| Standard Deviation | Degree of measurement variability |

Additional measurement distributions are displayed below the primary chart.

Histograms help users identify:

- Common measurement ranges.
- Distribution shape.
- Concentration of observations.
- Potential skewness.
- Measurement variability.

Missing zero placeholders are excluded from affected measurement distributions and summary statistics.

### 5.4 Relationships

The Relationships view allows users to investigate statistical associations between measurements.

#### Feature Correlation Heatmap

The heatmap displays Pearson correlation coefficients between the eight input measurements.

Correlation coefficients range from -1 to +1.

| Correlation | Interpretation |
|---|---|
| Close to +1 | Strong positive linear relationship |
| Close to 0 | Weak or no linear relationship |
| Close to -1 | Strong negative linear relationship |

Correlation does not establish causation.

#### Interactive Relationship Explorer

To compare two measurements:

1. Select **Relationships**.
2. Choose an X-axis Measurement.
3. Choose a different Y-axis Measurement.
4. Review the scatter plot.
5. Inspect the Pearson Correlation value.

The application also displays the number of valid measurement pairs.

Each point in the scatter plot represents one dataset record.

Records missing either selected measurement are excluded from the relationship analysis.

Selecting the same measurement for both axes produces a warning.

### 5.5 Comparisons

The Comparisons view allows users to compare measurement distributions between positive and negative outcome groups.

To perform a comparison:

1. Select **Comparisons**.
2. Choose a measurement using Measurement to Compare.
3. Review the box plot.
4. Examine the descriptive statistics table.

#### Understanding the Box Plot

| Component | Meaning |
|---|---|
| Central Line | Median |
| Lower Box Boundary | First quartile (Q1) |
| Upper Box Boundary | Third quartile (Q3) |
| Box | Middle 50% of observed values |
| Whiskers | Typical measurement extent under the box plot rule |
| Points Beyond Whiskers | Potential outliers |

Potential outliers are not necessarily incorrect measurements.

#### Descriptive Statistics by Outcome

The comparison table displays:

- Number of valid records.
- Mean.
- Median.
- Standard deviation.
- Minimum.
- First quartile.
- Third quartile.
- Maximum.

Select **All Records** in the Explorer Filters to compare both outcome groups.

### 5.6 Age Groups

The Age Groups view presents observed diabetes outcomes across age categories.

To use this view:

1. Select **Age Groups**.
2. Review the Outcome Distribution by Age Group chart.
3. Inspect the Age-Group Statistics table.
4. Compare the observed outcome proportions.

The displayed percentages are calculated within each age group using the selected records.

For meaningful comparison between positive and negative outcomes, select **All Records**.

Age-group percentages describe dataset observations and are not individual diabetes risk estimates.

### 5.7 Multivariable Analysis

The Multivariable view allows users to investigate several measurements simultaneously.

To use the Parallel Coordinates Explorer:

1. Select **Multivariable**.
2. Select between three and six measurements.
3. Review the number of selected measurements.
4. Review the number of complete records.
5. Explore the parallel coordinates chart.

Each vertical axis represents a measurement.

Each line represents one dataset record.

Users can drag along an axis to highlight records within a selected measurement range.

Records missing any selected measurement are excluded.

At least three measurements must be selected to display the chart.

### 5.8 Detailed Measurement Statistics

Expand **Detailed Measurement Statistics** to access descriptive statistics for the currently selected dataset records.

This section provides a consolidated statistical reference for the input measurements.

Missing zero placeholders are excluded from affected statistics.

### 5.9 Potential Outlier Analysis

Expand **Potential Outlier Analysis** to inspect measurements flagged using the interquartile range method.

Outlier analysis is intended for exploratory purposes.

The application does not remove records or retrain the model based on these flags.

### 5.10 Dataset Feature Descriptions

Expand **Dataset Feature Descriptions** to view:

- Feature names.
- Measurement descriptions.
- Measurement units.

This section is useful for understanding unfamiliar dataset variables.

### 5.11 Dataset Preview

Expand **Dataset Preview** to browse original dataset records matching the selected outcome filter.

The available preview sizes are:

- 10 records.
- 25 records.
- 50 records.
- 100 records.
- All Records.

The preview displays original measurement values and readable outcome labels.

Dataset Record IDs refer to original dataset observations and are different from saved prediction history IDs.

The original dataset preview may contain zero placeholders representing missing measurements.

---

## 6. Diabetes Prediction

The Diabetes Prediction page generates an individual diabetes classification using eight numerical health measurements.

### 6.1 Opening the Prediction Page

1. Locate the navigation sidebar.
2. Select **Diabetes Prediction**.
3. Locate the measurement input section.

The input fields are initially empty so users can provide their own measurements.

### 6.2 Required Measurements

All eight measurements are required.

| Measurement | Description | Unit |
|---|---|---|
| Pregnancies | Number of pregnancies | Count |
| Glucose | Plasma glucose concentration | mg/dL |
| Blood Pressure | Diastolic blood pressure | mmHg |
| Skin Thickness | Triceps skinfold thickness | mm |
| Insulin | Two-hour serum insulin concentration | µU/mL |
| BMI | Body mass index | kg/m² |
| Diabetes Pedigree Function | Dataset-derived diabetes pedigree indicator | Numerical score |
| Age | Participant age | Years |

The Diabetes Pedigree Function is a numerical feature used by the original dataset.

It should not be replaced with an arbitrary family history count or a yes/no response.

### 6.3 Accepted Input Ranges

The application applies numerical validation rules before generating predictions.

| Measurement | Minimum | Maximum | Input Type |
|---|---:|---:|---|
| Pregnancies | 0 | 20 | Integer |
| Glucose | 1 | 600 | Integer |
| Blood Pressure | 1 | 200 | Integer |
| Skin Thickness | 1 | 150 | Integer |
| Insulin | 1 | 1500 | Integer |
| BMI | 5 | 100 | Decimal |
| Diabetes Pedigree Function | 0 | 5 | Decimal |
| Age | 21 | 120 | Integer |

These ranges are application-level validation boundaries.

They do not represent medically established healthy ranges or clinical diagnostic criteria.

### 6.4 Generating a Prediction

To generate an individual prediction:

1. Enter all eight measurements.
2. Verify the measurement units.
3. Review the entered values.
4. Select the prediction button.
5. Wait for the application to process the measurements.
6. Review the Prediction Results section.

The application validates the measurements before passing them to the trained machine learning model.

### 6.5 Example Input Records

The following fictional measurement combinations can be used to demonstrate application functionality.

| Measurement | Example A | Example B |
|---|---:|---:|
| Pregnancies | 2 | 1 |
| Glucose | 145 | 95 |
| Blood Pressure | 78 | 70 |
| Skin Thickness | 25 | 20 |
| Insulin | 110 | 80 |
| BMI | 29.5 | 23.5 |
| Diabetes Pedigree Function | 0.45 | 0.25 |
| Age | 35 | 25 |

These examples are intended for software demonstrations only.

They are not medical reference profiles.

### 6.6 Input Validation

The application checks for:

- Missing measurements.
- Invalid numerical values.
- Negative measurements.
- Values outside accepted boundaries.
- Fractional values in integer-only fields.

Invalid inputs must be corrected before a prediction can be generated.

### 6.7 Validation Warnings

Some measurements may be accepted but flagged as unusual.

A validation warning indicates that an entered value falls outside the application's configured warning boundaries.

Warnings are different from validation errors.

| Validation Status | Behavior |
|---|---|
| Valid | Prediction can proceed |
| Warning | Prediction can proceed, but the value should be reviewed |
| Error | Prediction cannot proceed until corrected |

Warnings are data-quality indicators rather than medical assessments.

### 6.8 Automatic Prediction Saving

After a successful individual prediction, the application attempts to save the prediction to the connected database.

A successfully saved prediction receives a unique prediction ID.

The application displays a saving confirmation when database storage succeeds.

The saved prediction can subsequently be accessed from Prediction History.

If database storage fails, users should not assume that the prediction has been permanently recorded.

---

## 7. Understanding Prediction Results

The Prediction Results section presents the output of the trained Random Forest classification model.

### 7.1 Prediction Classification

The model produces one of two classifications.

| Classification | Meaning |
|---|---|
| Predicted Positive | Model probability meets or exceeds the decision threshold |
| Predicted Negative | Model probability is below the decision threshold |

These classifications are machine learning outputs.

They do not establish whether an individual medically has diabetes.

### 7.2 Predicted Probability

The application displays the model's estimated positive-class probability as a percentage.

For example:

```text
Predicted Probability: 57.06%
```

This indicates the probability score produced by the trained model for the positive outcome class.

It does not represent a clinically validated probability of developing diabetes.

### 7.3 Decision Threshold

The deployed model uses a decision threshold of 0.40, equivalent to 40%.

The classification rule is:

```text
Probability >= 40% → Predicted Positive

Probability < 40%  → Predicted Negative
```

Examples:

| Model Probability | Classification |
|---:|---|
| 3.33% | Predicted Negative |
| 25.00% | Predicted Negative |
| 39.00% | Predicted Negative |
| 40.00% | Predicted Positive |
| 57.06% | Predicted Positive |
| 89.34% | Predicted Positive |

The classification is determined using the underlying model probability before display rounding.

A displayed probability close to the threshold may therefore appear rounded to the threshold value.

### 7.4 Probability Visualization

The graphical probability indicator helps users understand the model output visually.

Users should review the displayed probability together with:

- Prediction classification.
- Decision threshold.
- Entered measurements.
- Validation warnings.
- Model limitations.

### 7.5 Prediction Limitations

A positive prediction does not confirm diabetes.

A negative prediction does not rule out diabetes.

The model can produce incorrect classifications, including false positives and false negatives.

Medical concerns must be evaluated by qualified healthcare professionals.

---

## 8. What-If Simulator

The What-If Simulator is an additional educational feature that allows users to modify measurements and observe changes in model predictions.

It compares an original measurement profile with a hypothetical modified profile.

### 8.1 Opening the Simulator

1. Select **What-If Simulator** from the sidebar.
2. Choose a baseline source.
3. Establish the original measurement profile.

### 8.2 Baseline Sources

Two baseline sources are available.

| Baseline Source | Description |
|---|---|
| Manual Measurements | Enter a new set of original measurements |
| Saved Prediction | Retrieve measurements from a previously saved prediction |

The baseline represents the original reference profile used throughout the simulation.

### 8.3 Using Manual Measurements

To establish a manual baseline:

1. Select **Manual Measurements**.
2. Enter all eight required measurements.
3. Review the entered values.
4. Confirm the baseline using the available action.
5. Wait for the simulation controls to appear.

The application validates the original measurements before establishing the baseline.

### 8.4 Using a Saved Prediction

To establish a baseline from prediction history:

1. Select **Saved Prediction**.
2. Open the available prediction selector.
3. Choose a previously saved prediction.
4. Confirm the selected record.
5. Review the active baseline.

The saved prediction source requires a working database connection and available prediction records.

The original measurements are retrieved from the selected record.

### 8.5 Modifying Measurements

After establishing a baseline, the application displays interactive measurement controls.

Users can modify any of the eight input measurements:

- Pregnancies.
- Glucose.
- Blood Pressure.
- Skin Thickness.
- Insulin.
- BMI.
- Diabetes Pedigree Function.
- Age.

The application recalculates the simulated prediction as the measurements change.

The original baseline remains available for comparison.

### 8.6 Example Simulation

Consider the following fictional measurement profile.

| Measurement | Original | Simulated |
|---|---:|---:|
| Pregnancies | 3 | 3 |
| Glucose | 180 | 120 |
| Blood Pressure | 85 | 85 |
| Skin Thickness | 32 | 32 |
| Insulin | 210 | 110 |
| BMI | 35.6 | 28.4 |
| Diabetes Pedigree Function | 0.650 | 0.650 |
| Age | 42 | 42 |

Three measurements have been modified:

- Glucose.
- Insulin.
- BMI.

The simulator calculates separate model probabilities for the original and modified profiles.

This example demonstrates hypothetical model behavior rather than the expected medical effects of changing these measurements.

### 8.7 Prediction Comparison

The simulator presents a side-by-side comparison containing:

- Original prediction.
- Simulated prediction.
- Original probability.
- Simulated probability.
- Probability difference.
- Modified measurement count.

The comparison chart provides a visual representation of both probability scores.

### 8.8 Understanding Probability Changes

Probability changes are expressed in percentage points.

For example:

```text
Original Probability: 87.41%

Simulated Probability: 49.38%

Probability Change: -38.03 percentage points
```

The simulated probability is lower than the original probability.

However, both predictions remain positive because both probabilities exceed the deployed 40% threshold.

A probability change does not necessarily produce a classification change.

### 8.9 Measurement Comparison

The measurement comparison section allows users to inspect the original and simulated values.

Users can identify:

- Measurements that remain unchanged.
- Measurements that have been modified.
- Original measurement values.
- Simulated measurement values.
- Numerical differences.

This provides transparency when reviewing hypothetical scenarios.

### 8.10 Resetting the Simulation

Use the simulation reset control to restore the modified measurements to their original baseline values.

After resetting:

- Original measurements remain unchanged.
- Simulated measurements match the baseline.
- The prediction comparison is recalculated.

Users can then perform another simulation using the same baseline.

### 8.11 Changing the Baseline

Use the baseline selection controls to establish a different reference profile.

Changing the baseline allows users to begin a new simulation without continuing the previous hypothetical scenario.

### 8.12 Simulation Report

The simulator provides a PDF report generation feature.

The report documents the original and simulated measurement profiles together with their prediction results.

Users should complete the desired simulation before downloading the report.

### 8.13 Simulation Persistence

What-If simulations are not automatically saved as prediction history records.

Modifying a saved prediction within the simulator does not overwrite the original database record.

Users can preserve a simulation by downloading its PDF report.

### 8.14 Simulation Limitations

The simulator demonstrates how the trained model responds to modified inputs.

It does not establish:

- Medical causation.
- Treatment effectiveness.
- Future health outcomes.
- Clinically recommended measurement targets.
- Guaranteed changes in diabetes risk.

The simulator must not be used to determine medical treatment or lifestyle interventions.

---

## 9. Batch Prediction

The Batch Prediction page allows users to process multiple measurement records through the trained model.

Instead of entering records individually, users can upload a structured CSV or Excel file.

### 9.1 Opening Batch Prediction

1. Select **Batch Prediction** from the sidebar.
2. Review the file upload requirements.
3. Download an available template if necessary.

### 9.2 Supported File Formats

| Format | Extension |
|---|---|
| Comma-Separated Values | .csv |
| Microsoft Excel Workbook | .xlsx |

The application supports:

- Files up to 5 MB.
- Up to 5,000 data records per batch.

For Excel workbooks, the application processes the first worksheet.

Unsupported file formats must be converted before uploading.

### 9.3 Required File Columns

The batch file must contain the eight required feature columns.

```text
Pregnancies
Glucose
BloodPressure
SkinThickness
Insulin
BMI
DiabetesPedigreeFunction
Age
```

Use the provided template to avoid incorrect column names or missing features.

The Outcome column is not required because the application generates the predicted classification.

### 9.4 Downloading a Template

The application provides downloadable CSV and Excel templates.

To prepare a batch file:

1. Download the preferred template format.
2. Open the template using a spreadsheet application or text editor.
3. Review the existing column headers.
4. Replace the example records with the intended measurements.
5. Save the completed file.
6. Upload the file to UODA DiaML.

Do not rename the required measurement columns.

### 9.5 Example CSV File

```csv
Pregnancies,Glucose,BloodPressure,SkinThickness,Insulin,BMI,DiabetesPedigreeFunction,Age
2,145,78,25,110,29.5,0.45,35
1,95,70,20,80,23.5,0.25,25
3,130,82,30,125,31.2,0.62,42
0,110,72,22,90,24.8,0.31,28
5,180,88,35,210,36.4,0.85,52
```

Each row represents one independent measurement record.

The first row contains the required column headers.

### 9.6 Uploading a Batch File

To upload a file:

1. Locate the file uploader.
2. Select the prepared CSV or Excel file.
3. Wait for the application to read the file.
4. Review the validation results.

The application checks file structure and measurement quality before allowing batch prediction.

### 9.7 File-Level Validation

File-level validation checks whether the uploaded file can be processed.

Possible file-level problems include:

- Unsupported file extension.
- Empty file.
- Excessive file size.
- Excessive record count.
- Missing required columns.
- Duplicate column names.
- Invalid file structure.
- Unreadable or damaged file.

File-level errors must be resolved before predictions can proceed.

### 9.8 Record-Level Validation

Each measurement record is validated independently.

The application checks for:

- Missing values.
- Non-numerical measurements.
- Invalid negative values.
- Out-of-range measurements.
- Invalid fractional values.
- Unusual measurement values.

The validation process separates acceptable records from records containing errors.

### 9.9 Understanding Validation Results

| Record Status | Description |
|---|---|
| Clean | All measurements pass validation without warnings |
| Warning | Record is acceptable but contains a validation warning |
| Invalid | Record contains one or more validation errors |

Warning records remain eligible for prediction.

Invalid records are excluded from prediction processing.

Duplicate records may generate warnings rather than being automatically removed.

### 9.10 Smart Validation

Smart Validation allows the application to process valid records even when other records contain errors.

For example:

| Validation Summary | Count |
|---|---:|
| Uploaded Records | 7 |
| Valid Records | 4 |
| Invalid Records | 3 |
| Valid Records with Warnings | 2 |
| Clean Records | 2 |

In this example, four records are eligible for prediction.

The three invalid records are excluded.

Users can review the exact file row and measurement responsible for each validation issue.

### 9.11 Reviewing Validation Issues

Before generating predictions:

1. Review the validation summary.
2. Inspect excluded records.
3. Review validation errors.
4. Review validation warnings.
5. Decide whether to proceed with the valid records or correct the uploaded file.

File Row values identify the original row positions within the uploaded file.

Because the first row contains column headers, the first data record is identified as File Row 2.

### 9.12 Generating Batch Predictions

After reviewing the validation results:

1. Confirm the acceptable records.
2. Select the batch prediction action.
3. Wait for processing to complete.
4. Review the generated results.

The trained model generates predictions for all accepted records.

Invalid records are not passed to the prediction model.

### 9.13 Batch Prediction Summary

The results interface displays summary information including:

- Number of uploaded records.
- Number of processed records.
- Number of excluded records.
- Positive predictions.
- Negative predictions.
- Average predicted probability.

Validation warning information remains available for review.

### 9.14 Batch Result Visualizations

The Batch Prediction page provides analytical visualizations.

#### Classification Distribution

Displays the relative distribution of positive and negative predictions.

#### Probability Distribution

Displays the distribution of predicted probabilities across processed records.

The decision threshold provides a reference for understanding the classification boundary.

#### Measurement Analysis

Allows users to compare selected measurements across predicted outcome groups.

These comparisons describe the uploaded batch and its model-generated classifications.

They do not establish medical relationships.

### 9.15 Exploring Individual Batch Results

The prediction records table allows users to inspect individual results.

Available controls support:

- Searching by original file row.
- Filtering by classification.
- Filtering by validation status.
- Sorting prediction records.
- Resetting result filters.
- Selecting records for detailed inspection.

The displayed details allow users to review measurements, classifications, probabilities and associated warnings.

### 9.16 Saving Batch Predictions

Batch predictions are not automatically saved.

To preserve the generated batch:

1. Review the batch results.
2. Locate the batch saving section.
3. Select the save action.
4. Wait for database confirmation.
5. Review the saved batch information.

A successfully saved batch receives a unique batch identifier.

The batch can subsequently be accessed from Prediction History.

The application includes duplicate-saving safeguards for repeated attempts involving the same batch.

### 9.17 Exporting Batch Results

The application supports three export formats.

| Export Format | Purpose |
|---|---|
| CSV | Structured prediction records |
| Excel | Detailed workbook containing results and validation information |
| PDF | Formatted batch prediction report |

Exports can be generated without first saving the batch to the database.

An unsaved batch does not have a permanent saved batch identifier.

### 9.18 Excel Export Structure

The generated Excel workbook contains the following worksheets.

| Worksheet | Content |
|---|---|
| Summary | Batch processing statistics and metadata |
| Predictions | Successfully processed prediction records |
| Excluded Records | Records rejected during validation |
| Validation Errors | Detailed measurement validation errors |
| Validation Warnings | Non-blocking validation warnings |

The Excel export is particularly useful when users need to correct excluded records or investigate data-quality problems.

### 9.19 Batch Prediction Limitations

Batch predictions remain subject to the limitations of the trained model.

Processing a larger number of records does not establish greater medical reliability.

Batch prediction should only be used for educational analysis and software demonstrations.

---

## 10. Prediction History

The Prediction History page allows users to access prediction records previously saved to the connected database.

### 10.1 Opening Prediction History

1. Select **Prediction History** from the sidebar.
2. Wait for the application to retrieve saved records.
3. Select the desired history view.

A working database connection is required.

### 10.2 History Summary

The page displays six summary indicators.

| Indicator | Description |
|---|---|
| Total Predictions | Total number of saved prediction records |
| Positive Predictions | Saved records classified as positive |
| Negative Predictions | Saved records classified as negative |
| Individual Predictions | Records saved from individual prediction |
| Batch Predictions | Records saved through batch processing |
| Saved Batches | Number of distinct saved batches |

These statistics describe saved application predictions rather than original dataset outcomes.

### 10.3 Available History Views

| View | Purpose |
|---|---|
| All Records | Browse all saved prediction records |
| Individual Predictions | Browse individually generated predictions |
| Saved Batches | Browse saved batch prediction groups |

Select the appropriate view according to the required record type.

### 10.4 All Records

The All Records view displays both individual and batch prediction records.

Users can inspect:

- Prediction ID.
- Prediction classification.
- Predicted probability.
- Prediction source.
- Creation date.
- Associated record information.

### 10.5 Searching Prediction Records

Use the available search control to locate a prediction by its unique ID.

To find a particular record:

1. Open All Records or Individual Predictions.
2. Enter the prediction ID.
3. Review the matching result.
4. Inspect the detailed record information.

Prediction IDs are assigned when records are successfully saved.

### 10.6 Filtering Prediction Records

Depending on the selected history view, records can be filtered using:

- Prediction classification.
- Prediction source.
- Date range.
- Prediction ID.

Date filters support predefined ranges and custom date selections.

Use the reset control to restore the default filter settings.

### 10.7 Pagination

Prediction records are displayed using pagination.

Users can navigate between result pages when more records are available than can be displayed at once.

Pagination improves readability and avoids displaying the complete history in a single table.

### 10.8 Viewing Prediction Details

Select a prediction record to inspect its detailed information.

The details may include:

- Prediction ID.
- Prediction date.
- Prediction classification.
- Predicted probability.
- Decision threshold.
- Model name.
- Model version.
- All eight input measurements.
- Prediction source.
- Associated batch information.

This information provides a reference for reviewing previously generated predictions.

### 10.9 Individual Predictions

The Individual Predictions view displays records generated through the Diabetes Prediction page.

Batch prediction records are excluded from this view.

Users can search, filter and inspect individual prediction records.

### 10.10 Saved Batches

The Saved Batches view organizes batch prediction records according to their unique batch identifiers.

The batch summary includes information such as:

- Batch identifier.
- Creation date.
- Total predictions.
- Positive predictions.
- Negative predictions.
- Average predicted probability.

### 10.11 Finding a Saved Batch

To locate a saved batch:

1. Select **Saved Batches**.
2. Use the batch search control.
3. Enter the available batch identifier or a matching portion of it.
4. Select the required batch from the results.
5. Review its overview and prediction records.

### 10.12 Reviewing Batch Details

After selecting a saved batch, users can inspect:

- Batch summary statistics.
- Classification distribution.
- Average predicted probability.
- Individual batch prediction records.
- Original file row numbers.

Selecting a prediction record displays its detailed measurements and prediction information.

### 10.13 History Reports

The Prediction History page supports PDF report generation for saved prediction information.

Users can generate reports for individual saved records and the applicable prediction history selection.

When generating a complete filtered history report, the report includes matching records beyond the currently visible table page.

### 10.14 History Data Limitations

Prediction History stores successfully saved prediction records.

It does not preserve every temporary application interaction.

The following information is not automatically retained:

- Unsaved batch results.
- Temporary What-If simulations.
- Excluded batch records.
- Original batch validation error details.
- Original batch validation warning details.

Users should download batch exports when they need to preserve complete validation information.

---

## 11. Model Analytics

The Model Analytics page provides an interactive explanation of the trained Random Forest model.

It allows users to explore classification performance, feature importance, decision thresholds and model documentation.

### 11.1 Opening Model Analytics

1. Select **Model Analytics** from the sidebar.
2. Wait for the model evaluation information to load.
3. Select the desired analytical section.

### 11.2 Available Sections

| Section | Purpose |
|---|---|
| Overview | General model information and performance |
| Performance | Detailed evaluation charts and classification report |
| Features | Feature importance rankings |
| Threshold Lab | Interactive decision threshold experimentation |
| Model Card | Model configuration, methodology and limitations |

### 11.3 Overview

The Overview section contains three primary areas:

- Model at a Glance.
- Performance Signature.
- How the Model Works.

#### Model at a Glance

The section displays:

| Property | Value |
|---|---:|
| Dataset Records | 768 |
| Training Records | 614 |
| Testing Records | 154 |
| Decision Threshold | 40% |

The evaluation uses the reproduced held-out test partition.

#### Performance Signature

Five circular indicators display the model's primary evaluation metrics.

| Metric | Meaning |
|---|---|
| Accuracy | Proportion of all test predictions that are correct |
| Precision | Proportion of predicted positive cases that are actually positive |
| Recall | Proportion of actual positive cases correctly identified |
| F1 Score | Combined measure balancing precision and recall |
| ROC-AUC | Ability to distinguish positive and negative cases across thresholds |

The project's recorded evaluation results are:

| Metric | Result |
|---|---:|
| Accuracy | 72.73% |
| Precision | 57.32% |
| Recall | 87.04% |
| F1 Score | 69.12% |
| ROC-AUC | 82.20% |

These values describe performance on the project's test partition.

They do not establish clinical diagnostic reliability.

#### How the Model Works

The application illustrates four stages.

1. Health Measurements — Eight numerical measurements are provided.
2. Preprocessing — Invalid zero placeholders are handled using median imputation.
3. Random Forest — Multiple decision trees contribute to the probability estimate.
4. Classification — The probability is compared with the decision threshold.

### 11.4 Performance Studio

Select **Performance** to access detailed model evaluation.

The Performance Studio contains:

- Confusion Matrix.
- Prediction Breakdown.
- ROC Curve.
- Precision-Recall Curve.
- Classification Report.

### 11.5 Confusion Matrix

The confusion matrix compares actual outcome labels with predicted classifications.

The recorded confusion matrix at the deployed threshold is:

| Actual / Predicted | Negative | Positive |
|---|---:|---:|
| Negative | 65 | 35 |
| Positive | 7 | 47 |

The four result categories are:

| Category | Count | Meaning |
|---|---:|---|
| True Negative | 65 | Actual negative correctly predicted as negative |
| False Positive | 35 | Actual negative incorrectly predicted as positive |
| False Negative | 7 | Actual positive incorrectly predicted as negative |
| True Positive | 47 | Actual positive correctly predicted as positive |

The confusion matrix helps users understand the types of classification errors produced by the model.

### 11.6 Prediction Breakdown

The Prediction Breakdown section displays the four confusion matrix categories separately.

Users can compare correct predictions with incorrect predictions.

A model can have high recall while still producing a substantial number of false positives.

### 11.7 ROC Curve

The Receiver Operating Characteristic curve displays the relationship between:

- False Positive Rate.
- True Positive Rate.

The curve evaluates model discrimination across different classification thresholds.

The diagonal reference line represents a random classification baseline.

ROC-AUC summarizes the model's ability to distinguish positive and negative records.

A higher ROC-AUC generally indicates stronger discrimination, but it does not establish medical reliability or probability calibration.

### 11.8 Precision-Recall Curve

The Precision-Recall Curve displays the relationship between:

- Precision.
- Recall.

It illustrates the trade-off between identifying positive records and maintaining the correctness of positive predictions.

The chart includes an average precision value and a positive-class reference baseline.

### 11.9 Classification Report

The Classification Report provides detailed evaluation statistics for:

- Negative class.
- Positive class.
- Macro average.
- Weighted average.

The report displays:

| Column | Description |
|---|---|
| Precision | Correctness of predictions for the specified class |
| Recall | Proportion of actual class members correctly identified |
| F1 Score | Balance between precision and recall |
| Support | Number of actual records belonging to the class |

Macro averages give equal importance to both classes.

Weighted averages account for the number of records belonging to each class.

### 11.10 Feature Intelligence

Select **Features** to access the feature importance analysis.

The section displays:

- Three highest-ranked features.
- Feature importance percentages.
- Complete feature importance ranking chart.
- Detailed feature ranking table.

### 11.11 Understanding Feature Importance

Feature importance indicates the relative contribution of each measurement to the trained Random Forest's decision-tree splits.

Higher importance values indicate greater contribution according to the model's impurity-based importance calculation.

Feature importance does not establish:

- Medical causation.
- Clinical significance.
- Whether increasing a measurement increases or decreases an individual prediction.
- The exact reason for a particular prediction.

Expand **View detailed feature rankings** to inspect all eight input features.

### 11.12 Threshold Laboratory

The Threshold Laboratory allows users to experiment with classification thresholds without modifying the deployed model.

To use the laboratory:

1. Open Model Analytics.
2. Select **Threshold Lab**.
3. Locate the Experimental Decision Threshold slider.
4. Adjust the slider.
5. Review the updated evaluation results.

The slider supports thresholds from 0% to 100% in increments of 1%.

The deployed threshold remains 40%.

### 11.13 Live Performance

Changing the experimental threshold updates:

- Accuracy.
- Precision.
- Recall.
- F1 Score.

The application also displays the difference between each experimental metric and its corresponding deployed-threshold metric.

These differences are expressed in percentage points.

### 11.14 Performance Across Thresholds

The threshold performance chart displays how the four classification metrics change across the complete threshold range.

The experimental threshold is highlighted using a vertical reference line.

Users can investigate the relationship between classification decisions and model performance.

### 11.15 Classification Comparison

The Threshold Laboratory displays two confusion matrices.

| Matrix | Description |
|---|---|
| Deployed Threshold | Evaluation using the saved model threshold |
| Experimental Threshold | Evaluation using the selected temporary threshold |

Users can compare changes in:

- True positives.
- True negatives.
- False positives.
- False negatives.

Expand **View numerical comparison** to inspect detailed metric differences.

### 11.16 Understanding Threshold Trade-offs

Lower thresholds generally produce more positive classifications.

This may identify additional actual positive cases but may also increase false positives.

Higher thresholds generally produce fewer positive classifications.

This may reduce false positives but may also increase missed positive cases.

The laboratory is intended for educational exploration of classification behavior.

It must not be used to determine a clinical decision threshold.

### 11.17 Resetting the Threshold

Select **Reset Threshold** to restore the experimental threshold to the deployed model setting.

Threshold experimentation does not:

- Retrain the model.
- Modify saved model files.
- Change the deployed prediction threshold.
- Modify saved prediction records.
- Change database contents.

### 11.18 Model Card

Select **Model Card** to inspect the model's technical documentation.

The Model Card contains:

- Model Identity.
- Hyperparameters.
- Evaluation Methodology.
- Model Limitations.

#### Model Identity

| Property | Value |
|---|---|
| Algorithm | Random Forest |
| Task | Binary Classification |
| Model Version | v1.0 |
| Input Features | 8 |
| Positive Class | 1 — Positive |
| Decision Threshold | 40% |

#### Hyperparameters

The application displays the trained model's configuration, including:

- Number of trees.
- Maximum tree depth.
- Minimum samples required to split.
- Minimum samples per leaf.
- Class weight.
- Random state.
- Split criterion.
- Maximum features.

#### Evaluation Methodology

The Model Card explains:

- Dataset selection.
- Training and testing partitions.
- Stratified splitting.
- Random state.
- Missing measurement preprocessing.
- Balanced class weights.
- Evaluation using the saved trained pipeline.

Feature scaling is not applied to the Random Forest pipeline.

#### Model Limitations

The Model Card explains limitations related to:

- Dataset representation.
- Probability interpretation.
- Evaluation methodology.
- Educational usage.

Repeated threshold experimentation on the same test partition does not constitute independent model validation.

---

## 12. PDF Report Generation

UODA DiaML provides a personalized PDF report generation system for documenting prediction results and analytical comparisons.

Reports provide a portable representation of application outputs.

### 12.1 Available Report Types

| Report Type | Source |
|---|---|
| Individual Prediction Report | Diabetes Prediction |
| What-If Simulation Report | What-If Simulator |
| Batch Prediction Report | Batch Prediction |
| Saved Prediction Report | Prediction History |
| Prediction History Report | Prediction History |

### 12.2 Individual Prediction Report

To generate an individual report:

1. Open Diabetes Prediction.
2. Enter the required measurements.
3. Generate a prediction.
4. Review the result.
5. Locate the PDF report controls.
6. Generate and download the report.

The report contains information such as:

- Prediction identification and metadata.
- Prediction classification.
- Predicted probability.
- Decision threshold.
- Input measurements.
- Probability visualization.
- Validation warnings, when applicable.
- Model information.
- Educational disclaimer.

### 12.3 What-If Simulation Report

To generate a simulation report:

1. Open What-If Simulator.
2. Establish a baseline.
3. Modify the desired measurements.
4. Review the comparison results.
5. Download the simulation PDF report.

The report documents:

- Original measurements.
- Simulated measurements.
- Original classification.
- Simulated classification.
- Original probability.
- Simulated probability.
- Probability difference.
- Measurement comparison.
- Educational disclaimer.

The report preserves the simulation without requiring it to be saved to prediction history.

### 12.4 Batch Prediction Report

To generate a batch report:

1. Upload a supported batch file.
2. Complete validation.
3. Generate batch predictions.
4. Review the batch results.
5. Locate the export section.
6. Download the PDF report.

The batch report includes:

- Batch metadata.
- Processing summary.
- Classification distribution.
- Probability information.
- Processed prediction records.
- Excluded records.
- Validation errors.
- Validation warnings.
- Educational disclaimer.

The batch identifier is included when the batch has been successfully saved.

### 12.5 Saved Prediction Report

To generate a report for an existing saved prediction:

1. Open Prediction History.
2. Locate the required prediction.
3. Select the record.
4. Review its detailed information.
5. Use the available PDF report controls.

The report is generated using the saved prediction information.

Users do not need to enter the original measurements again.

### 12.6 Prediction History Report

To generate a history report:

1. Open Prediction History.
2. Configure the desired history filters.
3. Review the matching records.
4. Use the available history report generation controls.
5. Download the generated report.

The report represents the applicable matching history records rather than only the records visible on the current table page.

### 12.7 Report Formatting

Reports use a consistent UODA DiaML visual identity.

Formatting elements include:

- Application branding.
- Structured report headings.
- Measurement tables.
- Prediction summary information.
- Relevant charts.
- Model metadata.
- Page headers and footers.
- Page numbering.
- Educational disclaimers.

Report orientation and layout are selected according to the report type and content requirements.

### 12.8 Opening Downloaded Reports

Generated reports can be opened using:

- A web browser with PDF support.
- A desktop PDF reader.
- A mobile PDF reader.

Users can store or print reports for academic demonstrations and educational documentation.

### 12.9 Report Limitations

Generated reports are not medical certificates, diagnostic reports or professional healthcare assessments.

They must not be presented as clinically validated medical evidence.

---

## 13. Application Appearance

### 13.1 Theme Support

UODA DiaML provides configured dark and light appearance settings through Streamlit.

The default application theme is dark.

The visual design uses consistent typography, colors, spacing and interface components.

### 13.2 Changing Appearance

When the Streamlit appearance settings are available:

1. Open the Streamlit application menu.
2. Locate the settings or appearance options.
3. Select the preferred available theme.

The availability and presentation of these controls may depend on the Streamlit hosting environment.

Changing the appearance does not affect:

- Prediction calculations.
- Model performance.
- Database records.
- Validation rules.
- Report generation.

### 13.3 Chart Interaction

Many analytical charts support interactive exploration.

Depending on the chart, users can:

- Hover over graphical elements to inspect values.
- Select measurement variables.
- Adjust analytical filters.
- Compare outcome groups.
- Highlight measurement ranges.
- Interact with chart legends.

Available interactions depend on the specific visualization.

---

## 14. Troubleshooting

### 14.1 Application Does Not Load

Possible causes include:

- Temporary hosting interruption.
- Internet connection problems.
- Application startup failure.
- Missing local dependencies.

Recommended actions:

1. Verify the application address.
2. Check the internet connection.
3. Refresh the browser.
4. Wait briefly and retry.
5. Contact the project maintainers if the problem continues.

### 14.2 Dashboard Data Cannot Be Loaded

The Dashboard requires the original diabetes dataset.

Possible causes include:

- Missing dataset file.
- Invalid dataset structure.
- Unreadable dataset content.
- Unexpected outcome values.

Users should report persistent dataset loading errors to the project maintainers.

### 14.3 Individual Prediction Cannot Be Generated

Check whether:

- All eight measurements have been entered.
- Values are numerical.
- Measurements use the correct units.
- Values satisfy the accepted input ranges.
- Integer-only fields contain whole numbers.

Correct the displayed validation errors before attempting another prediction.

### 14.4 A Measurement Warning Appears

A warning indicates that a measurement requires additional review.

Check the entered value and its unit.

A warning does not necessarily prevent prediction processing.

It must not be interpreted as a medical diagnosis.

### 14.5 Prediction Could Not Be Saved

Possible causes include:

- Database connection failure.
- Temporary database service interruption.
- Network problems.
- Incorrect deployment configuration.

If a saving confirmation is not displayed, the prediction should not be assumed to exist in history.

Contact the project maintainers if the issue persists.

### 14.6 Saved Predictions Are Unavailable in the Simulator

Possible causes include:

- No previously saved prediction records.
- Database connection failure.
- Temporary database unavailability.

Use the Manual Measurements baseline source if saved records cannot be retrieved.

### 14.7 Simulation Values Need to Be Restored

Use the simulator's reset control to restore the original baseline measurements.

To begin a completely different simulation, establish a new baseline.

### 14.8 Batch File Cannot Be Uploaded

Check whether:

- The file uses CSV or XLSX format.
- The file is within the supported size limit.
- The file contains the required measurement columns.
- The file contains data records.
- The file is readable and correctly formatted.

Downloading and using a fresh application template is recommended.

### 14.9 Batch Records Are Excluded

Review the validation error information.

Identify the affected file row and measurement.

Correct the corresponding values in the original file and upload the corrected file again.

Alternatively, proceed with valid records when appropriate.

### 14.10 No Valid Batch Records Are Available

If every record contains validation errors, the application cannot generate batch predictions.

Review the reported errors and prepare a corrected file.

### 14.11 Batch Results Are Missing from History

Batch predictions must be explicitly saved.

Generating batch predictions or downloading an export does not automatically save the batch.

Check whether the batch saving operation completed successfully.

### 14.12 Prediction History Cannot Be Loaded

Prediction History depends on the connected database.

Temporary connection failures may prevent saved records from being displayed.

Retry the page after a short interval.

Persistent database errors should be reported to the project maintainers.

### 14.13 Model Analytics Cannot Be Loaded

Model Analytics requires the original dataset, trained model and model configuration.

The application displays an error message if the required resources cannot be loaded.

Technical error information may be available within the Technical details section.

Report persistent errors to the project maintainers.

### 14.14 Data Explorer Chart Is Unavailable

Check the selected filters and measurements.

Possible causes include:

- Insufficient valid measurements.
- Selecting the same feature for both scatter plot axes.
- Selecting fewer than three measurements for multivariable analysis.
- Selecting measurements with no complete records.

Adjust the selected controls or use Reset Filters.

### 14.15 PDF Report Cannot Be Downloaded

Check whether:

- A valid prediction or simulation has been generated.
- The required report information is available.
- The report generation process has completed.
- The browser permits file downloads.

Retry the report generation action if necessary.

### 14.16 Application Appears Slow

Some operations require additional processing time, particularly:

- Initial application startup.
- Large batch prediction files.
- Database retrieval.
- Large Excel exports.
- Multi-page PDF report generation.

Allow the operation to complete before repeating the same action.

---

## 15. Frequently Asked Questions

### 15.1 Do I Need Programming Knowledge?

No.

The application provides graphical controls for prediction, simulation, data analysis and report generation.

### 15.2 Do I Need an Account?

No application-level registration or login is required.

### 15.3 Which Machine Learning Model Is Used?

The deployed application uses a trained Random Forest classification model.

### 15.4 Does the Application Train a New Model for Every Prediction?

No.

Predictions are generated using the existing saved trained model.

### 15.5 What Does a Positive Prediction Mean?

It means the model's positive-class probability meets or exceeds the configured decision threshold.

It does not confirm a medical diagnosis.

### 15.6 What Does a Negative Prediction Mean?

It means the model's positive-class probability is below the configured decision threshold.

It does not rule out diabetes.

### 15.7 Why Is the Decision Threshold 40%?

The threshold is part of the project's selected model configuration.

It is used to convert predicted probabilities into positive or negative classifications.

It is not a clinically established diagnostic threshold.

### 15.8 Can I Permanently Change the Decision Threshold?

Not through the normal user interface.

The Threshold Laboratory allows temporary educational experimentation without changing the deployed threshold.

### 15.9 Can I Leave Measurements Empty?

No.

Individual prediction requires all eight input measurements to pass validation.

### 15.10 Why Does the Dataset Contain Zero Measurements?

Certain zero values in the original dataset represent missing measurement placeholders.

The application handles these placeholders during exploratory analysis and model preprocessing.

This does not mean users should enter zero for unavailable measurements in the prediction interface.

### 15.11 Are Individual Predictions Automatically Saved?

The application attempts to save successful individual predictions automatically.

Permanent storage depends on a successful database operation.

### 15.12 Are Batch Predictions Automatically Saved?

No.

Users must explicitly save generated batch predictions.

### 15.13 Are What-If Simulations Automatically Saved?

No.

Simulations are temporary educational comparisons.

Users can preserve them by downloading PDF reports.

### 15.14 Does a Simulation Modify the Original Saved Prediction?

No.

The original saved prediction remains unchanged.

### 15.15 Can I Upload an Excel File?

Yes.

The application supports XLSX workbooks and processes the first worksheet.

### 15.16 Can I Process a File Containing Invalid Records?

Yes, provided the file passes file-level validation and contains acceptable records.

Smart Validation allows valid records to be processed while invalid records are excluded.

### 15.17 Can I Download Results Without Saving Them?

Batch prediction exports and current prediction reports can be generated without requiring a successful database save.

### 15.18 Does Prediction History Store Batch Validation Errors?

No.

Original validation errors, warnings and excluded records should be preserved using the available batch exports.

### 15.19 Does Feature Importance Explain an Individual Prediction?

Not directly.

The displayed importance values describe the overall trained Random Forest model rather than the exact contribution of each measurement to a particular prediction.

### 15.20 Does the Dashboard Show Saved Predictions?

No.

The Dashboard describes the original diabetes dataset.

Prediction History describes saved application predictions.

### 15.21 Can the Application Be Used for Medical Diagnosis?

No.

UODA DiaML is strictly an educational machine learning project.

---

## 16. Privacy and Responsible Usage

### 16.1 Educational Data Usage

Users should use fictional, synthetic or appropriately authorized educational measurement records when demonstrating the application.

The system does not require personally identifying information such as:

- Patient names.
- National identification numbers.
- Telephone numbers.
- Residential addresses.
- Email addresses.

Users should not add unnecessary personal information to uploaded files.

### 16.2 Saved Measurement Information

Successfully saved predictions may include:

- Input measurements.
- Prediction classification.
- Predicted probability.
- Model information.
- Prediction timestamp.
- Prediction source.
- Batch identifiers, when applicable.

Users should understand that saving a prediction creates a persistent database record.

### 16.3 Shared Application Access

The application does not implement individual user authentication or private user-specific prediction history.

Users accessing the same application database may be able to view shared saved prediction records.

Therefore, confidential patient information and identifiable medical records must not be entered or uploaded.

The application is not designed as a production healthcare record management system.

### 16.4 Downloaded Report Responsibility

Downloaded reports and exported files may contain entered health measurements.

Users are responsible for storing and sharing these files appropriately.

Reports should not be distributed as professional medical assessments.

### 16.5 Responsible Interpretation

Users must recognize that:

- Machine learning predictions can be incorrect.
- Dataset observations do not represent every population.
- Predicted probabilities are not clinically calibrated risk estimates.
- Statistical associations do not establish causation.
- Hypothetical simulations do not establish treatment effectiveness.
- Test-set performance does not establish clinical reliability.

---

## 17. Application Limitations

### 17.1 Dataset Representation

The model is developed using the Pima Indians Diabetes dataset.

The dataset represents a specific study population.

Consequently, the model may not generalize reliably to other populations or demographic groups.

### 17.2 Measurement Requirements

The application requires eight numerical input features.

Some measurements may not be readily available to ordinary users.

Users should not invent unavailable measurements for real medical assessment.

### 17.3 Model Performance

The trained model does not achieve perfect classification accuracy.

False positives and false negatives remain possible.

### 17.4 Probability Interpretation

The predicted probability represents the output of the trained classification model.

It has not been established as a clinically calibrated estimate of diabetes risk.

### 17.5 Database Availability

Prediction saving, saved prediction retrieval and prediction history depend on the availability of the connected database.

Temporary database failures may affect these features.

### 17.6 Temporary Application State

Some application information is maintained temporarily during the active session.

Refreshing, restarting or closing the application may cause unsaved information to become unavailable.

Users should save supported prediction records or download reports when preservation is required.

### 17.7 Clinical Usage

The application has not undergone clinical validation or regulatory approval as a medical diagnostic system.

It must not be used for:

- Medical diagnosis.
- Treatment selection.
- Medication decisions.
- Clinical screening decisions.
- Emergency healthcare decisions.
- Replacement of professional medical consultation.

---

## 18. Recommended Usage Workflows

### 18.1 Individual Prediction Workflow

```text
Open Application
       |
       v
Diabetes Prediction
       |
       v
Enter Eight Measurements
       |
       v
Input Validation
       |
       v
Generate Prediction
       |
       v
Review Classification and Probability
       |
       v
Automatic Database Save Attempt
       |
       v
Download PDF Report
```

### 18.2 What-If Simulation Workflow

```text
Open What-If Simulator
       |
       v
Select Baseline Source
       |
       v
Establish Original Measurements
       |
       v
Modify Selected Measurements
       |
       v
Generate Simulated Prediction
       |
       v
Compare Original and Simulated Results
       |
       v
Download Simulation Report
```

### 18.3 Batch Prediction Workflow

```text
Open Batch Prediction
       |
       v
Download Template
       |
       v
Prepare CSV or Excel File
       |
       v
Upload File
       |
       v
File and Record Validation
       |
       v
Review Accepted and Excluded Records
       |
       v
Confirm Valid Records
       |
       v
Generate Batch Predictions
       |
       v
Explore Results and Visualizations
       |
       v
Save Batch and/or Export Results
```

### 18.4 Prediction History Workflow

```text
Open Prediction History
       |
       v
Select History View
       |
       v
Apply Search and Filters
       |
       v
Select Prediction or Saved Batch
       |
       v
Review Detailed Information
       |
       v
Generate Available PDF Report
```

### 18.5 Model Analytics Workflow

```text
Open Model Analytics
       |
       v
Review Model Overview
       |
       v
Explore Performance Metrics
       |
       v
Inspect Feature Importance
       |
       v
Experiment with Thresholds
       |
       v
Review Model Card and Limitations
```

---

## 19. Quick Reference

| User Objective | Application Page | Recommended Action |
|---|---|---|
| Explore dataset statistics | Dashboard | Select Overview |
| Examine measurement distributions | Dashboard | Data Explorer → Distributions |
| Compare two measurements | Dashboard | Data Explorer → Relationships |
| Compare outcome groups | Dashboard | Data Explorer → Comparisons |
| Explore age categories | Dashboard | Data Explorer → Age Groups |
| Analyze multiple measurements | Dashboard | Data Explorer → Multivariable |
| Generate one prediction | Diabetes Prediction | Enter eight measurements |
| Compare hypothetical measurements | What-If Simulator | Establish and modify a baseline |
| Process multiple records | Batch Prediction | Upload CSV or Excel file |
| Save batch predictions | Batch Prediction | Use the batch saving action |
| Download batch results | Batch Prediction | Select an export format |
| Find a saved prediction | Prediction History | Search using prediction ID |
| Review a saved batch | Prediction History | Select Saved Batches |
| Review evaluation metrics | Model Analytics | Select Overview or Performance |
| Inspect feature rankings | Model Analytics | Select Features |
| Experiment with thresholds | Model Analytics | Select Threshold Lab |
| Review model documentation | Model Analytics | Select Model Card |
| Download prediction reports | Relevant prediction page | Use PDF report controls |

---

## 20. Glossary

| Term | Definition |
|---|---|
| Dataset | Structured collection of observations used for analysis |
| Feature | Input measurement used by the machine learning model |
| Outcome | Actual target label associated with a dataset record |
| Classification | Assignment of a record to a predicted category |
| Binary Classification | Classification involving two possible categories |
| Probability | Numerical positive-class score generated by the model |
| Decision Threshold | Boundary used to convert probability into classification |
| Random Forest | Machine learning algorithm combining multiple decision trees |
| Baseline | Original reference measurement profile used in a simulation |
| Simulation | Hypothetical modification of input measurements |
| Batch Prediction | Processing multiple records together |
| Validation | Checking whether input data satisfies defined requirements |
| Validation Error | Problem that prevents a record from being processed |
| Validation Warning | Non-blocking indication that a value requires review |
| Prediction ID | Unique identifier assigned to a saved prediction |
| Batch ID | Unique identifier assigned to a saved batch |
| Pagination | Dividing a large collection of records into smaller pages |
| Accuracy | Proportion of correctly classified records |
| Precision | Proportion of predicted positive records that are actually positive |
| Recall | Proportion of actual positive records correctly identified |
| F1 Score | Harmonic mean of precision and recall |
| ROC-AUC | Measure of classification discrimination across thresholds |
| Confusion Matrix | Table comparing actual and predicted classifications |
| Feature Importance | Relative contribution of features to model tree splits |
| Outlier | Observation flagged as unusually distant from typical values |
| Correlation | Measure of statistical association between variables |
| Percentage Point | Arithmetic difference between two percentages |
| PDF Report | Formatted document containing application results |
| Model Card | Documentation describing model configuration and limitations |

---

## 21. Related Documentation

Additional technical information is available in the following project documents.

| Document | Description |
|---|---|
| [System Architecture](system_architecture.md) | Overall system structure and component integration |
| [Machine Learning Pipeline](ml_pipeline.md) | Dataset preprocessing, training and evaluation |
| [Data Analytics](data_analytics.md) | Statistical analysis and dataset visualizations |
| [Application Development](application_development.md) | Streamlit interface and application implementation |
| [What-If Simulator](what_if_simulator.md) | Simulation architecture and implementation |
| [Batch Prediction](batch_prediction.md) | Batch processing, validation and exports |
| [Database Integration](database_integration.md) | Database architecture and persistence |
| [Report Generation](report_generation.md) | PDF report architecture and implementation |
| [Testing Report](testing_report.md) | Software testing and validation results |
| [Deployment Guide](deployment_guide.md) | Installation, configuration and deployment |

The main project overview is available in the [README](../README.md).

---

## 22. Conclusion

UODA DiaML provides an integrated educational environment for exploring diabetes-related datasets, generating machine learning predictions, investigating hypothetical measurement scenarios and analyzing classification performance.

The application combines interactive data visualization, individual prediction, batch processing, persistent prediction history and structured report generation within a unified web-based interface.

By following this guide, users can operate the application's major features without requiring programming or machine learning expertise.

All application outputs must be interpreted within the limitations of the dataset, trained model and educational project scope.

---

## Document Information

| Property | Details |
|---|---|
| Project | UODA DiaML — Diabetes Prediction & Analytics System |
| Document | User Guide |
| Document Version | 1.0 |
| Group | Group 6 |
| Authors | Mustabshera Binte Junayed, Mehedi Hasan Rafid, M Raquib Rahman |
| Department | Computer Science and Engineering |
| Institution | University of Development Alternative |
| Last Updated | November 30, 2026 |

---

**Educational Use Only**

UODA DiaML is an educational machine learning project and is not a medical diagnostic tool. Predictions must not be used for clinical decisions.
