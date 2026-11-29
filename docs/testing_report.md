# Software Testing and Quality Assurance — UODA DiaML

## 1. Overview

Software testing is an important component of the UODA DiaML development process.

The application uses automated testing, manual functional testing, and regression testing to verify the reliability of its machine learning pipeline, analytical components, prediction functionality, file processing, and report generation.

The testing process aims to identify implementation errors, verify expected behavior, improve error handling, and maintain consistency across application modules.

## 2. Testing Objectives

The primary testing objectives are:

- Verify the functionality of individual application components.
- Validate dataset preparation and preprocessing.
- Verify machine learning prediction behavior.
- Ensure consistent measurement validation.
- Verify batch file processing.
- Evaluate analytical calculation accuracy.
- Verify interactive visualization generation.
- Identify unexpected input and boundary conditions.
- Verify report generation functionality.
- Prevent regressions following application improvements.
- Document known limitations and remaining verification requirements.

## 3. Testing Environment

Automated testing was performed within the UODA DiaML development environment.

| Component | Technology |
|---|---|
| Operating System | Windows |
| Programming Language | Python |
| Python Version | 3.11.18 |
| Environment Management | Conda |
| Environment Name | uoda-diaml |
| Testing Framework | Pytest |
| Application Framework | Streamlit |
| Machine Learning Library | Scikit-learn |
| Data Processing | Pandas and NumPy |
| Visualization | Plotly |
| Spreadsheet Processing | OpenPyXL |
| PDF Generation | ReportLab |
| Version Control | Git and GitHub |

The project uses a dedicated Python environment to maintain dependency consistency during development and testing.

## 4. Testing Methodology

The testing process combines several complementary testing approaches.

| Testing Method | Purpose |
|---|---|
| Unit Testing | Verify individual functions and components |
| Component Testing | Verify related functions within application modules |
| Boundary Testing | Verify behavior at permitted input limits |
| Negative Testing | Verify rejection of invalid inputs |
| Regression Testing | Detect unintended changes to previously working functionality |
| Manual Functional Testing | Verify application behavior through the user interface |
| Integration-Oriented Testing | Verify interactions between selected application components |

Automated tests provide repeatable verification of expected software behavior.

Manual testing complements automated testing by evaluating user interface workflows and interactions.

## 5. Test Directory Structure

Automated tests are organized within the project's tests directory.

```text
tests/
├── test_ml_pipeline.py
├── test_preprocessing.py
├── test_model_evaluation.py
├── test_prediction.py
├── test_analytics.py
├── test_charts.py
├── test_batch_validation.py
├── test_batch_files.py
├── test_batch_prediction.py
├── test_report_preview.py
└── test_individual_report.py
```

Each test module focuses on a specific application component or functional area.

## 6. Machine Learning Pipeline Testing

Machine learning pipeline tests verify the core prediction infrastructure.

The testing process includes:

- Saved model loading.
- Model configuration loading.
- Required feature availability.
- Consistent feature ordering.
- Missing-value preprocessing.
- Prediction generation.
- Probability output validation.
- Classification threshold behavior.

These tests verify that the trained prediction pipeline can be reused without requiring model retraining.

## 7. Dataset Preprocessing Testing

Preprocessing tests verify the preparation of data for machine learning.

Testing includes:

- Dataset structure validation.
- Required column detection.
- Numeric measurement handling.
- Invalid measurement detection.
- Missing zero placeholder handling.
- Feature and target separation.
- Feature ordering.
- Preprocessing consistency.

The preprocessing tests help ensure that training and prediction data follow compatible preparation requirements.

## 8. Model Evaluation Testing

Model evaluation tests verify the calculation and handling of machine learning performance metrics.

The testing process includes:

- Accuracy calculation.
- Precision calculation.
- Recall calculation.
- F1 score calculation.
- Confusion matrix generation.
- ROC curve generation.
- ROC-AUC calculation.
- Evaluation input validation.
- Classification threshold handling.

These tests support the reliability of model performance reporting.

Passing evaluation tests verifies the implemented metric calculations but does not establish clinical effectiveness.

## 9. Individual Prediction Testing

Individual prediction tests verify the behavior of the prediction functionality for single records.

The testing process includes:

