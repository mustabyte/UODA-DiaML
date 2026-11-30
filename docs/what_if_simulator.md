
# What-If Prediction Simulator — UODA DiaML

## 1. Overview

The What-If Prediction Simulator is one of the two original features developed for UODA DiaML.

It provides an interactive environment where users can modify health-related measurements and observe how the trained machine learning model responds to hypothetical changes.

Unlike conventional prediction interfaces that generate a single classification, the simulator allows users to establish an original baseline, modify individual measurements, and compare the resulting predictions in real time.

The simulator is designed for educational exploration of machine learning model behavior rather than medical diagnosis or treatment recommendations.

## 2. Objectives

The primary objectives of the What-If Prediction Simulator are:

- Enable interactive exploration of machine learning predictions.
- Compare original and hypothetical health measurements.
- Demonstrate model sensitivity to changes in input features.
- Display changes in positive-class probability.
- Identify classification transitions.
- Maintain consistent input validation across the application.
- Reuse measurements from previously saved predictions.
- Preserve original prediction records.
- Generate downloadable simulation reports.
- Improve the interpretability of model outputs.

## 3. Feature Originality

Traditional diabetes prediction systems generally accept a set of measurements and return a predicted classification.

The What-If Prediction Simulator extends this functionality by allowing users to investigate hypothetical scenarios without creating a new independent prediction record for every modification.

| Conventional Prediction | What-If Simulator |
|---|---|
| Single set of measurements | Original and modified measurements |
| Single prediction result | Comparative prediction results |
| Manual prediction submission | Automatic prediction recalculation |
| Static probability display | Interactive probability comparison |
| No baseline management | Manual and saved prediction baselines |
| Limited comparison capabilities | Detailed measurement comparison |
| Individual prediction report | Comparative simulation report |

The feature introduces an interactive model exploration mechanism within the existing diabetes prediction system.

## 4. System Architecture

The simulator integrates the Streamlit application interface, shared validation components, trained machine learning pipeline, prediction repository, and PDF report-generation system.

```mermaid
flowchart TD
    A[What-If Simulator Interface] --> B{Baseline Source}
    B --> C[Manual Measurements]
    B --> D[Saved Prediction]
    D --> E[Prediction Repository]
    E --> F[(PostgreSQL Database)]
    C --> G[Input Validation]
    E --> G
    G --> H[Baseline Session State]
    H --> I[Interactive Measurement Sliders]
    I --> J[Simulation Validation]
    H --> K[Original Prediction]
    J --> L[Simulated Prediction]
    M[Trained Random Forest Pipeline] --> K
    M --> L
    K --> N[Prediction Comparison]
    L --> N
    N --> O[Probability Visualization]
    N --> P[Measurement Comparison]
    N --> Q[Simulation Report]
    Q --> R[Downloadable PDF]
```

The architecture separates baseline management, measurement validation, model inference, result presentation, and report generation into dedicated functions.

## 5. Related Files and Components

| File | Responsibility |
|---|---|
| `pages/what_if.py` | Simulator interface, state management, inference and comparison |
| `components/validation.py` | Shared feature definitions and input validation |
| `database/repository.py` | Retrieval of saved prediction records |
| `components/report_generator.py` | Simulation PDF report generation |
| `models/random_forest_pipeline.joblib` | Trained machine learning pipeline |
| `models/model_config.joblib` | Model configuration and classification threshold |
| `ml/predict.py` | General prediction functionality used elsewhere in the application |
| `app.py` | Application navigation and page registration |
| `.streamlit/config.toml` | Application theme configuration |

The simulator implements its own inference function while using the same trained model artifacts and shared validation rules as the wider application.

## 6. Technologies and Dependencies

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Streamlit | Interactive user interface and session state |
| Pandas | Measurement preparation and comparison tables |
| Plotly | Interactive probability comparison chart |
| Joblib | Loading trained model artifacts |
| Scikit-learn | Machine learning pipeline and probability estimation |
| PostgreSQL | Persistent storage of original prediction records |
| ReportLab | PDF report generation |
| HTML and CSS | Custom interface styling |

Python standard library utilities are also used for path resolution, finite-number validation, and HTML escaping.

## 7. Baseline Management

A baseline represents the original set of eight measurements against which hypothetical modifications are compared.

The simulator requires a valid baseline before enabling interactive simulation controls.

Two baseline sources are supported:

1. Manual Measurements
2. Saved Prediction

Both sources pass through the shared validation system before becoming active.

### 7.1 Manual Measurements

The manual baseline interface allows users to enter all eight model input features.

The form is implemented using Streamlit's `st.form()` and `st.number_input()` components.

The interface provides:

- Initially empty measurement fields.
- Two-column input arrangement.
- Measurement labels and units.
- Feature-specific numerical limits.
- Appropriate integer and decimal formats.
- A dedicated Set Baseline button.
- Validation feedback for incorrect measurements.

The submitted measurements are validated before being stored in session state.

Invalid submissions do not establish a baseline.

### 7.2 Saved Prediction

The saved prediction option allows users to retrieve measurements from previously stored prediction records.

The simulator requests up to 50 recent predictions using:

```python
get_all_predictions(limit=50, offset=0)
```

Available records are displayed in a selection menu containing:

- Prediction ID.
- Saved classification.
- Saved positive-class probability.

No prediction is selected automatically.

After selecting a record, users can preview its measurements before loading it as the active baseline.

The selected record is retrieved using:

```python
get_prediction_by_id(selected_id)
```

The retrieved measurements are converted into the model's expected feature structure and validated.

### 7.3 Baseline Activation

