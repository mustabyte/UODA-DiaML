# Batch Prediction System — UODA DiaML

## 1. Overview

UODA DiaML includes a batch prediction system that allows users to generate diabetes classifications for multiple records through a single file upload.

The system integrates file processing, structural validation, measurement validation, machine learning inference, interactive result analysis, database persistence, and report generation.

Unlike individual prediction, batch prediction processes multiple accepted records together using the trained machine learning pipeline.

## 2. Supported File Formats

The application supports two file formats.

| Format | Extension | Purpose |
|---|---|---|
| CSV | .csv | Lightweight tabular data exchange |
| Microsoft Excel | .xlsx | Spreadsheet-based data management |

The application provides downloadable CSV and Excel templates containing the required measurement columns and synthetic sample records.

These templates help users prepare datasets that are compatible with the prediction system.

## 3. Batch Processing Limits

The batch processing system applies file and dataset restrictions to reduce excessive resource consumption.

| Restriction | Limit |
|---|---:|
| Maximum uploaded file size | 5 MB |
| Maximum dataset records | 5,000 |
| Maximum dataset columns | 100 |
| Maximum expanded Excel archive size | 50 MB |
| Maximum Excel archive entries | 1,000 |

These restrictions are application-level safeguards and do not represent a comprehensive file security system.

## 4. Required Input Measurements

Each uploaded record must contain the eight measurements required by the trained machine learning model.

| Column | Description | Unit |
|---|---|---|
| Pregnancies | Number of pregnancies | Count |
| Glucose | Plasma glucose concentration | mg/dL |
| BloodPressure | Diastolic blood pressure | mmHg |
| SkinThickness | Triceps skinfold thickness | mm |
| Insulin | Two-hour serum insulin concentration | µU/mL |
| BMI | Body mass index | kg/m² |
| DiabetesPedigreeFunction | Diabetes pedigree function | — |
| Age | Age of the individual | Years |

The Outcome column is not required because the application generates the classification automatically.

Additional columns that are not required by the model are ignored during prediction preparation.

## 5. Batch Prediction Architecture

The batch prediction system follows a modular architecture.

| File | Responsibility |
|---|---|
| pages/batch_prediction.py | Batch prediction interface and workflow management |
| components/batch_files.py | File upload processing and template generation |
| components/batch_validation.py | Dataset structure and record validation |
| components/validation.py | Shared measurement validation rules |
| ml/batch_predict.py | Batch model inference and result generation |
| ml/predict.py | Trained model and configuration loading |
| components/batch_results.py | Prediction statistics and interactive visualizations |
| components/batch_actions.py | Database saving and export actions |
| components/batch_exports.py | CSV and Excel report generation |
| components/report_generator.py | PDF report generation |
| database/repository.py | Prediction persistence and retrieval |

### Processing Workflow

```text
CSV or Excel Upload
         |
         v
File Format and Size Validation
         |
         v
Dataset Parsing
         |
         v
Structural Validation
         |
         v
Individual Record Validation
         |
         +----------------------+
         |                      |
         v                      v
Accepted Records         Excluded Records
         |                      |
         v                      |
User Confirmation               |
         |                      |
         v                      |
Machine Learning Inference      |
         |                      |
         +-----------+----------+
                     |
                     v
         Results and Validation Reports
                     |
         +-----------+-----------+
         |                       |
         v                       v
Database Persistence      Report Downloads
```

The separation of processing responsibilities improves maintainability, testing, and error handling.

## 6. File Upload Processing

The file processing module validates uploaded files before converting their contents into Pandas DataFrames.

### General File Validation

The validation process includes:

- Supported file extension verification.
- Filename validation.
- Empty file detection.
- Maximum file size verification.
- Binary content validation.
- Dataset row and column limit verification.

Invalid or unsupported files are rejected before prediction processing.

### CSV Processing

CSV processing includes:

- UTF-8 and supported UTF-16 decoding.
- Byte order mark handling.
- Strict CSV parsing.
- Header validation.
- Empty content detection.
- Null character detection.
- Malformed record detection.
- Dataset size enforcement.