- Required measurement validation.
- Unexpected feature detection.
- Numeric input conversion.
- Missing measurement rejection.
- Negative measurement rejection.
- Non-finite measurement rejection.
- Feature ordering.
- Positive and negative prediction generation.
- Probability output handling.
- Classification threshold behavior.

The prediction engine uses the saved model configuration to maintain consistency between prediction operations.

## 10. Data Analytics Testing

The analytics module is tested independently from the Streamlit dashboard interface.

The dedicated analytics test module is:

```text
tests/test_analytics.py
```

### Analytics Test Coverage

| Testing Area | Verification |
|---|---|
| Dataset Validation | Required columns, numeric data, and outcome labels |
| Measurement Cleaning | Missing zero placeholder handling |
| Percentage Calculation | Correct percentage and zero-denominator handling |
| Dashboard Statistics | Dataset counts and summary calculations |
| Descriptive Statistics | Mean, median, standard deviation, and quartiles |
| Classwise Statistics | Statistics for individual outcome groups |
| Data Quality | Missing measurement and record completeness calculations |
| Outlier Analysis | IQR boundaries and potential outlier identification |
| Data Independence | Preservation of the original dataset |

### Verified Result

| Metric | Result |
|---|---:|
| Passed Tests | 38 |
| Failed Tests | 0 |

## 11. Visualization Testing

Visualization tests verify the generation and behavior of reusable Plotly chart functions.

The dedicated visualization test module is:

```text
tests/test_charts.py
```

### Visualization Test Coverage

| Visualization | Testing Focus |
|---|---|
| Outcome Donut Chart | Outcome counts and chart generation |
| Histogram | Measurement selection and bin validation |
| Correlation Heatmap | Correlation matrix generation |
| Scatter Plot | Feature selection and measurement relationships |
| Box Plot | Outcome-based statistical visualization |
| Age-Group Chart | Group calculations and positive outcome proportions |
| Parallel Coordinates | Feature selection and complete-record handling |

Additional testing verifies chart parameter validation, missing measurement handling, and selected empty-data conditions.

### Verified Result

| Metric | Result |
|---|---:|
| Passed Tests | 62 |
| Failed Tests | 0 |

## 12. Batch Validation Testing

Batch validation tests verify structural and record-level validation of uploaded datasets.

The dedicated test module is:

```text
tests/test_batch_validation.py
```

### Structural Validation

Testing includes:

- Empty datasets.
- Missing required columns.
- Duplicate columns.
- Column name normalization.
- Additional columns.
- Dataset record limits.

### Measurement Validation

Testing includes:

- Missing measurements.
- Nonnumeric measurements.
- Negative measurements.
- Invalid zero measurements.
- Infinite values.
- Integer-only measurement requirements.
- Minimum and maximum measurement boundaries.
- Decimal precision preservation.

### Validation Result Verification

Testing also includes:

- Accepted and excluded record counts.
- Warning record counts.
- Duplicate record detection.
- Multiple warnings within a single record.
- Original file row number preservation.
- Acceptance rate calculation.
- Prepared data independence.

### Verified Result

| Metric | Result |
|---|---:|
| Passed Tests | 44 |
| Failed Tests | 0 |

## 13. Batch File Processing Testing

Batch file processing tests verify the handling of uploaded CSV and Excel files.

The dedicated test module is:

```text
tests/test_batch_files.py
```

### General File Testing

Testing includes:

- Supported file extensions.
- Uppercase file extensions.
- Invalid filenames.
- Empty file content.
- Invalid file content types.
- File size restrictions.
- Dataset row and column restrictions.

### CSV Testing

Testing includes:

- CSV template generation.
- UTF-8 decoding.
- Supported UTF-16 decoding.
- Byte order mark handling.
- Whitespace-only files.
- Null character detection.
- Malformed CSV quoting.
- Quoted field handling.
- Missing and additional record values.

### Excel Testing

Testing includes:

- Excel template generation.
- Invalid Excel archives.
- Empty archive detection.
- Required archive metadata.
- Duplicate archive entries.
- Archive entry limits.
- Worksheet structure validation.
- Worksheet dimension handling.
- Unexpected additional worksheet values.

### Verified Result

| Metric | Result |
|---|---:|
| Passed Tests | 50 |
| Failed Tests | 0 |