The `set_baseline()` function performs baseline activation.

Its responsibilities include:

1. Validating the submitted measurements.
2. Rejecting invalid input.
3. Normalizing numerical data types.
4. Storing a copy of the original measurements.
5. Recording the baseline source.
6. Preserving validation warnings.
7. Initializing all eight simulation slider values.

The original baseline remains separate from the simulated measurements throughout the comparison process.

### 7.4 Active Baseline Display

Once a baseline has been established, the interface displays:

- Active baseline source.
- Baseline readiness status.
- Expandable original measurement table.
- Baseline validation warnings, when applicable.

Users can establish a different baseline through the Change Simulation Baseline section.

### 7.5 Empty Simulator State

When no baseline exists, the simulator displays a dedicated empty-state interface.

Simulation controls and prediction comparisons are not executed until a valid baseline has been established.

This prevents inference from incomplete or undefined measurements.

## 8. Database Record Mapping

Database column names differ from the feature names expected by the machine learning pipeline.

The simulator uses the `DATABASE_COLUMNS` mapping to maintain compatibility between the database and model input structure.

| Model Feature | Database Column |
|---|---|
| Pregnancies | pregnancies |
| Glucose | glucose |
| BloodPressure | blood_pressure |
| SkinThickness | skin_thickness |
| Insulin | insulin |
| BMI | bmi |
| DiabetesPedigreeFunction | diabetes_pedigree_function |
| Age | age |

The `measurements_from_record()` function extracts the required measurements from a database record and converts them into a dictionary using the original model feature names.

This mapping prevents database naming conventions from interfering with machine learning inference.

## 9. Measurement Configuration

The simulator supports all eight features used during model training.

Measurement limits are obtained from the shared `FEATURE_RULES` configuration in `components/validation.py`.

### 9.1 Supported Measurements

| Measurement | Minimum | Maximum | Step | Unit |
|---|---:|---:|---:|---|
| Pregnancies | 0 | 20 | 1 | Count |
| Glucose | 1 | 600 | 1 | mg/dL |
| Diastolic Blood Pressure | 1 | 200 | 1 | mmHg |
| Skin Thickness | 1 | 150 | 1 | mm |
| Insulin | 1 | 1500 | 1 | µU/mL |
| Body Mass Index | 5 | 100 | 0.1 | kg/m² |
| Diabetes Pedigree Function | 0 | 5 | 0.001 | — |
| Age | 21 | 120 | 1 | Years |

These ranges represent application-level input screening rules. They must not be interpreted as clinically established healthy or unhealthy measurement ranges.

### 9.2 Numerical Data Types

The simulator distinguishes between integer and decimal measurements.

Integer measurements:

- Pregnancies
- Glucose
- BloodPressure
- SkinThickness
- Insulin
- Age

Decimal measurements:

- BMI
- DiabetesPedigreeFunction

The `INTEGER_FEATURES` collection is derived from the shared validation configuration rather than maintained as a separate hardcoded list.

### 9.3 Numerical Formatting

| Measurement Type | Display Format |
|---|---|
| Integer measurements | Whole numbers |
| BMI | One decimal place |
| Diabetes Pedigree Function | Three decimal places |
| Prediction probability | Two decimal places |
| Probability change | Two decimal places |

Consistent formatting improves readability while preserving numerical precision during model inference.

## 10. Session State Management

Streamlit reruns the application script when users interact with widgets.

The simulator uses `st.session_state` to preserve the active baseline and simulation values between reruns.

### 10.1 Primary Session State Variables

| State Key | Purpose |
|---|---|
| `what_if_baseline` | Stores original validated measurements |
| `what_if_source` | Identifies the active baseline source |
| `what_if_baseline_warnings` | Stores warnings associated with the baseline |
| `what_if_baseline_source` | Stores the selected baseline source option |
| `what_if_slider_{feature}` | Stores the current value of each simulation slider |

### 10.2 Widget State Variables

| State Key | Purpose |
|---|---|
| `what_if_manual_{feature}` | Identifies individual manual input widgets |
| `what_if_saved_prediction_id` | Stores the selected saved prediction ID |
| `what_if_load_prediction` | Identifies the Load Prediction button |
| `what_if_reset_measurements` | Identifies the reset button |
| `what_if_comparison_filter` | Stores the measurement comparison filter |
| `what_if_pdf_download` | Identifies the PDF download button |

### 10.3 State Initialization

The `initialize_simulator_state()` function initializes the required baseline-related variables only when they do not already exist.

This prevents existing simulation information from being overwritten during ordinary page reruns.

### 10.4 Baseline Isolation

The baseline measurements are stored as a separate dictionary.

Simulation sliders maintain their values through independent widget keys.

Consequently, modifying a slider does not directly modify the original baseline dictionary.

### 10.5 State Lifecycle

```mermaid
stateDiagram-v2
    [*] --> NoBaseline
    NoBaseline --> BaselineReady: Valid baseline established
    BaselineReady --> Simulating: Measurements modified
    Simulating --> Simulating: Slider interaction
    Simulating --> BaselineReady: Reset Measurements
    BaselineReady --> NoBaseline: Baseline source changed
    Simulating --> NoBaseline: Baseline source changed
    BaselineReady --> BaselineReady: Replacement baseline loaded
    Simulating --> BaselineReady: Replacement baseline loaded
```

Session state is used for interactive simulation management rather than permanent prediction storage.

The simulator does not provide persistent storage of complete simulation sessions across browser sessions.

## 11. Interactive Simulation Controls

After baseline activation, the simulator displays eight interactive measurement sliders.

The controls are divided into two groups.

### 11.1 Health Measurements