Rows containing fewer values than expected are preserved with missing fields so that measurement validation can identify the corresponding problems.

Rows containing unexpected additional values are rejected during file processing.

### Excel Processing

Excel files are processed using OpenPyXL.

The processing safeguards include:

- Excel archive structure validation.
- Invalid ZIP archive detection.
- Expanded archive size verification.
- Archive entry count verification.
- Duplicate archive entry detection.
- Encrypted archive entry detection.
- Required archive metadata verification.
- Worksheet dimension validation.
- Dataset row and column limit verification.

The first worksheet is used for batch processing.

Excel workbooks are opened in read-only mode, and external workbook links are not retained.

The workbook is closed after processing.

## 7. Dataset Structure Validation

Structural validation ensures that an uploaded dataset contains the required measurement columns.

The validation process includes:

- DataFrame type verification.
- Empty dataset detection.
- Maximum record count verification.
- Required column detection.
- Duplicate column detection.
- Extra column identification.
- Column name normalization.
- Consistent feature ordering.

Column normalization supports differences in capitalization, surrounding whitespace, and byte order marks.

Duplicate columns detected after normalization are treated as structural errors.

Missing required columns prevent prediction processing.

Additional columns generate warnings and are excluded from the model input.

The uploaded DataFrame is copied during preparation to avoid modifying the original data.

## 8. Smart Record Validation

After structural validation, each uploaded record is checked independently.

The batch validation system reuses the measurement validation rules implemented for individual prediction.

This ensures consistency between individual and batch prediction inputs.

### Validation Categories

| Category | Description | Processing Behavior |
|---|---|---|
| Clean Record | All measurements satisfy validation requirements without warnings | Accepted |
| Warning Record | Measurements are valid but contain unusual values or duplicate measurements | Accepted with warnings |
| Invalid Record | One or more measurements violate validation requirements | Excluded |
| Invalid File | The uploaded dataset fails structural validation | Prediction prevented |

A dataset containing invalid records may still be processed if at least one valid record remains.

Users can review validation results before confirming prediction processing.

## 9. Measurement Validation Rules

The shared validation system checks measurement values according to application-defined ranges.

| Measurement | Minimum | Maximum | Value Type |
|---|---:|---:|---|
| Pregnancies | 0 | 20 | Integer |
| Glucose | 1 | 600 | Integer |
| BloodPressure | 1 | 200 | Integer |
| SkinThickness | 1 | 150 | Integer |
| Insulin | 1 | 1,500 | Integer |
| BMI | 5 | 100 | Decimal |
| DiabetesPedigreeFunction | 0 | 5 | Decimal |
| Age | 21 | 120 | Integer |

The validation process identifies:

- Missing measurements.
- Nonnumeric values.
- Negative measurements.
- Infinite values.
- Measurements outside permitted ranges.
- Fractional values in integer-only fields.
- Invalid zero measurements.

Zero is accepted for measurements where it is permitted, such as Pregnancies.

Zero placeholders in Glucose, BloodPressure, SkinThickness, Insulin, and BMI are not accepted as valid uploaded measurements.

These validation ranges are application-defined input constraints rather than clinically established diagnostic boundaries.

## 10. Warning Detection

Warnings identify unusual but acceptable measurements.

Examples include unusually high glucose, BMI, insulin, or age values that remain within the permitted input ranges.

Warning records remain eligible for prediction.

### Duplicate Record Detection

Duplicate records are identified by comparing all eight measurements after numeric conversion.

When identical accepted measurements are detected:

- The first accepted record is retained.
- Subsequent matching records are retained.
- A duplicate warning is generated.
- The warning references the original accepted file row.

Duplicate detection does not automatically remove records because identical measurements may belong to different individuals.

## 11. Validation Results and Record Traceability

The batch validation module stores processing results in a structured BatchValidationResult object.

The object contains:

- Total uploaded records.
- Accepted records.
- Excluded records.
- Accepted records with warnings.
- Clean accepted records.
- Accepted measurement data.
- Excluded measurement data.
- Detailed validation errors.
- Detailed validation warnings.
- File-level errors and warnings.
- Missing, additional, and duplicate column information.

### Acceptance Rate

The acceptance rate is calculated using:

```text
Acceptance Rate (%) = (Accepted Records / Uploaded Records) × 100
```

The acceptance rate is zero when no records are available.

### File Row Tracking

Original file row numbers are preserved throughout validation and prediction.

Record numbering begins at row 2 because the first row contains column headers.

This allows users to identify the corresponding uploaded record when reviewing errors, warnings, and predictions.

### Validation Reports

Validation error reports contain:

| Column | Purpose |
|---|---|
| File Row | Original record location |
| Field | Measurement associated with the error |
| Entered Value | Submitted measurement |
| Issue | Explanation of the validation error |

Warning reports contain the original file row, affected field, entered value, and warning description.

A record can generate multiple validation messages.

Consequently, the number of validation messages may differ from the number of affected records.

## 12. Batch Prediction Engine

The batch prediction engine uses the saved Random Forest classification pipeline.

The trained model and configuration are loaded from:

```text
models/random_forest_pipeline.joblib
models/model_config.joblib
```

The application does not retrain the model during batch prediction.

### Prediction Preparation

Before inference, the prediction engine verifies:

- Batch validation result type.
- Availability of accepted records.
- Consistency of record counts.
- Required measurement columns.
- Duplicate measurement columns.
- Numeric and finite measurement values.
- Absence of negative measurements.
- Original file row number validity.
- Model configuration compatibility.
- Model feature count and ordering.

The accepted measurements are arranged in the feature order specified by the saved model configuration.

### Model Configuration Validation

The prediction engine verifies that:

- The model configuration contains the required settings.
- Configured feature names are valid and unique.
- The required eight measurements are present.
- The classification threshold is finite and between zero and one.
- The model name is available.
- The trained model supports probability prediction.
- The model and configuration are compatible.

When a custom model is supplied for testing, its matching configuration must also be supplied.

## 13. Probability Generation and Validation

The prediction engine uses the trained model's predict_proba() method to generate class probabilities for accepted records.

The configured positive class is identified using the model's class labels.

This avoids relying on an assumed probability column position.

The generated probability matrix is checked for:

- Expected number of records.
- Expected number of classes.
- Correct matrix dimensions.
- Finite numeric probabilities.
- Probability values between zero and one.
- Class probabilities that sum to one within a numerical tolerance.

Unexpected model output is rejected rather than displayed as a valid prediction result.

Model inference errors are handled using descriptive exceptions.

## 14. Classification Threshold

The batch prediction system uses the same classification threshold as individual prediction.

The current trained model configuration uses a threshold of 0.40.

| Probability | Classification |
|---|---|
| Greater than or equal to 0.40 | Positive |
| Below 0.40 | Negative |

The classification is determined using the original probability value rather than its rounded display percentage.

This prevents display rounding from changing the assigned classification.

The threshold prioritizes recall but does not eliminate false-positive or false-negative predictions.

## 15. Batch Prediction Results

Prediction results are stored in a BatchPredictionResult object.

The result includes a prediction DataFrame and associated summary statistics.

### Prediction Record Structure

| Column | Description |
|---|---|
| File Row | Original uploaded record number |
| Input Measurements | Eight accepted measurement values |
| Prediction | Binary prediction value |
| Classification | Positive or Negative |
| Probability | Original positive-class probability |
| Probability (%) | Probability displayed as a percentage |
| Threshold | Classification threshold |
| Model | Model name |

### Summary Statistics

The batch prediction engine calculates:

- Total uploaded records.
- Total processed records.
- Total excluded records.
- Accepted records containing warnings.
- Positive prediction count.
- Negative prediction count.
- Positive prediction percentage.
- Negative prediction percentage.
- Average positive-class probability.

Prediction percentages are calculated using processed records rather than the total uploaded record count.

Excluded records do not contribute to prediction statistics.

## 16. Interactive Result Analysis