## 14. Batch Prediction Engine Testing

Batch prediction tests verify the generation of predictions for multiple accepted records.

The dedicated test module is:

```text
tests/test_batch_prediction.py
```

### Model Configuration Testing

Testing includes:

- Missing configuration settings.
- Invalid configuration types.
- Invalid feature names.
- Duplicate feature names.
- Invalid classification thresholds.
- Missing model names.
- Model and configuration pairing.

### Model Compatibility Testing

Testing includes:

- Missing probability prediction functionality.
- Missing class labels.
- Incorrect model feature counts.
- Inconsistent model feature ordering.
- Invalid class label dimensions.
- Duplicate class labels.
- Missing configured positive class.

### Prediction Input Testing

Testing includes:

- Invalid batch validation results.
- Empty accepted datasets.
- Inconsistent record counts.
- Invalid file row numbers.
- Duplicate file row numbers.
- Missing measurement columns.
- Duplicate measurement columns.
- Nonnumeric measurements.
- Missing and infinite measurements.
- Negative measurements.
- Complex-valued measurements.

### Probability Output Testing

Testing includes:

- Invalid probability matrix dimensions.
- Incorrect prediction record counts.
- Incorrect class counts.
- Non-finite probabilities.
- Probabilities outside the permitted range.
- Class probability sums.
- Numerical tolerance behavior.
- Positive class probability extraction.
- Classification threshold boundaries.

### Result Verification

Testing also verifies:

- Original file row preservation.
- Prediction classifications.
- Probability precision.
- Prediction summary calculations.
- Positive and negative prediction rates.
- Model inference error handling.
- Result independence.

### Verified Result

| Metric | Result |
|---|---:|
| Passed Tests | 116 |
| Failed Tests | 0 |

## 15. PDF Report Testing

PDF report tests verify the generation of formatted prediction reports.

The relevant test modules are:

```text
tests/test_report_preview.py
tests/test_individual_report.py
```

Testing includes:

- Report generation.
- Positive prediction reports.
- Negative prediction reports.
- Measurement information.
- Prediction probability information.
- Validation warning information.
- Unsaved prediction reports.
- Required measurement validation.
- Classification and threshold consistency.

Additional report functionality was reviewed through manual application testing during report development.

Automated report tests do not replace visual inspection of every possible generated report layout.

## 16. Automated Testing Results

Following the analytics and batch prediction improvements, the dedicated test modules recorded the following results.

| Test Module | Passed | Failed |
|---|---:|---:|
| test_analytics.py | 38 | 0 |
| test_charts.py | 62 | 0 |
| test_batch_validation.py | 44 | 0 |
| test_batch_files.py | 50 | 0 |
| test_batch_prediction.py | 116 | 0 |
| Total | 310 | 0 |

The analytics and visualization modules account for 100 passing tests.

The batch validation, file processing, and prediction modules account for 210 passing tests.

These results represent the dedicated analytics and batch-related test modules rather than the complete project test suite.

## 17. Regression Testing Progress

Regression testing was performed at multiple development milestones.

| Development Milestone | Passed Tests | Passed Subtests |
|---|---:|---:|
| Before Analytics Improvements | 126 | 16 |
| After Analytics Improvements | 226 | 16 |
| After Batch Prediction Improvements | 365 | 16 |

The analytics improvements introduced 100 additional passing tests.

The batch prediction improvements increased the complete regression suite by another 139 tests.

The overall number of passing tests increased from 126 to 365 during these development stages.

## 18. Final Regression Test Results

The complete project regression suite was executed on November 29, 2026.

The following command was used:

```bash
python -m pytest tests/ -q
```

### Verified Execution Results

| Metric | Result |
|---|---:|
| Passed Tests | 365 |
| Passed Subtests | 16 |
| Failed Tests | 0 |
| Execution Time | 14.08 seconds |

The batch-specific test suite was also executed separately.

```bash
python -m pytest tests/test_batch_validation.py tests/test_batch_files.py tests/test_batch_prediction.py -q
```

### Batch Test Execution Results

| Metric | Result |
|---|---:|
| Passed Tests | 210 |
| Failed Tests | 0 |
| Execution Time | 8.77 seconds |