- Glucose
- Diastolic Blood Pressure
- Skin Thickness
- Insulin

### 11.2 Participant Measurements

- Body Mass Index
- Diabetes Pedigree Function
- Age
- Pregnancies

Each measurement control displays:

- Measurement name.
- Measurement unit.
- Original baseline value.
- Interactive slider.
- Current difference from the baseline.
- Modified or unchanged indication.

The slider limits are obtained from the shared validation configuration.

### 11.3 Automatic Prediction Updates

Unlike the individual prediction interface, the simulator does not require users to submit a separate prediction form after every measurement adjustment.

Changing a slider triggers a Streamlit rerun.

The updated measurements are validated and passed to the trained model, allowing the comparison results to update automatically.

No additional model training is performed during this process.

## 12. Input Validation

The simulator uses the shared validation system implemented in `components/validation.py`.

Both original and simulated measurements are subject to the same input screening rules.

### 12.1 Validation Requirements

The validation system checks:

- Input dictionary structure.
- Required feature availability.
- Unexpected feature names.
- Missing or empty values.
- Numerical validity.
- Finite numerical values.
- Integer-only measurement requirements.
- Minimum and maximum accepted values.

Boolean values are not accepted as numerical measurements.

### 12.2 Validation Result Structure

The shared `ValidationResult` data class contains:

| Attribute | Description |
|---|---|
| `is_valid` | Indicates whether the submitted input is valid |
| `cleaned_data` | Stores validated and normalized measurements |
| `errors` | Stores validation errors by feature |
| `warnings` | Stores non-blocking measurement warnings |
| `has_warnings` | Indicates whether warnings exist |
| `status` | Returns valid, warning or invalid |

### 12.3 Measurement Warnings

Measurements within accepted limits may still generate warnings when they exceed application-defined screening boundaries.

| Measurement | Lower Warning Boundary | Upper Warning Boundary |
|---|---:|---:|
| Pregnancies | — | 12 |
| Glucose | 50 | 250 |
| Blood Pressure | 40 | 120 |
| Skin Thickness | — | 80 |
| Insulin | — | 500 |
| BMI | 15 | 50 |
| Diabetes Pedigree Function | — | 2.5 |
| Age | — | 81 |

Warnings are generated when measurements fall strictly below or above the corresponding warning boundaries.

A warning does not automatically invalidate a measurement.

### 12.4 Blocking and Non-Blocking Validation

| Validation Status | System Behavior |
|---|---|
| Valid | Continue to model inference |
| Valid with warnings | Display warnings and continue |
| Invalid | Display errors and stop simulation inference |

The simulator uses `st.stop()` to prevent further execution when the simulated measurements are invalid.

### 12.5 DataFrame Preparation

The `prepare_prediction_dataframe()` function validates the measurement dictionary and converts it into a single-row Pandas DataFrame.

The DataFrame columns follow the order defined in `FEATURE_COLUMNS`.

This ensures consistency with the feature arrangement expected by the trained model.

## 13. Machine Learning Integration

The simulator uses the trained Random Forest pipeline developed during the machine learning phase of UODA DiaML.

### 13.1 Model Artifacts

```text
models/
├── random_forest_pipeline.joblib
└── model_config.joblib
```

The pipeline contains the trained machine learning model and its associated preprocessing operations.

The configuration file provides model metadata and prediction settings.

### 13.2 Model Loading

The simulator implements a dedicated `load_model()` function.

The model and configuration are loaded using Joblib.

The function is decorated with:

```python
@st.cache_resource
```

Resource caching allows the loaded pipeline and configuration to be reused across application reruns instead of repeatedly reading the model files.

### 13.3 Classification Threshold

The classification threshold is obtained from the loaded model configuration.

A fallback value of `0.40` is used when the threshold is absent.

Before inference, the simulator verifies that the threshold is finite and within the interval from zero to one.

The current project configuration uses a classification threshold of 40%.

### 13.4 Prediction Calculation

The simulator uses the `calculate_prediction()` function to evaluate both the original and simulated measurements.

The function performs the following operations:

1. Validate and prepare the measurement DataFrame.
2. Execute the trained pipeline's `predict_proba()` method.
3. Locate the positive class using `pipeline.classes_`.
4. Extract the positive-class probability.
5. Verify that the probability is finite and within the valid range.
6. Apply the classification threshold.
7. Return the probability and classification.

The positive-class index is determined using:

```python
positive_index = list(pipeline.classes_).index(1)
```

This explicitly identifies the probability associated with class 1.

### 13.5 Prediction Result Structure

The simulator returns prediction results in the following structure:

```python
{
    "probability": probability,
    "classification": classification
}
```

The probability is preserved as an unrounded floating-point value for subsequent comparison.

Formatting is applied when displaying the results.

### 13.6 Relationship with the General Prediction Module

The application also contains the general prediction module `ml/predict.py`.

Both implementations use the saved Random Forest pipeline.

However, the simulator performs inference through its own `calculate_prediction()` function.

| General Prediction Module | What-If Simulator |
|---|---|
| `load_prediction_model()` | `load_model()` |
| `prepare_input()` | `prepare_prediction_dataframe()` |
| `predict_diabetes()` | `calculate_prediction()` |
| Configuration-based feature ordering | Shared validation feature ordering |
| Rounded probability in returned result | Unrounded probability in returned result |
| General prediction result structure | Comparative simulation result structure |

This dedicated implementation supports precise probability comparisons and integration with the simulator's interactive interface.

## 14. Classification Logic

The model produces a positive-class probability between zero and one.

The predicted classification is determined using the configured threshold.