The batch results interface presents prediction summaries and interactive visualizations.

### Result Visualizations

| Visualization | Purpose |
|---|---|
| Summary Cards | Display batch-level processing and prediction statistics |
| Classification Donut Chart | Compare positive and negative predictions |
| Probability Histogram | Explore the distribution of prediction probabilities |
| Threshold Indicator | Display the classification decision boundary |
| Measurement Comparison | Compare average measurements across predicted groups |

### Prediction Records

The prediction results table supports:

- Original file row searching.
- Classification filtering.
- Validation status filtering.
- Result sorting.
- Filter resetting.
- Individual record selection.
- Detailed measurement inspection.
- Associated warning inspection.

These features allow users to investigate individual predictions within larger uploaded datasets.

## 17. Database Persistence

Batch predictions can be saved to the application's PostgreSQL database hosted through Supabase.

Saving is performed explicitly through the batch results interface.

Batch predictions are not automatically saved when inference is completed.

### Batch Identification

Each saved batch is associated with a unique batch identifier.

The database preserves:

- Individual prediction identifiers.
- Batch identifier.
- Original file row number.
- Input measurements.
- Prediction probability.
- Classification.
- Classification threshold.
- Model name and version.
- Prediction source.
- Record creation timestamp.

### Persistence Safeguards

The database repository uses transactional saving and duplicate protection based on batch identifiers and file row numbers.

Repeated save attempts for an already saved batch are handled without intentionally creating duplicate prediction records.

Saved batches can be accessed through the Prediction History page.

Original excluded records and detailed validation messages are not persisted as part of the prediction records.

Users should retain exported validation reports when these details are required.

## 18. Report and Export Functionality

The batch prediction system supports CSV, Excel, and PDF exports.

| Export Format | Purpose |
|---|---|
| CSV | Tabular prediction results |
| Excel | Structured prediction and validation reports |
| PDF | Formatted batch prediction report |

### CSV Export

The CSV export contains accepted prediction records and associated prediction metadata.

It provides a portable format for further spreadsheet-based analysis.

### Excel Export

The Excel report contains five worksheets.

| Worksheet | Content |
|---|---|
| Summary | Batch statistics and model information |
| Predictions | Accepted prediction records |
| Excluded Records | Records rejected during validation |
| Validation Errors | Detailed measurement errors |
| Validation Warnings | Detailed validation warnings |

The Excel export includes formatted tables and structured report sections.

Spreadsheet exports also include safeguards intended to reduce spreadsheet formula injection risks.

### PDF Export

The PDF report presents batch prediction information in a formatted document.

The report includes:

- Batch summary statistics.
- Model and threshold information.
- Classification distribution.
- Prediction probability visualization.
- Accepted prediction records.
- Excluded records.
- Validation errors and warnings.
- Educational-use disclaimer.

Export functionality is available for reviewing generated batch results without requiring database persistence first.

## 19. Error Handling and Reliability

The batch prediction workflow includes error handling across file processing, validation, inference, and result generation.

Handled conditions include:

- Unsupported or malformed files.
- Missing required columns.
- Duplicate columns.
- Empty datasets.
- Excessive file or dataset sizes.
- Invalid measurement values.
- Datasets containing no accepted records.
- Inconsistent batch metadata.
- Invalid model configuration.
- Model and feature incompatibility.
- Unexpected prediction probabilities.
- Model inference failures.

File-level errors prevent processing.

Record-level errors exclude affected records while allowing other valid records to remain eligible for prediction.

Warnings provide additional information without automatically preventing prediction.

## 20. Automated Testing

The batch prediction system is supported by three dedicated automated test modules.

| Test Module | Passed Tests |
|---|---:|
| tests/test_batch_validation.py | 44 |
| tests/test_batch_files.py | 50 |
| tests/test_batch_prediction.py | 116 |
| Total | 210 |

### Batch Validation Testing

Testing covers:

- Dataset structure validation.
- Required and duplicate columns.
- Missing and invalid measurements.
- Measurement boundaries.
- Numeric precision.
- Duplicate record warnings.
- Original file row preservation.
- Validation summary consistency.
- Independence of prepared data from the source dataset.