All executed automated tests passed successfully at the recorded development milestone.

Execution times may vary depending on hardware, operating system, and installed dependencies.

## 19. Manual Dashboard Testing

The dashboard interface was manually reviewed following the analytics improvements.

The review focused on the dashboard's presentation and interactive analytical functionality.

The relevant functionality includes:

- Dataset summary cards.
- Outcome distribution visualization.
- Class balance information.
- Missing measurement analysis.
- Record completeness information.
- Interactive Data Explorer.
- Measurement distribution charts.
- Feature relationship visualizations.
- Outcome group comparisons.
- Age-group analysis.
- Multivariable analysis.
- Detailed statistical tables.
- Dataset preview.

The dashboard review was reported as successful.

The automated analytics and chart tests provide additional verification of the underlying analytical components.

## 20. Manual Batch Prediction Testing

Manual batch prediction testing was performed using three synthetic datasets.

The datasets were designed to verify clean input processing, partial dataset acceptance, and rejection of datasets containing no valid records.

### Test Case 1 — Clean Dataset

| Test Property | Expected Result |
|---|---:|
| Uploaded Records | 5 |
| Accepted Records | 5 |
| Excluded Records | 0 |
| Warning Records | 0 |
| Acceptance Rate | 100% |
| Prediction Allowed | Yes |

The clean dataset verifies that valid records can be uploaded, validated, and processed successfully.

**Result:** Passed.

### Test Case 2 — Mixed Dataset

| Test Property | Expected Result |
|---|---:|
| Uploaded Records | 7 |
| Accepted Records | 4 |
| Excluded Records | 3 |
| Warning Records | 2 |
| Acceptance Rate | 57.14% |
| Prediction Allowed | Yes |

The mixed dataset contains valid measurements, invalid measurements, unusual measurements, and duplicate records.

The expected validation behavior is:

| File Row | Test Condition | Expected Behavior |
|---|---|---|
| 2 | Valid measurements | Accepted |
| 3 | Valid measurements | Accepted |
| 4 | Missing glucose | Excluded |
| 5 | Negative BMI | Excluded |
| 6 | Unusually high glucose | Accepted with warning |
| 7 | Nonnumeric glucose and fractional age | Excluded |
| 8 | Duplicate measurements | Accepted with warning |

The mixed dataset verifies that invalid records are excluded while accepted records remain eligible for prediction.

**Result:** Passed.

### Test Case 3 — Invalid Dataset

| Test Property | Expected Result |
|---|---:|
| Uploaded Records | 3 |
| Accepted Records | 0 |
| Excluded Records | 3 |
| Acceptance Rate | 0% |
| Prediction Allowed | No |

The invalid dataset verifies that prediction processing is prevented when no accepted records remain.

**Result:** Passed.

All three manual batch testing scenarios were reported as successful.

The test datasets contain synthetic measurements rather than actual patient information.

## 21. Manual Testing Summary

| Functional Area | Status |
|---|---|
| Dashboard Review | Passed |
| Clean Batch Dataset | Passed |
| Mixed Batch Dataset | Passed |
| Invalid Batch Dataset | Passed |
| Partial Dataset Acceptance | Passed |
| Invalid Record Exclusion | Passed |
| Warning Detection | Passed |
| Duplicate Record Detection | Passed |
| Prevention of Prediction Without Valid Records | Passed |
| Database Integration on Development Workstation | Deferred |
| Deployment Environment Verification | Pending |

The manual testing results describe the verified development scenarios.

They do not represent exhaustive testing of every possible interface interaction or deployment environment.

## 22. Identified Issues and Resolutions

Several issues were encountered and investigated during development and testing.

### Cross-Platform Dependency Compatibility

The original dependency configuration contained environment-specific package references that caused installation difficulties on Windows.

The dependency configuration was revised to improve compatibility between development environments.

### Windows Database Driver Compatibility

The Windows development workstation encountered application control restrictions affecting the PostgreSQL binary driver.

An alternative Python-based Psycopg implementation was used with the required PostgreSQL client library.

The driver import was subsequently verified.

However, a database connection issue remained on the development workstation.

Database integration testing was therefore deferred.

### Validation Error Message Consistency

Additional batch prediction tests initially expected error messages that differed from those generated by the upstream validation component.