```text
If probability >= threshold:
    Classification = Positive

Otherwise:
    Classification = Negative
```

For a threshold of 0.40:

| Positive-Class Probability | Classification |
|---:|---|
| 0.15 | Negative |
| 0.39 | Negative |
| 0.40 | Positive |
| 0.65 | Positive |
| 0.90 | Positive |

Both original and simulated predictions use the same classification threshold.

This ensures that classification comparisons are based on consistent decision rules.

The classification threshold is a machine learning decision boundary, not a clinical diagnostic threshold.

## 15. Simulation Execution Workflow

The simulator evaluates the original and modified measurements independently.

```mermaid
flowchart TD
    A[Open What-If Simulator] --> B[Initialize Session State]
    B --> C[Load Model and Configuration]
    C --> D{Valid Active Baseline?}
    D -->|No| E[Select Baseline Source]
    E --> F[Validate Baseline]
    F -->|Invalid| E
    F -->|Valid| G[Store Baseline]
    G --> H[Initialize Sliders]
    D -->|Yes| H
    H --> I[Adjust Measurements]
    I --> J[Validate Simulated Input]
    J -->|Invalid| K[Display Validation Errors]
    J -->|Valid| L[Calculate Original Prediction]
    L --> M[Calculate Simulated Prediction]
    M --> N[Compare Results]
    N --> O[Display Charts and Insights]
    O --> P[Display Measurement Comparison]
    P --> Q[Generate Simulation PDF]
    Q --> R{Further Adjustments?}
    R -->|Yes| I
    R -->|No| S[Retain Current Session State]
```

The original prediction is recalculated using the current loaded model rather than relying exclusively on a probability previously stored in the database.

This allows the original and simulated measurements to be evaluated using the same model and threshold.

## 16. Probability Comparison

The simulator compares the positive-class probabilities of the original and modified measurements.

### 16.1 Probability Change Calculation

The probability difference is calculated using:

```text
Probability Change (pp) =
    (Simulated Probability - Original Probability) × 100
```

The result is expressed in percentage points.

### 16.2 Interpretation

| Probability Change | Interpretation |
|---|---|
| Positive value | Increase in model probability |
| Negative value | Decrease in model probability |
| Approximately zero | No meaningful numerical change in model probability |

The simulator uses a small numerical tolerance of `1e-8` when identifying effectively unchanged probability differences.

### 16.3 Illustrative Example

| Result | Probability |
|---|---:|
| Original Prediction | 65.00% |
| Simulated Prediction | 35.00% |
| Probability Change | -30.00 pp |

Calculation:

```text
(0.35 - 0.65) × 100 = -30.00 pp
```

The simulated model probability is 30 percentage points lower than the original model probability.

This example illustrates the comparison calculation and does not represent a recorded clinical outcome.

### 16.4 Percentage Points vs. Percentage Change

Percentage points describe the absolute difference between two percentages.

A change from 65% to 35% represents a decrease of 30 percentage points.

It does not represent a relative decrease of 30%.

The simulator uses percentage points to avoid ambiguity when comparing prediction probabilities.

## 17. Classification Transition Analysis

The simulator identifies whether hypothetical measurement modifications cause the model classification to change.

Four classification transitions are possible.

| Original Classification | Simulated Classification | Transition |
|---|---|---|
| Negative | Negative | Classification unchanged |
| Negative | Positive | Crossed threshold upward |
| Positive | Negative | Crossed threshold downward |
| Positive | Positive | Classification unchanged |

The `render_simulation_insights()` function displays the original and simulated classifications alongside an explanation of whether the threshold was crossed.

A probability change can occur without producing a classification change.

For example, a decrease from 80% to 55% remains a Positive classification when the threshold is 40%.

## 18. Simulation Result Interface

The simulation results are presented through three primary summary cards.

### 18.1 Original Prediction

Displays:

- Original positive-class probability.
- Original classification.
- Probability progress indicator.

### 18.2 Simulated Prediction

Displays:

- Simulated positive-class probability.
- Simulated classification.
- Probability progress indicator.

### 18.3 Probability Change

Displays:

- Signed probability difference.
- Percentage-point unit.
- Direction of probability change.
- Descriptive explanation.

### 18.4 Visual Color System

| Color | Hexadecimal Value | Purpose |
|---|---|---|
| Teal | `#14B8A6` | Negative classification or decreasing probability |
| Red | `#EF4444` | Positive classification or increasing probability |
| Amber | `#F59E0B` | Modified measurements and threshold indicators |
| Slate | `#94A3B8` | Unchanged measurements and neutral indicators |

The colors represent model output states and interface indicators.

They do not independently indicate clinical improvement, deterioration or medical urgency.

## 19. Probability Comparison Visualization

The simulator uses Plotly to create an interactive bar chart.

The chart is generated by the `create_comparison_chart()` function.

### 19.1 Chart Components

- Original prediction bar.
- Simulated prediction bar.
- Percentage labels.
- Classification-based bar colors.
- Interactive hover information.
- Horizontal classification threshold line.
- Percentage-based vertical axis.

### 19.2 Threshold Visualization

A dashed amber line represents the configured classification threshold.

This allows users to visually identify whether either prediction falls above or below the model decision boundary.

### 19.3 Interactive Behavior

The chart is regenerated when the simulation measurements change.

The visualization uses responsive sizing, transparent backgrounds, and Streamlit theme integration to maintain consistency with the application's light and dark themes.

## 20. Measurement Comparison

The simulator provides a detailed comparison table containing the original and modified values of all eight measurements.

### 20.1 Table Structure