### File Processing Testing

Testing covers:

- CSV and Excel template generation.
- Supported and unsupported file formats.
- File size restrictions.
- Character encoding.
- Invalid CSV structures.
- Dataset row and column limits.
- Invalid Excel archives.
- Duplicate archive entries.
- Worksheet structure validation.

### Prediction Engine Testing

Testing covers:

- Model configuration validation.
- Model compatibility.
- Feature ordering.
- Classification threshold behavior.
- Invalid prepared measurements.
- Original file row validation.
- Probability matrix validation.
- Positive class identification.
- Prediction summary calculations.
- Model inference error handling.
- Result precision and consistency.

The batch-related tests can be executed using:

```bash
python -m pytest tests/test_batch_validation.py tests/test_batch_files.py tests/test_batch_prediction.py -q
```

The verified batch test execution recorded 210 passing tests.

## 21. Manual Functional Testing

Manual batch prediction testing was performed using synthetic datasets.

Three primary scenarios were evaluated.

| Scenario | Uploaded | Accepted | Excluded | Warning Records |
|---|---:|---:|---:|---:|
| Clean Dataset | 5 | 5 | 0 | 0 |
| Mixed Dataset | 7 | 4 | 3 | 2 |
| Invalid Dataset | 3 | 0 | 3 | 0 |

### Clean Dataset

The clean dataset verified that valid records could be accepted and processed successfully.

### Mixed Dataset

The mixed dataset verified:

- Missing measurement detection.
- Negative measurement rejection.
- Nonnumeric measurement rejection.
- Fractional integer-field rejection.
- Unusual measurement warnings.
- Duplicate record warnings.
- Partial dataset acceptance.

### Invalid Dataset

The invalid dataset verified that prediction processing is prevented when no accepted records remain.

All three manual testing scenarios were reported as successful.

Database integration testing was deferred on the development workstation because of a database connection issue.

## 22. Regression Testing

Following the batch prediction improvements, the complete project regression suite was executed.

The verified results were:

- 365 passed tests.
- 16 passed subtests.
- 0 failed tests.

The regression suite verifies that the batch processing improvements remain compatible with existing application components covered by automated tests.

The full suite can be executed using:

```bash
python -m pytest tests/ -q
```

## 23. System Limitations

- Batch processing is restricted to supported CSV and Excel files.
- Excel processing uses the first worksheet.
- Uploaded datasets must contain all eight required measurements.
- Invalid records are excluded rather than automatically corrected.
- Duplicate measurements are retained with warnings.
- File validation safeguards do not guarantee protection against every possible malformed or malicious file.
- Large datasets may require additional processing and report generation time.
- Detailed validation messages and excluded records are not stored with saved database predictions.
- Database functionality depends on an available and correctly configured connection.
- Model probabilities are not clinically validated risk estimates.
- Prediction errors remain possible.
- The system is intended for educational purposes rather than medical diagnosis.

## 24. Future Improvements

Potential improvements include:

- Supporting additional spreadsheet formats.
- Supporting multiple worksheet selection.
- Providing downloadable validation-only reports.
- Introducing background processing for larger datasets.
- Improving processing progress indicators.
- Expanding automated database integration testing.
- Supporting more comprehensive file security verification.
- Improving report generation efficiency.
- Introducing configurable batch processing limits.
- Expanding model validation using larger and more diverse datasets.

## 25. Conclusion

The UODA DiaML batch prediction system provides a structured approach to processing multiple diabetes prediction records through file validation, smart measurement validation, reusable machine learning inference, interactive result analysis, and report generation.

The modular implementation separates file processing, validation, prediction, presentation, and database operations.

Automated testing and manual functional testing support the reliability and maintainability of the implemented workflow.

The batch prediction system extends the application's educational capabilities by allowing users to investigate predictions across multiple records efficiently.

---

**Project:** UODA DiaML

**Group:** Group 6

**Technical Documentation:** M Raquib Rahman