The relevant assertions were reviewed and aligned with the intended validation behavior.

### Complex Measurement Handling

Additional testing identified a warning associated with converting complex-valued measurements into real numeric values.

The measurement preparation and validation behavior was reviewed to reject unsupported complex measurements appropriately.

Following the corrections, the batch prediction test suite passed successfully.

### Regression Verification

After resolving the identified testing issues, the complete project regression suite was executed.

The final recorded result was 365 passing tests and 16 passing subtests.

## 23. Development Contributions and Version Control

The analytics and batch prediction improvements were developed on the following Git branch:

```text
raquib/analytics-development
```

### Analytics Improvement Commit

```text
ecacdf5
```

Commit description:

```text
Enhance exploratory data analysis, dashboard visualizations and automated testing
```

The contribution included:

- Centralized analytics functions.
- Improved dashboard functionality.
- Updated exploratory data analysis notebook.
- Improved visualization functions.
- Analytics and visualization tests.

### Batch Prediction Improvement Commit

```text
60c5d61
```

Commit description:

```text
Enhance batch prediction reliability, file processing, input validation and automated testing
```

The contribution included:

- Improved batch validation.
- Improved CSV and Excel processing.
- Improved prediction engine validation.
- Expanded automated test coverage.
- Improved error handling.

Both commits were successfully pushed to the remote development branch.

## 24. Test Execution Instructions

Automated tests can be executed from the project root.

### Activate the Development Environment

```bash
conda activate uoda-diaml
```

### Run the Complete Test Suite

```bash
python -m pytest tests/ -q
```

### Run Machine Learning Tests

```bash
python -m pytest tests/test_ml_pipeline.py tests/test_preprocessing.py tests/test_model_evaluation.py tests/test_prediction.py -v
```

### Run Analytics and Visualization Tests

```bash
python -m pytest tests/test_analytics.py tests/test_charts.py -v
```

### Run Batch Processing Tests

```bash
python -m pytest tests/test_batch_validation.py tests/test_batch_files.py tests/test_batch_prediction.py -v
```

### Run PDF Report Tests

```bash
python -m pytest tests/test_report_preview.py tests/test_individual_report.py -v
```

### Launch the Application for Manual Testing

```bash
python -m streamlit run app.py
```

The application can then be reviewed through its local Streamlit interface.

## 25. Testing Limitations

The current testing process has the following limitations:

- Passing automated tests does not guarantee the absence of software defects.
- A formal code coverage percentage has not been recorded.
- Manual interface testing does not cover every possible user interaction.
- Comprehensive automated browser-based testing has not been established.
- Database integration testing was deferred on the development workstation.
- Production deployment verification remains necessary.
- Comprehensive performance and load testing has not been established.
- File processing tests do not constitute a complete security assessment.
- Compatibility across all operating systems and dependency versions has not been established.
- The testing process does not establish medical or clinical validity.

The reported test results should be interpreted within the scope of the executed test cases.

## 26. Future Testing Improvements

Potential testing improvements include:

- Introducing automated code coverage measurement.
- Implementing automated Streamlit interface testing.
- Expanding database integration tests.
- Introducing continuous integration through GitHub Actions.
- Adding deployment smoke tests.
- Expanding large-dataset performance testing.
- Measuring report generation performance.
- Expanding malformed file and security-related test cases.
- Testing additional operating system configurations.
- Performing external model validation using independent datasets.

These improvements may further strengthen the reliability and maintainability of the application.

## 27. Conclusion

The UODA DiaML testing process provides structured verification of machine learning functionality, dataset preprocessing, statistical analysis, interactive visualization, batch prediction, file processing, and report generation.

The final recorded automated regression suite contains 365 passing tests and 16 passing subtests with no failed tests.

Manual testing of the dashboard and three batch prediction scenarios was also reported as successful.

The testing results support the reliability of the implemented functionality within the evaluated development environment.

Further database integration, deployment, performance, and security verification remains necessary before broader operational use.

UODA DiaML remains an educational machine learning application and is not intended to replace professional medical diagnosis.

---

**Project:** UODA DiaML

**Group:** Group 6

**Technical Documentation:** M Raquib Rahman

**Testing Report Date:** November 29, 2026