| Column | Description |
|---|---|
| Measurement | Human-readable measurement name |
| Original | Original baseline value |
| Simulated | Current hypothetical value |
| Change | Signed difference between values |
| Unit | Measurement unit |
| Status | Modified or Unchanged |

### 20.2 Difference Calculation

Measurement differences are calculated using:

```text
Measurement Change = Simulated Value - Original Value
```

The displayed differences follow the numerical formatting appropriate for each feature.

### 20.3 Modified Measurement Detection

The `count_modified_measurements()` function compares each original measurement with its simulated equivalent.

A measurement is counted as modified when the absolute numerical difference exceeds `1e-8`.

This tolerance reduces the effect of minor floating-point representation differences.

### 20.4 Comparison Filters

Two comparison filters are available:

| Filter | Behavior |
|---|---|
| All | Displays all eight measurements |
| Modified | Displays only modified measurements |

If no measurements have been modified, the Modified filter displays an informational message.

### 20.5 Conditional Formatting

The comparison table uses Pandas styling to highlight modified measurements and their numerical differences.

Modified values are highlighted in amber, while unchanged indicators use slate.

The measurement name column remains pinned for improved readability.

## 21. Reset and Baseline Replacement

The simulator provides separate mechanisms for resetting measurements and clearing the active simulation.

### 21.1 Reset Measurements

The Reset Measurements button restores all simulation sliders to their original baseline values.

The `reset_simulation()` function:

1. Retrieves the active baseline.
2. Checks whether the baseline exists.
3. Iterates through the baseline measurements.
4. Restores each corresponding slider state value.

The baseline itself is not deleted or modified.

### 21.2 Callback-Based Reset

The reset function is registered as a Streamlit button callback.

```python
on_click=reset_simulation
```

This allows slider state values to be restored before the widgets are instantiated during the subsequent script execution.

The callback-based approach avoids attempting to modify already-instantiated widget state during the same execution cycle.

### 21.3 Clearing the Simulation

The `clear_simulation()` function:

- Removes the active baseline.
- Clears the recorded baseline source.
- Clears baseline warnings.
- Removes all eight simulation slider state values.

The function is registered as the baseline source selection callback.

### 21.4 Reset vs. Clear

| Operation | Reset Measurements | Clear Simulation |
|---|---|---|
| Preserve baseline | Yes | No |
| Preserve baseline source | Yes | No |
| Preserve baseline warnings | Yes | No |
| Restore original slider values | Yes | No |
| Remove slider state | No | Yes |
| Require a new baseline | No | Yes |

These separate operations provide predictable state management during simulation.

## 22. Prediction History Integration

The simulator integrates with Prediction History through the database repository.

### 22.1 Repository Functions

| Function | Purpose |
|---|---|
| `get_all_predictions()` | Retrieve recent prediction records |
| `get_prediction_by_id()` | Retrieve a selected prediction record |

### 22.2 Saved Prediction Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant S as Simulator
    participant R as Repository
    participant D as Database
    U->>S: Select Saved Prediction
    S->>R: Request recent records
    R->>D: Retrieve prediction records
    D-->>R: Stored records
    R-->>S: Available predictions
    S-->>U: Display selection and preview
    U->>S: Load selected prediction
    S->>R: Request prediction by ID
    R->>D: Retrieve selected record
    D-->>R: Prediction record
    R-->>S: Record measurements
    S->>S: Map and validate measurements
    S-->>U: Activate baseline
```

### 22.3 Database Write Behavior

The simulator does not automatically insert hypothetical predictions into Prediction History.

The original saved prediction remains unchanged.

No database update or insertion function is invoked by the simulator's inference workflow.

This prevents hypothetical scenarios from being mixed with previously stored prediction records.

### 22.4 Saved Probability and Recalculated Probability

The saved prediction selection interface displays the probability originally stored with the selected record.

After loading the baseline, the simulator recalculates its probability using the currently loaded model.

The recalculated probability may differ from the stored value if model artifacts, prediction settings or numerical precision have changed.

## 23. Personalized Simulation Report

The simulator integrates with the Personalized Prediction Report Generator, the second original feature of UODA DiaML.

Users can download a PDF containing the current simulation comparison.

### 23.1 Report Generation Function

The simulator calls:

```python
generate_what_if_report()
```

from `components/report_generator.py`.

### 23.2 Report Input Data

The report-generation interface receives:

| Parameter | Description |
|---|---|
| Baseline measurements | Original validated measurements |
| Simulated measurements | Current validated hypothetical measurements |
| Original result | Original probability and classification |
| Simulated result | Simulated probability and classification |
| Threshold | Current model classification threshold |
| Source | Baseline source description |
| Model name | Name of the loaded model |
| Model version | Model version metadata |
| Baseline warnings | Warnings associated with original measurements |
| Simulation warnings | Warnings associated with modified measurements |

### 23.3 Report Contents

The simulation report is designed to communicate:

- Original and simulated measurements.
- Original and simulated prediction results.
- Probability differences.
- Classification comparison.
- Baseline source.
- Model information.
- Measurement validation warnings.
- Educational limitations.

All eight measurements are supplied to the report generator regardless of the active comparison table filter.

### 23.4 PDF Download

The generated PDF is made available through Streamlit's `st.download_button()` component.

The filename is created using:

```python
generate_report_filename("What_If_Simulation")
```

The download uses the `application/pdf` MIME type.

The download button specifies `on_click="ignore"` to avoid triggering an unnecessary application rerun when downloading the prepared report.

### 23.5 Report Generation Failure

If PDF generation fails, the simulator displays an error message.

The previously calculated simulation results remain available.

Report-generation failure does not automatically invalidate the simulation results.

### 23.6 Persistence

Downloading a simulation report does not save the hypothetical prediction to the database.

The PDF acts as an independent exported representation of the current simulation.

## 24. Function Reference

The simulator is organized into dedicated functions to improve readability, maintainability and separation of responsibilities.

### 24.1 Styling and Configuration Functions

| Function | Responsibility |
|---|---|
| `apply_what_if_styles()` | Apply custom simulator HTML and CSS styling |
| `get_measurement_range()` | Retrieve feature limits and slider step |
| `get_measurement_format()` | Determine numerical widget format |
| `format_measurement()` | Format measurement values and units |
| `normalize_measurements()` | Convert measurements into expected numerical types |
| `get_classification_color()` | Return classification display color |

### 24.2 Model and Data Functions

| Function | Responsibility |
|---|---|
| `load_model()` | Load and cache trained model artifacts |
| `calculate_prediction()` | Generate probability and classification |
| `measurements_from_record()` | Convert database records into model measurements |
| `count_modified_measurements()` | Count modified input features |

### 24.3 State Management Functions

| Function | Responsibility |
|---|---|
| `initialize_simulator_state()` | Initialize required session state variables |
| `clear_simulation()` | Clear baseline and slider state |
| `set_baseline()` | Validate and activate original measurements |
| `reset_simulation()` | Restore sliders to baseline values |

### 24.4 Baseline Interface Functions

| Function | Responsibility |
|---|---|
| `render_manual_baseline()` | Display manual measurement form |
| `render_saved_baseline()` | Retrieve and display saved prediction options |
| `render_baseline_selector()` | Display baseline source selection |
| `render_active_baseline()` | Display active baseline details and warnings |
| `render_empty_state()` | Display the interface before baseline activation |

### 24.5 Simulation Control Functions

| Function | Responsibility |
|---|---|
| `render_measurement_slider()` | Display an individual measurement slider |
| `render_simulation_controls()` | Display all simulation controls and reset action |
| `render_simulation_validation()` | Display validation errors and warnings |

### 24.6 Result Presentation Functions

| Function | Responsibility |
|---|---|
| `render_summary_card()` | Display reusable analytical summary cards |
| `render_result_cards()` | Display original, simulated and change results |
| `create_comparison_chart()` | Generate the Plotly probability comparison chart |
| `render_simulation_insights()` | Explain classification transitions and probability changes |
| `render_prediction_comparison()` | Assemble the simulation result section |

### 24.7 Measurement Comparison Functions

| Function | Responsibility |
|---|---|
| `build_measurement_comparison()` | Construct the original versus simulated DataFrame |
| `style_measurement_comparison()` | Apply conditional table formatting |
| `render_measurement_comparison()` | Display the comparison table and filters |

### 24.8 Reporting and Information Functions

| Function | Responsibility |
|---|---|
| `render_simulation_report()` | Generate and expose the simulation PDF download |
| `render_simulator_information()` | Display model information and limitations |
| `render_disclaimer()` | Display the educational-use disclaimer |

## 25. User Interface Design

The simulator follows the visual design principles established throughout UODA DiaML.

### 25.1 Interface Organization

The active simulator interface is arranged into the following sections:

1. Page title and description.
2. Active baseline information.
3. Baseline replacement controls.
4. Interactive measurement controls.
5. Validation feedback.
6. Simulation result cards.
7. Probability comparison chart.
8. Classification transition and insights.
9. Measurement comparison table.
10. Simulation report download.
11. Model information and limitations.
12. Educational disclaimer.

### 25.2 Custom Styling

The simulator uses HTML and CSS rendered through `st.html()` to implement:

- Analytical summary cards.
- Baseline status indicators.
- Probability progress bars.
- Measurement labels.
- Numerical change indicators.
- Classification transition displays.
- Empty-state components.
- Responsive layout adjustments.

Dynamic text inserted into reusable HTML components is escaped where applicable using Python's `html.escape()` function.

### 25.3 Responsive Design

The simulator includes CSS adjustments for viewport widths of 768 pixels or less.

These adjustments reduce card padding, card value font sizes, and baseline container padding.

The design also uses Streamlit columns, expandable sections, and stretch-width components to improve usability across different screen sizes.

### 25.4 Theme Compatibility

The simulator uses transparent and semi-transparent backgrounds, shared application colors, and Streamlit theme integration.

This approach supports the application's configured dark and light themes without requiring separate simulator implementations.

## 26. Error Handling

The simulator includes error handling at important stages of the execution workflow.

| Error Scenario | System Response |
|---|---|
| Model files unavailable | Display model loading error and stop execution |
| Invalid classification threshold | Display model configuration error and stop execution |
| Incomplete manual measurements | Display validation feedback |
| Invalid baseline measurements | Reject baseline activation |
| Database retrieval failure | Display prediction history connection error |
| No saved predictions | Display informational message and prediction page link |
| Selected record unavailable | Display record-not-found message |
| Selected record fails validation | Reject the saved baseline |
| Invalid simulated measurements | Display validation errors and stop inference |
| Invalid model probability | Reject prediction calculation |
| Model inference failure | Display simulation calculation error |
| PDF generation failure | Display report-generation error |
| No modified measurements | Display an informational comparison message |

Expected failures are handled through Streamlit feedback components and controlled execution flow.

This reduces the likelihood of incomplete or invalid simulation results being presented to users.

## 27. Performance Considerations

### 27.1 Model Resource Caching

The trained pipeline and configuration are cached using `st.cache_resource`.

This reduces repeated model artifact loading during slider interactions.

### 27.2 Lightweight Inference

Each simulation comparison evaluates two single-record inputs:

- Original baseline measurements.
- Current simulated measurements.

The existing trained pipeline is reused for both evaluations.

No model retraining or dataset-wide processing is required.

### 27.3 Session-Based State

The original baseline and current slider values are maintained in session state.

This avoids unnecessary database retrieval for every measurement adjustment.

### 27.4 Limited Saved Record Retrieval

The saved prediction selector retrieves a maximum of 50 recent records.

This limits the number of records displayed in the selection interface.

The saved baseline selector may still retrieve records during page reruns when that source is active.

### 27.5 Report Generation Considerations

The PDF report is generated during the valid simulation rendering workflow.

Consequently, repeated slider interactions may regenerate the PDF.

On-demand report generation could reduce unnecessary processing in a future implementation.

## 28. Development Challenges and Solutions

### 28.1 Preserving the Original Baseline

**Challenge:** Interactive measurement changes must not overwrite the original measurements.

**Solution:** Store the baseline separately from the slider widget values in session state.

### 28.2 Managing Streamlit Reruns

**Challenge:** Streamlit reruns the page script after widget interactions.

**Solution:** Initialize state conditionally and maintain stable widget keys across reruns.

### 28.3 Resetting Existing Widgets

**Challenge:** Updating widget state after widget instantiation can cause Streamlit state modification errors.

**Solution:** Register the reset function as a button callback so that values are restored before widget creation during the next execution.

### 28.4 Maintaining Validation Consistency

**Challenge:** Independent validation rules could produce inconsistent behavior between prediction and simulation interfaces.

**Solution:** Reuse `FEATURE_COLUMNS`, `FEATURE_RULES`, and shared validation functions.

### 28.5 Database Feature Compatibility

**Challenge:** Stored database column names differ from the model's feature names.

**Solution:** Introduce an explicit database-to-model feature mapping.

### 28.6 Probability Comparison Precision

**Challenge:** Premature rounding can reduce the precision of probability differences.

**Solution:** Preserve the original floating-point probability during simulation calculations and round only for display.

### 28.7 Preventing Hypothetical Record Persistence

**Challenge:** Saving every simulation adjustment would create unnecessary prediction records.

**Solution:** Keep hypothetical measurements and results within the interactive simulation workflow without automatically writing them to the database.

### 28.8 Integrating PDF Reporting

**Challenge:** The report must represent the current simulation rather than an earlier set of slider values.

**Solution:** Supply the current validated measurements and prediction results directly to the simulation report-generation function.

## 29. Functional Testing

The following test scenarios define the expected behavior of the What-If Prediction Simulator.

### 29.1 Baseline Management Tests

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| WI-01 | Open simulator without a baseline | Display baseline selection and empty state |
| WI-02 | Submit complete valid manual measurements | Establish baseline |
| WI-03 | Submit incomplete manual measurements | Display validation errors |
| WI-04 | Load saved prediction | Establish baseline from stored measurements |
| WI-05 | Select saved source without available records | Display informational message |
| WI-06 | Change baseline source | Clear previous simulation state |
| WI-07 | Replace active baseline | Initialize sliders using replacement measurements |

### 29.2 Simulation Control Tests

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| WI-08 | Modify one measurement | Recalculate simulated prediction |
| WI-09 | Modify multiple measurements | Update comparison and modified count |
| WI-10 | Keep all measurements unchanged | Produce identical original and simulated results |
| WI-11 | Reset measurements | Restore original baseline values |
| WI-12 | Modify decimal measurements | Preserve appropriate numerical formatting |
| WI-13 | Enter unusual but accepted baseline values | Display non-blocking warnings |

### 29.3 Prediction and Comparison Tests

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| WI-14 | Probability increases | Display positive percentage-point change |
| WI-15 | Probability decreases | Display negative percentage-point change |
| WI-16 | Probability remains unchanged | Display neutral probability change |
| WI-17 | Probability crosses threshold upward | Display Negative to Positive transition |
| WI-18 | Probability crosses threshold downward | Display Positive to Negative transition |
| WI-19 | Probability changes without crossing threshold | Preserve classification |
| WI-20 | Select Modified comparison filter | Display modified measurements only |
| WI-21 | Select Modified filter with no changes | Display informational message |

### 29.4 Integration and Reporting Tests

| Test ID | Test Scenario | Expected Result |
|---|---|---|
| WI-22 | Retrieve saved prediction | Load corresponding measurements |
| WI-23 | Modify a saved prediction baseline | Preserve original database record |
| WI-24 | Download simulation PDF | Produce comparative simulation report |
| WI-25 | Download PDF with Modified filter active | Include all eight measurements |
| WI-26 | Generate report with measurement warnings | Include applicable warnings |
| WI-27 | Database connection unavailable | Display controlled retrieval error |
| WI-28 | Model artifact unavailable | Display controlled model loading error |
| WI-29 | PDF generation fails | Preserve visible simulation results |

These scenarios describe the intended functional verification coverage. They do not represent 29 independently executed automated tests.

Detailed project-wide testing information is maintained in `docs/testing_report.md`.

## 30. Example Simulation Scenario

The following illustrative scenario demonstrates the comparison workflow.

### 30.1 Original and Simulated Measurements

| Measurement | Original | Simulated | Change |
|---|---:|---:|---:|
| Pregnancies | 3 | 3 | — |
| Glucose | 180 | 120 | -60 |
| Blood Pressure | 85 | 85 | — |
| Skin Thickness | 32 | 32 | — |
| Insulin | 210 | 110 | -100 |
| BMI | 35.6 | 28.4 | -7.2 |
| Diabetes Pedigree Function | 0.650 | 0.650 | — |
| Age | 42 | 42 | — |

### 30.2 Measurement Summary

| Metric | Value |
|---|---:|
| Total measurements | 8 |
| Modified measurements | 3 |
| Unchanged measurements | 5 |
| Modified measurement percentage | 37.5% |

### 30.3 Simulation Process

The original measurements establish the baseline.

Glucose, Insulin, and BMI are then modified while the remaining five measurements stay unchanged.

The trained model evaluates both measurement sets independently.

The resulting probabilities are compared using the configured classification threshold.

The exact prediction probabilities depend on the loaded trained model artifacts.

The scenario demonstrates model exploration and must not be interpreted as a recommended health intervention.

## 31. Model Interpretability

The What-If Prediction Simulator provides an interactive form of local model exploration.

It allows users to observe how the trained model responds to hypothetical changes around a specific baseline.

The simulator can help demonstrate:

- Sensitivity to individual measurement changes.
- Combined effects of multiple feature modifications.
- Changes in predicted probability.
- Classification threshold behavior.
- Differences between original and hypothetical input combinations.

However, the simulator does not calculate formal feature attribution values.

When several measurements are modified simultaneously, the resulting probability difference cannot automatically be attributed to a single feature.

The simulator complements, rather than replaces, the feature importance and model evaluation information available in Model Analytics.

## 32. Limitations

### 32.1 Non-Causal Predictions

The trained model identifies statistical relationships learned from historical data.

Changing a measurement in the simulator does not establish that the corresponding real-world change would cause the same difference in diabetes risk.

### 32.2 Dataset Limitations

The model is trained using the Pima Indians Diabetes Dataset.

The dataset has a limited sample size and represents a specific population.

Prediction behavior may not generalize reliably to other populations.

### 32.3 Hypothetical Measurement Combinations

The simulator validates measurements individually.

It does not comprehensively evaluate whether combinations of hypothetical measurements are physiologically realistic.

### 32.4 Out-of-Distribution Inputs

Accepted measurement ranges may include values that are uncommon or absent in the original training dataset.

Model predictions for such inputs may be less reliable.

### 32.5 Fixed Model Configuration

The simulator uses the currently saved trained pipeline and classification threshold.

Users cannot retrain the model or modify its classification threshold through the simulation interface.

### 32.6 Probability Calibration

The displayed probabilities are model-generated positive-class estimates.

They must not be assumed to represent clinically calibrated individual diabetes risk.

### 32.7 Limited Saved Prediction Selection

The saved baseline selector displays up to 50 recent prediction records.

It does not provide a complete historical search interface.

### 32.8 Session-Based Simulation Storage

Hypothetical simulations are not automatically stored in the database.

Users must download the simulation report if they require an exported record of the current comparison.

### 32.9 No Automated Scenario Optimization

The simulator does not automatically search for measurement combinations that minimize or maximize the model probability.

All hypothetical adjustments are controlled manually by the user.

### 32.10 Medical Limitations

The simulator cannot:

- Diagnose diabetes.
- Recommend medical treatment.
- Predict the clinical effect of medication.
- Establish causal relationships.
- Replace professional medical assessment.

## 33. Future Improvements

Potential future enhancements include:

| Enhancement | Description |
|---|---|
| Multiple Scenario Comparison | Compare several hypothetical scenarios against one baseline |
| Scenario Persistence | Store explicitly selected simulation scenarios separately from prediction history |
| Baseline Search | Search older saved predictions using additional filters |
| Feature Sensitivity Analysis | Visualize model probability across a range of individual feature values |
| Explainable AI Integration | Integrate feature attribution methods such as SHAP |
| Input Distribution Analysis | Identify hypothetical measurements outside the training data distribution |
| Scenario Constraints | Introduce additional checks for unrealistic feature combinations |
| On-Demand PDF Generation | Generate reports only when explicitly requested |
| Shared Inference Utilities | Consolidate duplicated prediction logic across application modules |
| Dedicated Automated Testing | Expand automated coverage of simulator state and comparison functions |
| Accessibility Improvements | Improve keyboard navigation and non-color-based result indicators |

These enhancements represent potential extensions and are not part of the current implemented feature set.

## 34. Educational and Ethical Considerations

The simulator is intended to demonstrate machine learning model behavior through hypothetical measurement changes.

Users must distinguish between:

- Model-generated probabilities and actual medical risk.
- Statistical relationships and causal relationships.
- Classification thresholds and clinical diagnostic criteria.
- Hypothetical measurements and verified medical observations.

The application displays an educational disclaimer to communicate these limitations.

> UODA DiaML is an educational machine learning project. Hypothetical model outputs are not medical advice, diagnoses or clinical recommendations.

The simulator should be used responsibly and exclusively within its intended educational context.

## 35. Conclusion

The What-If Prediction Simulator extends UODA DiaML beyond conventional single-record diabetes classification by introducing an interactive environment for hypothetical model exploration.

Its implementation integrates validated baseline management, session-based simulation controls, trained model inference, probability comparison, classification transition analysis, interactive visualization, saved prediction retrieval, and personalized PDF reporting.

The simulator preserves original prediction records while allowing users to explore alternative measurement combinations without retraining the model or automatically storing hypothetical results.

Through this functionality, UODA DiaML provides a more interactive and interpretable educational machine learning experience while maintaining clear limitations regarding medical diagnosis and causal interpretation.

---

**Project:** UODA DiaML — Diabetes Prediction & Analytics System

**Group:** Group 6

**Technical Documentation:** Mustabshera Binte Junayed
