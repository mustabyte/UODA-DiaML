
# Application Development — UODA DiaML

## 1. Overview

UODA DiaML — Diabetes Prediction & Analytics System is an interactive machine learning web application developed using Python and Streamlit.

The application integrates machine learning predictions, exploratory data analysis, interactive simulation, batch processing, persistent prediction management, model performance evaluation, and automated report generation within a unified interface.

The development process focused on creating a functional, maintainable, visually consistent, and user-friendly educational application.

The application was developed collaboratively by three members of Group 6, with responsibilities distributed across machine learning development, application engineering, data analytics, software testing, and system integration.

## 2. Development Objectives

The primary application development objectives were:

- Develop an interactive machine learning web application.
- Integrate a trained diabetes classification model.
- Provide an intuitive interface for entering health-related measurements.
- Present prediction results in an understandable format.
- Support interactive dataset exploration.
- Enable simulation of modified prediction inputs.
- Support multiple predictions through uploaded files.
- Maintain persistent prediction history.
- Generate downloadable personalized reports.
- Provide interactive model performance visualizations.
- Maintain consistent light and dark theme appearances.
- Implement reusable and maintainable application components.
- Support automated and manual software testing.
- Prepare the application for public educational deployment.

## 3. Development Environment

### Development Tools

| Tool | Purpose |
|---|---|
| Python 3.11.18 | Primary programming language |
| Visual Studio Code | Source code development |
| Conda | Python environment management |
| Jupyter Notebook | Data exploration and machine learning experimentation |
| Streamlit | Interactive web application development |
| Git | Version control |
| GitHub | Collaborative development and repository management |
| Supabase | Hosted PostgreSQL database |
| Pytest | Automated software testing |

### Python Environment

The project uses a dedicated Conda environment named:

```text
uoda-diaml
```

A dedicated environment isolates project dependencies from other Python applications.

The project dependency specification is maintained in:

```text
requirements.txt
```

The application can be started using:

```bash
conda activate uoda-diaml

python -m streamlit run app.py
```

Detailed installation and deployment instructions are maintained in [Deployment Guide](deployment_guide.md).

## 4. Framework Selection

Streamlit was selected as the primary application development framework.

Streamlit allows interactive data-driven web applications to be developed directly using Python.

### Reasons for Selecting Streamlit

- Direct integration with Python machine learning libraries.
- Built-in interactive input widgets.
- Native support for data tables.
- Interactive chart integration.
- Multipage application support.
- Session state management.
- Resource and data caching.
- Built-in file upload functionality.
- Download button support.
- Theme customization.
- Simplified deployment workflow.

The framework allows machine learning functionality and application interfaces to be developed without requiring a separate JavaScript frontend or REST API.

### Framework Responsibilities

| Responsibility | Streamlit Functionality |
|---|---|
| Application configuration | Page configuration |
| Navigation | Multipage navigation |
| Input collection | Forms and widgets |
| Interactive controls | Sliders, selectors, and buttons |
| Data presentation | Tables and metrics |
| Visualization | Interactive chart rendering |
| File processing interface | File uploader |
| Report distribution | Download buttons |
| Temporary application state | Session state |
| Resource optimization | Caching |
| Application appearance | Theme configuration |

## 5. Application Development Methodology

The application was developed incrementally through multiple implementation phases.

Each phase focused on a specific functional area before being integrated into the complete application.

### Development Phases

| Phase | Development Area |
|---:|---|
| 1 | Project initialization and environment setup |
| 2 | Dataset exploration and preprocessing |
| 3 | Model training, comparison, and evaluation |
| 4 | Dashboard and individual prediction interface |
| 5 | Database integration and persistent prediction storage |
| 6 | What-If Prediction Simulator |
| 7 | Batch Prediction System and associated history improvements |
| 8 | Personalized PDF Report Generation |
| 9 | Interactive Model Analytics |

Following the primary development phases, additional collaborative improvements were implemented in:

- Dataset validation.
- Machine learning evaluation.
- Exploratory data analysis.
- Dashboard visualizations.
- Batch file processing.
- Batch prediction reliability.
- Automated testing.
- Technical documentation.

This incremental development approach allowed individual features to be tested before complete system integration.

## 6. Application Source Organization

The application separates its user interfaces from reusable processing functionality.

### Application-Related Source Structure

```text
UODA-DiaML/
│
├── app.py
│
├── assets/
│   └── logo.png
│
├── components/
│   ├── analytics.py
│   ├── batch_actions.py
│   ├── batch_exports.py
│   ├── batch_files.py
│   ├── batch_results.py
│   ├── batch_validation.py
│   ├── charts.py
│   ├── report_generator.py
│   ├── theme.py
│   └── validation.py
│
├── database/
│   ├── connection.py
│   └── repository.py
│
├── ml/
│   ├── batch_predict.py
│   ├── evaluate_models.py
│   ├── predict.py
│   ├── preprocessing.py
│   └── train_models.py
│
├── pages/
│   ├── dashboard.py
│   ├── prediction.py
│   ├── what_if.py
│   ├── batch_prediction.py
│   ├── history.py
│   └── model_analytics.py
│
└── .streamlit/
    └── config.toml
```

The complete project directory structure is documented in [System Architecture](system_architecture.md).

## 7. Application Entry Point

The main application entry point is:

```text
app.py
```

This file initializes the application and provides the shared navigation interface.

### Primary Responsibilities

- Configure the application title.
- Configure the application icon.
- Enable wide page layouts.
- Initialize the sidebar.
- Resolve application asset paths.
- Display the project logo.
- Register application pages.
- Create custom sidebar navigation.
- Display the educational-use disclaimer.
- Execute the selected application page.

### Application Configuration

```python
st.set_page_config(
    page_title="UODA DiaML",
    page_icon="🩺",
    layout="wide",
    initial_sidebar_state="expanded"
)
```

The wide layout provides sufficient space for prediction forms, analytical charts, comparison panels, and data tables.

The expanded sidebar makes application navigation immediately accessible when the application is opened.

## 8. Multipage Application Development

The application uses Streamlit's multipage navigation functionality.

Each major feature is implemented within a dedicated Python source file.

### Registered Application Pages

| Page | Source File | Navigation Icon |
|---|---|---|
| Dashboard | `pages/dashboard.py` | Dashboard |
| Diabetes Prediction | `pages/prediction.py` | Monitor Heart |
| What-If Simulator | `pages/what_if.py` | Tune |
| Batch Prediction | `pages/batch_prediction.py` | Upload File |
| Prediction History | `pages/history.py` | History |
| Model Analytics | `pages/model_analytics.py` | Analytics |

### Page Registration

Application pages are registered using `st.Page()`.

For example:

```python
dashboard = st.Page(
    "pages/dashboard.py",
    title="Dashboard",
    icon=":material/dashboard:",
    default=True
)
```

The Dashboard is configured as the default application page.

### Navigation Initialization

The registered pages are passed to `st.navigation()`.

```python
pg = st.navigation(
    [
        dashboard,
        prediction,
        what_if,
        batch_prediction,
        history,
        model_analytics
    ],
    position="hidden"
)
```

The default navigation interface is hidden to allow a customized sidebar layout.

The selected page is executed using:

```python
pg.run()
```

### Benefits of Multipage Development

- Clear separation of application features.
- Improved source code organization.
- Reduced complexity in the main application file.
- Easier feature maintenance.
- Independent page development.
- Improved collaborative development.

## 9. Sidebar Development

The sidebar provides the primary application navigation interface.

The navigation links are implemented using `st.page_link()`.

For example:

```python
with st.sidebar:
    st.page_link(
        dashboard,
        label="Dashboard",
        icon=":material/dashboard:"
    )
```

### Sidebar Navigation Order

1. Dashboard
2. Diabetes Prediction
3. What-If Simulator
4. Batch Prediction
5. Prediction History
6. Model Analytics

The navigation order follows the general application workflow, beginning with dataset exploration and progressing through prediction, simulation, batch processing, saved records, and model evaluation.

### Sidebar Design Objectives

- Maintain clear navigation labels.
- Use recognizable navigation icons.
- Avoid unnecessary navigation elements.
- Maintain consistent spacing.
- Support expanded and collapsed sidebar states.
- Preserve application branding.
- Display the educational-use disclaimer.

## 10. Application Branding

Application branding is maintained through a dedicated logo asset.

```text
assets/logo.png
```

The logo path is resolved relative to the application entry point.

```python
BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "logo.png"
```

The application checks whether the logo exists before displaying it.

```python
if LOGO_PATH.exists():
    st.logo(
        image=str(LOGO_PATH),
        icon_image=str(LOGO_PATH),
        size="large"
    )
```

The same logo is used for the primary and compact logo representations.

This supports consistent branding across sidebar states.

### Branding Principles

- Consistent application identity.
- Minimal visual clutter.
- Compatibility with light and dark themes.
- Consistent teal accent colors.
- Clear presentation of the project name.
- Professional educational application appearance.

## 11. User Interface and User Experience Development

The application interface was refined throughout development to improve usability and visual consistency.

The design approach prioritizes clarity and simplicity over unnecessary decorative complexity.

### Interface Design Principles

- Consistent horizontal padding.
- Balanced spacing between interface elements.
- Clear visual hierarchy.
- Readable headings and descriptions.
- Consistent summary cards.
- Appropriate chart placement.
- Minimal unnecessary interface elements.
- Clear separation between inputs and results.
- Accessible navigation.
- Consistent terminology.
- Clear feedback after user actions.

### Interface Components

| Component | Purpose |
|---|---|
| Summary Cards | Present important statistics |
| Bordered Containers | Organize related functionality |
| Columns | Arrange related information horizontally |
| Forms | Collect prediction measurements |
| Sliders | Modify simulation measurements |
| Segmented Controls | Switch between related analytical views |
| Expanders | Display optional or detailed information |
| Data Tables | Present structured records |
| Charts | Visualize analytical and prediction information |
| Buttons | Trigger application actions |
| Download Buttons | Provide generated reports and exports |
| Status Messages | Communicate processing outcomes |

### Interface Refinement

The application underwent multiple interface refinement stages.

These refinements included:

- Improving card layouts.
- Maintaining consistent left and right spacing.
- Improving the balance between prediction details and results.
- Removing unnecessary default input values.
- Simplifying navigation and filtering controls.
- Reducing visual clutter.
- Improving the presentation of prediction history.
- Refining analytical chart layouts.
- Improving report download placement.
- Maintaining consistent styling across pages.

## 12. Theme Development

The application supports both dark and light visual themes.

Theme configuration is maintained in:

```text
.streamlit/config.toml
```

Reusable application styling is maintained in:

```text
components/theme.py
```

The default configured theme is dark.

### Dark Theme

| Property | Color |
|---|---|
| Primary Accent | `#2DD4BF` |
| Main Background | `#0B1220` |
| Secondary Background | `#19283D` |
| Text | `#F1F5F9` |
| Border | `#283B52` |
| Sidebar Background | `#111D30` |

### Light Theme

| Property | Color |
|---|---|
| Primary Accent | `#0D9488` |
| Main Background | `#F6F8FB` |
| Secondary Background | `#FFFFFF` |
| Text | `#14243A` |
| Border | `#E2E8F0` |
| Sidebar Background | `#FFFFFF` |

### Theme Development Objectives

- Maintain readable text.
- Preserve sufficient visual contrast.
- Maintain consistent accent colors.
- Provide clear separation between containers.
- Support analytical chart readability.
- Maintain a consistent appearance across application pages.

Theme configuration remains independent of machine learning prediction logic and database operations.

## 13. Dashboard Development

**Source file:** `pages/dashboard.py`

The Dashboard serves as the default application interface.

It introduces the dataset and provides interactive exploratory data analysis.

### Supporting Modules

| Module | Responsibility |
|---|---|
| `components/analytics.py` | Statistical calculations and dataset summaries |
| `components/charts.py` | Interactive analytical visualizations |
| `components/theme.py` | Shared visual styling |
| `data/diabetes.csv` | Source dataset |

### Dashboard Functional Areas

The Dashboard is organized around two primary functional areas:

- Dataset Overview.
- Dataset Explorer.

### 13.1 Dataset Overview

The Dataset Overview provides a high-level summary of the source dataset.

Displayed information includes:

- Total dataset records.
- Number of input features.
- Positive and negative outcome counts.
- Outcome distribution.
- Dataset completeness.
- Missing measurement information.
- Dataset characteristics.

Summary cards provide immediate access to important dataset statistics.

### 13.2 Dataset Explorer

The Dataset Explorer provides interactive analytical views.

The analytical categories include:

- Distributions.
- Relationships.
- Comparisons.
- Age Groups.
- Multivariable Analysis.

Users can explore selected features and examine relationships between measurements.

Interactive controls allow analytical views to be changed without modifying the original dataset.

### 13.3 Dashboard Improvements

Collaborative development introduced additional improvements to the Dashboard, including:

- Centralized analytical functions.
- Improved dataset validation.
- Detailed feature statistics.
- Class-wise statistical summaries.
- Outlier analysis.
- Record completeness calculations.
- Duplicate record information.
- Improved chart generation.
- Expanded automated testing.

### Dashboard Processing Workflow

```mermaid
flowchart TD
    A[Dashboard Page] --> B[Load Dataset]
    B --> C[Validate Dataset]
    C --> D[Calculate Statistics]
    D --> E[Generate Summary Information]
    D --> F[Generate Analytical Charts]
    E --> G[Dashboard Interface]
    F --> G
    G --> H[Interactive Dataset Exploration]
```

Detailed analytical implementation is documented in [Data Analytics](data_analytics.md).

## 14. Diabetes Prediction Interface Development

**Source file:** `pages/prediction.py`

The Diabetes Prediction page provides an interface for generating individual predictions.

The page integrates measurement collection, input validation, machine learning inference, persistent storage, and personalized report generation.

### Supporting Modules

| Module | Responsibility |
|---|---|
| `components/validation.py` | Measurement validation |
| `ml/predict.py` | Machine learning inference |
| `database/repository.py` | Prediction persistence |
| `components/report_generator.py` | Personalized PDF generation |
| `components/theme.py` | Interface styling |

### 14.1 Measurement Collection

The prediction form collects eight health-related measurements.

| Measurement | Input Type | Unit or Representation |
|---|---|---|
| Pregnancies | Integer | Number of pregnancies |
| Glucose | Integer | mg/dL |
| Blood Pressure | Integer | mmHg |
| Skin Thickness | Integer | mm |
| Insulin | Integer | µU/mL |
| BMI | Decimal | kg/m² |
| Diabetes Pedigree Function | Decimal | Numerical hereditary indicator |
| Age | Integer | Years |

The input fields are initially empty.

Removing predefined measurement values reduces the possibility of users unintentionally submitting example values as their intended measurements.

### 14.2 Input Form Design

The prediction form is designed to provide:

- Clear measurement labels.
- Appropriate numeric input types.
- Consistent measurement ordering.
- Readable measurement units.
- Organized input spacing.
- Validation feedback.
- An explicit prediction submission action.

### 14.3 Input Validation Integration

Before inference, the submitted measurements are passed to the validation component.

The validation process checks:

- Required measurements.
- Numeric values.
- Supported measurement ranges.
- Integer requirements.
- Missing or invalid values.
- Unexpected measurement fields.
- Unusual measurement values.

Validation errors prevent prediction generation.

Warnings provide additional information about accepted but unusual measurements.

### 14.4 Prediction Generation

After successful validation, the prepared measurements are passed to the trained machine learning pipeline.

The inference process returns:

- Predicted classification.
- Positive-class probability.
- Classification threshold.
- Model information.

The application uses the saved Random Forest pipeline rather than training a model during prediction submission.

### 14.5 Prediction Result Presentation

Prediction results are presented through a dedicated result interface.

The result presentation includes:

- Predicted classification.
- Model probability.
- Visual probability indicator.
- Classification threshold.
- Model information.
- Measurement details.
- Prediction interpretation.
- Database-saving status.

The result layout was refined to maintain balanced presentation between the details and result sections.

### 14.6 Prediction Persistence

Successful individual predictions are automatically submitted to the database repository for storage.

When persistence succeeds, the application displays a confirmation containing the saved prediction identifier.

The confirmation is presented within the prediction results area.

Database persistence is handled separately from model inference.

### 14.7 Individual Report Integration

The prediction page provides access to personalized PDF report generation.

The report contains relevant prediction information, measurement details, model metadata, and educational disclaimers.

Downloading a report should not require retraining the model or inserting an additional prediction record.

### Individual Prediction Workflow

```mermaid
flowchart TD
    A[Enter Measurements] --> B[Submit Prediction]
    B --> C[Validate Input]
    C --> D{Valid Input?}
    D -->|No| E[Display Errors]
    D -->|Yes| F[Generate Prediction]
    F --> G[Display Results]
    F --> H[Save Prediction]
    H --> I[Display Save Status]
    G --> J[Generate PDF Report]
    J --> K[Download Report]
```

## 15. Measurement Validation Development

**Source file:** `components/validation.py`

The individual validation component centralizes measurement rules used by prediction-related features.

### Application Validation Ranges

| Measurement | Minimum | Maximum |
|---|---:|---:|
| Pregnancies | 0 | 20 |
| Glucose | 1 | 600 |
| Blood Pressure | 1 | 200 |
| Skin Thickness | 1 | 150 |
| Insulin | 1 | 1500 |
| BMI | 5 | 100 |
| Diabetes Pedigree Function | 0 | 5 |
| Age | 21 | 120 |

These ranges represent application-level input acceptance rules.

They are not clinically validated diagnostic ranges.

### Validation Functions

| Function | Responsibility |
|---|---|
| `validate_prediction_input()` | Validate individual measurement data |
| `prepare_prediction_dataframe()` | Prepare validated measurements as structured model input |
| `get_feature_rules()` | Provide configured measurement validation rules |

### Validation Result Structure

The validation component maintains information about:

- Overall validation status.
- Cleaned measurement values.
- Validation errors.
- Measurement warnings.

This structured approach allows application pages to present specific feedback rather than relying on a single generic error message.

### Errors and Warnings

| Category | Meaning | Application Behavior |
|---|---|---|
| Error | Input violates a required validation rule | Prediction is prevented |
| Warning | Input is accepted but considered unusual | Prediction may continue with additional feedback |

Centralized validation improves consistency across individual predictions, simulation workflows, and batch processing.

## 16. Machine Learning Integration

The application integrates a previously trained Random Forest classification pipeline.

### Runtime Artifacts

```text
models/
├── random_forest_pipeline.joblib
└── model_config.joblib
```

The trained pipeline contains the preprocessing and classification operations required for inference.

The model configuration maintains metadata used to prepare inputs and interpret outputs.

### Prediction Module

```text
ml/predict.py
```

### Main Prediction Functions

| Function | Responsibility |
|---|---|
| `load_prediction_model()` | Load the trained model and configuration |
| `prepare_input()` | Prepare measurement data in the expected feature order |
| `predict_diabetes()` | Generate probability and classification results |

### Model Integration Principles

- Use the same trained model across prediction workflows.
- Maintain consistent feature ordering.
- Apply the configured classification threshold.
- Preserve preprocessing consistency.
- Avoid unnecessary model retraining.
- Validate inputs before inference.
- Present model outputs using consistent terminology.

### Classification Threshold

The configured classification threshold is:

```text
0.40
```

The application interprets the positive-class probability using the following decision rule:

```text
Probability >= 0.40 → Positive Classification

Probability < 0.40 → Negative Classification
```

The classification threshold is part of the machine learning model's decision process.

It must not be interpreted as a clinical diagnostic threshold.

Detailed model development information is provided in [Machine Learning Pipeline](ml_pipeline.md).

## 17. What-If Simulator Interface Development

**Source file:** `pages/what_if.py`

The What-If Simulator is one of the project's original application features.

It allows users to investigate how changes in input measurements affect the trained model's prediction.

### Interface Features

- Manual baseline measurement entry.
- Saved prediction baseline selection.
- Interactive measurement sliders.
- Original prediction presentation.
- Simulated prediction presentation.
- Probability comparison.
- Measurement comparison.
- Modified measurement indicators.
- Simulation reset functionality.
- Personalized simulation report generation.

### Baseline Sources

| Source | Description |
|---|---|
| Manual Measurements | Establish a baseline using newly entered measurements |
| Saved Prediction | Establish a baseline using a previously stored prediction record |

### Interactive Development Approach

The original measurements are maintained independently from the modified simulation measurements.

Streamlit session state preserves the active baseline and simulation controls across application reruns.

Changes to simulation controls generate updated model predictions.

The interface compares the original and simulated prediction results without modifying the original saved record.

Simulation results are not automatically inserted into prediction history.

### Simulator Design Objectives

- Preserve the original prediction baseline.
- Make measurement modification intuitive.
- Present probability changes clearly.
- Avoid unnecessary database operations.
- Support resetting modified measurements.
- Maintain consistent validation rules.
- Provide understandable comparison reports.

The simulator demonstrates model sensitivity to modified inputs rather than proving causal medical relationships.

Detailed implementation is documented in [What-If Simulator](what_if_simulator.md).

## 18. Batch Prediction Interface Development

**Source file:** `pages/batch_prediction.py`

The Batch Prediction page extends individual prediction functionality to multiple uploaded records.

The interface separates file upload, validation, prediction processing, result presentation, persistence, and exporting.

### Supporting Modules

| Module | Responsibility |
|---|---|
| `components/batch_files.py` | File templates and uploaded file processing |
| `components/batch_validation.py` | Batch input validation |
| `ml/batch_predict.py` | Batch inference |
| `components/batch_results.py` | Result presentation |
| `components/batch_actions.py` | Save and export coordination |
| `components/batch_exports.py` | CSV and Excel generation |
| `components/report_generator.py` | Batch PDF generation |
| `database/repository.py` | Persistent batch storage |

### 18.1 File Upload Interface

The application accepts:

- CSV files.
- Excel `.xlsx` files.

Downloadable templates help users prepare files with the expected measurement columns.

The interface presents uploaded file information and validation feedback before prediction processing.

### 18.2 Smart Validation Interface

The batch validation interface distinguishes between:

- Accepted records.
- Excluded records.
- Records containing warnings.
- File-level validation problems.

Users can review validation results before processing accepted records.

Invalid records do not necessarily prevent valid records from being processed.

### 18.3 Batch Result Presentation

Batch prediction results are presented through:

- Summary statistics.
- Classification distribution charts.
- Probability distribution charts.
- Measurement analysis.
- Searchable prediction records.
- Classification filters.
- Validation filters.
- Sorting controls.
- Selected record details.

### 18.4 Batch Persistence Interface

Batch predictions are not automatically saved.

The user must explicitly select the batch-saving action.

This allows results to be reviewed before persistent database insertion.

### 18.5 Batch Export Interface

The application supports downloading batch results in:

- CSV format.
- Excel format.
- PDF format.

Exported information is generated from the current batch results and available validation details.

### 18.6 Collaborative Batch Improvements

Additional development improvements included:

- Stronger uploaded file validation.
- Improved CSV parsing.
- Excel archive validation safeguards.
- More reliable row-number preservation.
- Improved measurement validation.
- Model configuration validation.
- Probability matrix validation.
- Expanded automated testing.

Detailed implementation is documented in [Batch Prediction](batch_prediction.md).

## 19. Prediction History Interface Development

**Source file:** `pages/history.py`

The Prediction History page provides access to previously saved prediction records.

The interface retrieves persistent information through the database repository.

### History Views

| View | Purpose |
|---|---|
| All Records | Display saved individual and batch prediction records |
| Individual Predictions | Display records originating from individual predictions |
| Saved Batches | Display grouped batch prediction information |

The interface uses a segmented control to switch between these views.

### 19.1 History Summary Cards

The history interface presents summary information such as:

- Total prediction records.
- Positive predictions.
- Negative predictions.
- Individual predictions.
- Batch prediction records.
- Saved batches.

The summary cards provide a high-level overview of stored prediction activity.

### 19.2 Search and Filtering

The history interface supports filtering according to the active view.

Available filtering capabilities include:

- Prediction identifier search.
- Classification filtering.
- Prediction source filtering.
- Date range filtering.
- Batch identifier search.
- Sorting controls.

Reset functionality allows users to restore the relevant default filters.

### 19.3 Pagination

Prediction records are displayed using pagination.

The standard history record presentation uses ten records per page.

Pagination improves usability when the number of stored predictions increases.

### 19.4 Record Selection

The history interface supports selecting records directly from the displayed data table.

Selected records provide access to:

- Prediction identifier.
- Classification.
- Probability.
- Threshold.
- Input measurements.
- Model metadata.
- Prediction source.
- Batch information where applicable.

Exact prediction identifier searches can provide direct access to the corresponding record details.

### 19.5 Saved Batch Presentation

Saved batch records are grouped using their associated batch identifiers.

The interface provides:

- Batch summary information.
- Total prediction counts.
- Classification distribution.
- Average probability.
- Individual batch records.
- Original file row information.

### 19.6 History Report Integration

The history interface supports generating reports using stored prediction information.

Report generation uses the retrieved database records rather than generating new predictions for those records.

### History Interface Improvements

The interface was refined to:

- Reduce unnecessary controls.
- Improve search accessibility.
- Improve summary card organization.
- Maintain consistent spacing.
- Simplify record selection.
- Improve saved batch navigation.
- Reduce stale selection behavior.
- Maintain clear separation between individual and batch records.

Detailed database implementation is documented in [Database Integration](database_integration.md).

## 20. Model Analytics Interface Development

**Source file:** `pages/model_analytics.py`

The Model Analytics page presents the performance of the selected machine learning model.

Unlike the Dashboard, which focuses on dataset characteristics, this page focuses on classification performance and model evaluation.

### Model Performance Metrics

| Metric | Recorded Test Result |
|---|---:|
| Accuracy | 72.73% |
| Precision | 57.32% |
| Recall | 87.04% |
| F1 Score | 69.12% |
| ROC-AUC | 82.20% |

These values represent recorded evaluation results for the selected Random Forest model.

### Confusion Matrix

| Actual Classification | Predicted Negative | Predicted Positive |
|---|---:|---:|
| Negative | 65 | 35 |
| Positive | 7 | 47 |

### Prediction Outcome Categories

| Category | Count |
|---|---:|
| True Positive | 47 |
| True Negative | 65 |
| False Positive | 35 |
| False Negative | 7 |

### Interface Development Objectives

- Present model performance clearly.
- Explain classification outcome categories.
- Display the confusion matrix.
- Present prediction outcome breakdowns.
- Support interpretation of evaluation metrics.
- Maintain consistent analytical styling.
- Communicate model limitations.

The confusion matrix and prediction breakdown are presented as related analytical sections.

Model performance results must be interpreted within the limitations of the dataset and evaluation methodology.

They do not establish clinical suitability.

## 21. Reusable Visualization Development

**Source file:** `components/charts.py`

Visualization functionality is organized into reusable chart-generation components.

The application uses interactive visualizations to present dataset characteristics, prediction information, and analytical comparisons.

### Visualization Categories

| Visualization | Purpose |
|---|---|
| Bar Chart | Compare numerical categories |
| Histogram | Display numerical distributions |
| Box Plot | Examine spread and potential outliers |
| Violin Plot | Examine distribution characteristics |
| Scatter Plot | Explore relationships between measurements |
| Correlation Heatmap | Present numerical feature relationships |
| Donut Chart | Present classification proportions |
| Probability Indicator | Display model probability |
| Confusion Matrix | Present classification performance |
| Comparison Chart | Compare original and simulated results |

Visualization development uses Plotly and other scientific visualization libraries according to the relevant workflow.

### Visualization Design Principles

- Clear chart titles.
- Readable axis labels.
- Appropriate measurement units.
- Consistent classification terminology.
- Theme-compatible presentation.
- Appropriate legends.
- Meaningful interactive controls.
- Minimal unnecessary visual elements.

Reusable chart components reduce duplicated visualization logic and improve maintainability.

## 22. Database Integration within the Application

The application uses a dedicated database access layer to communicate with PostgreSQL.

### Database Modules

```text
database/
├── connection.py
└── repository.py
```

Application pages use repository functions rather than independently implementing database connection configuration.

### Database Integration by Feature

| Application Feature | Database Interaction |
|---|---|
| Dashboard | Uses the source dataset rather than prediction history |
| Diabetes Prediction | Saves successful individual predictions |
| What-If Simulator | Retrieves saved predictions when selected as baselines |
| Batch Prediction | Saves accepted predictions after explicit confirmation |
| Prediction History | Retrieves and organizes persistent records |
| Model Analytics | Presents model evaluation information |

### Repository Integration

Important repository functions include:

| Function | Application Responsibility |
|---|---|
| `save_prediction()` | Save an individual prediction |
| `save_batch_predictions()` | Save a group of batch predictions |
| `get_all_predictions()` | Retrieve matching prediction records |
| `get_prediction_by_id()` | Retrieve a specific prediction |
| `get_prediction_count()` | Count matching prediction records |
| `get_batch_predictions()` | Retrieve records associated with a batch |
| `get_available_batches()` | Retrieve grouped batch information |

Centralized database access allows application pages to focus on user interaction and result presentation.

## 23. Report Generation Integration

The Personalized Prediction Report Generator is one of the project's original features.

PDF generation is centralized in:

```text
components/report_generator.py
```

The application integrates report generation into multiple prediction workflows.

### Report Integration Points

| Application Page | Available Report Functionality |
|---|---|
| Diabetes Prediction | Individual prediction report |
| What-If Simulator | Original and simulated prediction comparison report |
| Batch Prediction | Batch prediction report |
| Prediction History | Saved prediction and history reporting |

### Report Generation Responsibilities

- Collect relevant prediction information.
- Prepare report metadata.
- Validate report inputs.
- Generate structured report sections.
- Include measurement tables.
- Include relevant visual indicators.
- Include model information.
- Include educational disclaimers.
- Provide downloadable PDF content.

The reporting component is maintained independently of application page layouts.

This allows report styling and formatting to be updated centrally.

Detailed implementation is documented in [Report Generation](report_generation.md).

## 24. Streamlit Execution Lifecycle

Streamlit uses a rerun-based application execution model.

Interactions with application widgets may cause application code to execute again.

This behavior is important when developing interactive machine learning applications.

### General Execution Workflow

```mermaid
flowchart TD
    A[User Opens Application] --> B[Initialize Application]
    B --> C[Render Selected Page]
    C --> D[User Interaction]
    D --> E[Streamlit Rerun]
    E --> F[Read Current Widget and Session State]
    F --> G[Execute Relevant Application Logic]
    G --> H[Update Interface]
    H --> D
```

Application development must account for repeated execution to avoid unintended operations.

Examples include:

- Repeated model loading.
- Unnecessary database insertion.
- Loss of simulation state.
- Loss of selected records.
- Repeated report generation.
- Unexpected filter resets.

Session state, caching, and explicit action controls are used to manage these concerns.

## 25. Session State Development

Streamlit session state preserves information across application reruns.

The application uses session state for temporary workflow information that does not require permanent database storage.

### Session State Responsibilities

| Feature | Stored Information |
|---|---|
| Individual Prediction | Current prediction and report-related state |
| What-If Simulator | Baseline measurements and modified values |
| Batch Prediction | Uploaded file information and validation results |
| Batch Results | Generated predictions and saving status |
| Prediction History | Filters, pagination, and selected records |

### What-If Session State

Important simulation state identifiers include:

```text
what_if_baseline
what_if_source
what_if_slider_<feature>
```

The baseline remains available while simulation controls are modified.

### Batch Session State

Important batch workflow state identifiers include:

```text
diaml_batch_file_signature
diaml_batch_filename
diaml_batch_dataframe
diaml_batch_validation
diaml_batch_confirmed
diaml_batch_results
diaml_batch_saved_id
diaml_batch_pending_id
diaml_batch_save_result
diaml_batch_save_error
```

These state values support the staged batch prediction workflow.

### State Reset Behavior

State reset operations are important when:

- A new file is uploaded.
- A new simulation baseline is selected.
- Simulation measurements are reset.
- History filters are changed.
- A new prediction replaces an earlier result.

State management helps prevent outdated results from being presented as current results.

Session state is not a replacement for persistent database storage.

## 26. Widget Callback Development

Widget callbacks allow application logic to execute in response to specific user interactions.

Callbacks are particularly important when updating widget-related session state.

### Simulator Reset Behavior

The What-If Simulator uses reset functionality to restore modified measurement values to their original baseline values.

Updating widget-associated state after the corresponding widgets have already been instantiated can produce Streamlit state-management errors.

The reset behavior was refined to perform the required state updates through an appropriate callback before widget rendering.

### Callback Benefits

- Predictable state transitions.
- Improved reset functionality.
- Reduced widget state conflicts.
- Consistent baseline management.
- Improved interactive reliability.

Similar state-management principles support filter resets and selection changes in other application workflows.

## 27. Application Caching

Caching is used in selected workflows to reduce repeated processing.

### Resource Caching

Streamlit resource caching can preserve reusable resources such as loaded machine learning models.

The What-If Simulator uses cached model loading to avoid repeatedly deserializing the same trained pipeline during interactive simulation.

### Data Caching

Selected export-generation operations use data caching to reduce unnecessary repeated file preparation.

### Caching Benefits

- Reduced repeated model loading.
- Improved interaction responsiveness.
- Reduced repeated export processing.
- Improved resource utilization.

### Caching Considerations

Cached results must correspond to the correct input data and configuration.

Caching user-generated prediction information requires particular care because Streamlit caches may be shared across sessions.

Sensitive patient information must not be submitted to the public educational application.

Further session-specific caching improvements may be considered in future development.

## 28. File Upload and Download Development

The application supports file-based interactions through the batch prediction and reporting workflows.

### File Upload

Batch prediction uses an upload interface for supported CSV and Excel files.

Uploaded files are passed to dedicated file-processing and validation components.

The upload interface does not directly perform all parsing and inference operations.

### Download Functionality

The application provides downloadable:

- CSV input templates.
- Excel input templates.
- CSV prediction results.
- Excel prediction workbooks.
- Personalized PDF reports.

### File Handling Principles

- Validate supported file extensions.
- Reject invalid or empty files.
- Apply file size restrictions.
- Validate required column structures.
- Preserve relevant source row information.
- Generate descriptive download filenames.
- Maintain consistent export formatting.
- Avoid unnecessary duplicate database operations.

File processing and export generation remain separated from application interface code.

## 29. Application Feedback and Error Handling

Application feedback communicates processing outcomes to users.

The interface provides feedback for:

- Successful predictions.
- Invalid measurement inputs.
- Unusual measurement warnings.
- Uploaded file problems.
- Batch validation outcomes.
- Successful database saves.
- Database connection failures.
- Report generation failures.
- Missing or unavailable prediction records.

### Feedback Categories

| Category | Purpose |
|---|---|
| Success | Confirm completed operations |
| Information | Explain application behavior |
| Warning | Communicate non-blocking concerns |
| Error | Communicate failed or invalid operations |
| Empty State | Explain unavailable or not-yet-generated results |

### Error Handling Principles

- Provide understandable messages.
- Identify invalid inputs where possible.
- Prevent invalid records from reaching inference.
- Avoid unnecessary exposure of internal errors.
- Avoid exposing database credentials.
- Preserve usable application functionality where possible.
- Distinguish prediction failures from persistence failures.
- Provide clear feedback when reports cannot be generated.

Application-level error handling improves usability but does not replace comprehensive security and reliability testing.

## 30. Educational Disclaimer Development

The application includes an educational-use disclaimer within its shared sidebar.

The disclaimer is implemented in `app.py` using HTML and CSS styling.

The displayed disclaimer states:

> UODA DiaML is an educational project and is not a medical diagnostic tool. Predictions must not be used for clinical decisions.

### Disclaimer Responsibilities

- Communicate the intended educational purpose.
- Prevent confusion between model predictions and medical diagnoses.
- Communicate limitations of machine learning outputs.
- Maintain responsible presentation of health-related predictions.

Educational disclaimers are also incorporated into relevant application workflows and generated reports.

## 31. Application Security Considerations

The application includes basic safeguards appropriate to its educational purpose.

### Implemented Safeguards

- External database credential configuration.
- Exclusion of local secrets from version control.
- Restricted application database permissions.
- Centralized database access.
- Parameterized database operations.
- Individual measurement validation.
- Batch file validation.
- File processing restrictions.
- Selected spreadsheet export protections.
- Trusted local machine learning artifacts.

### Current Security Limitations

The application does not implement:

- User authentication.
- Per-user prediction ownership.
- User-specific record isolation.
- Clinical access management.
- Comprehensive security auditing.
- Healthcare regulatory compliance certification.

The application is intended for educational demonstration using synthetic or non-sensitive example measurements.

Real patient information and personally identifiable health records must not be entered into the public application.

Because prediction history is shared, users may be able to access records created by other application users.

## 32. Performance Optimization

Application development includes several decisions intended to improve responsiveness.

### Optimization Strategies

| Strategy | Purpose |
|---|---|
| Saved Model Artifacts | Avoid model retraining during inference |
| Cached Model Loading | Reduce repeated model initialization |
| Batch Inference | Process multiple accepted records efficiently |
| Centralized Validation | Reject invalid inputs before inference |
| History Pagination | Limit simultaneously displayed records |
| Database Filtering | Retrieve relevant prediction records |
| Reusable Charts | Maintain consistent visualization functionality |
| Explicit Save Actions | Prevent unnecessary batch database insertion |
| File Processing Limits | Restrict excessive upload workloads |

The application is designed for educational and moderate interactive workloads.

Large reports, large batches, and concurrent application usage may require additional performance optimization.

## 33. Cross-Platform Development

The project was developed and tested across Linux and Windows development environments.

### Cross-Platform Considerations

- Relative resource paths.
- Dedicated Python environments.
- Portable dependency specifications.
- Compatible model serialization libraries.
- Consistent project directory structure.
- Platform-independent application source code.

### Dependency Compatibility Improvements

The dependency specification was refined during collaborative development.

Machine-specific package references were removed from the dependency list to improve installation portability.

### Recorded Environment Challenges

Development testing encountered environment-specific issues involving:

- Python environment activation.
- Windows application control restrictions.
- Native numerical library loading.
- PostgreSQL driver dependencies.
- Local database configuration.

These issues demonstrate the importance of consistent environment setup and platform-specific dependency verification.

Successful local execution does not guarantee compatibility with every operating system or hosting environment.

## 34. Collaborative Development Workflow

The project was developed using Git and GitHub.

Git branches allowed team members to implement improvements independently before integrating them into the main application.

### Development Workflow

```mermaid
flowchart TD
    A[Main Repository] --> B[Development Branch]
    B --> C[Implement Improvements]
    C --> D[Run Automated Tests]
    D --> E[Commit Changes]
    E --> F[Push Branch]
    F --> G[Create Pull Request]
    G --> H[Merge into Main]
    H --> I[Local Synchronization]
    I --> J[Integrated Application Verification]
```

### Collaborative Branches

| Branch | Development Area |
|---|---|
| `main` | Primary integrated application |
| `rafid/ml-development` | Machine learning improvements and testing |
| `raquib/analytics-development` | Analytics, batch processing, testing, and documentation |

### Integrated Pull Requests

| Pull Request | Contribution Area |
|---|---|
| Pull Request #1 | Machine learning pipeline, preprocessing, evaluation, dependency compatibility, and documentation |
| Pull Request #2 | Data analytics, dashboard improvements, batch processing, testing, and documentation |

Both contribution branches were integrated into the main project repository.

The integrated application was subsequently synchronized with the primary development environment.

## 35. Team Contributions

UODA DiaML was developed collaboratively by three members of Group 6.

### 35.1 Mustabshera Binte Junayed

Primary contribution areas:

- Project planning and system architecture.
- Machine learning pipeline development and integration.
- Model selection and application inference integration.
- Streamlit application development.
- Multipage navigation.
- Application branding.
- UI and UX design.
- Light and dark theme implementation.
- Individual Diabetes Prediction interface.
- What-If Prediction Simulator.
- Database integration.
- Prediction History interface.
- Personalized PDF Report Generator.
- Integration of application modules.
- Final application verification.
- Deployment preparation.
- Technical documentation.

### 35.2 Mehedi Hasan Rafid

Primary contribution areas:

- Dataset preprocessing.
- Dataset validation improvements.
- Feature preparation.
- Machine learning model development.
- Classification model comparison.
- Model evaluation.
- Performance metric implementation.
- Machine learning automated testing.
- Cross-platform dependency improvements.
- Machine learning technical documentation.

### 35.3 M Raquib Rahman

Primary contribution areas:

- Exploratory data analysis.
- Statistical calculation improvements.
- Dashboard analytics.
- Interactive visualization development.
- Dataset exploration.
- Batch file processing.
- Batch measurement validation.
- Batch prediction reliability.
- Automated analytics testing.
- Automated batch processing testing.
- Technical documentation.
- Testing result documentation.

The listed responsibilities represent primary contribution areas.

Application development and integration involved collaboration across multiple project components.

## 36. Recorded Collaborative Contributions

The collaborative development process included several dedicated improvement commits.

### Machine Learning Contributions

| Commit | Description |
|---|---|
| `b8e54f5` | Fix cross-platform dependency compatibility |
| `0019f92` | Improve dataset validation and add preprocessing tests |
| `3550a89` | Extend model evaluation metrics and add performance tests |
| `0a5db38` | Document ML pipeline, model evaluation and limitations |

These contributions were integrated through Pull Request #1.

### Analytics and Batch Processing Contributions

| Commit | Description |
|---|---|
| `ecacdf5` | Enhance exploratory data analysis, dashboard visualizations and automated testing |
| `60c5d61` | Enhance batch prediction reliability, file processing, input validation and automated testing |
| `9c23df1` | Document data analytics, batch prediction and software testing |

These contributions were integrated through Pull Request #2.

The GitHub commit history provides the detailed record of source code changes and individual commit authorship.

## 37. Application Testing and Verification

Application development was supported by automated and manual testing.

### Automated Testing

The automated test suite covers:

- Dataset preprocessing.
- Machine learning pipeline functionality.
- Individual prediction functionality.
- Model evaluation.
- Statistical calculations.
- Chart generation.
- Batch input validation.
- Batch file processing.
- Batch prediction inference.
- Individual report generation.
- Report preview generation.

### Test Execution

```bash
python -m pytest tests/ -q
```

### Recorded Regression Results

| Result | Count |
|---|---:|
| Passed Tests | 365 |
| Passed Subtests | 16 |
| Failed Tests | 0 |

These results represent the recorded regression test baseline following collaborative development.

### Manual Application Verification

Manual verification included:

| Application Area | Verification Scope |
|---|---|
| Navigation | Access to all six application pages |
| Dashboard | Dataset summaries and analytical views |
| Diabetes Prediction | Valid and invalid measurement workflows |
| What-If Simulator | Manual and saved prediction baselines |
| Batch Prediction | File upload, validation, prediction, and saving |
| Prediction History | Record retrieval, filtering, and selection |
| Model Analytics | Performance metrics and visualizations |
| PDF Reports | Report generation and downloading |
| CSV and Excel Exports | Batch result downloading |
| Database Integration | Prediction persistence and retrieval |
| Themes | Light and dark interface presentation |

Final local functional verification was completed following the integration of collaborative development contributions.

Detailed testing information is maintained in [Software Testing Report](testing_report.md).

## 38. Development Challenges and Solutions

Several technical and interface-related challenges were addressed during development.

| Challenge | Implemented Approach |
|---|---|
| Large application source complexity | Separate application pages and reusable modules |
| Inconsistent interface spacing | Refine layouts and shared styling |
| Unnecessary default measurement values | Initialize prediction inputs without predefined values |
| Repeated model loading | Use saved artifacts and selected resource caching |
| Loss of interactive simulation state | Maintain baseline and control values through session state |
| Widget reset conflicts | Use appropriate state-reset callbacks |
| Temporary prediction storage | Integrate hosted PostgreSQL persistence |
| Duplicate batch-saving attempts | Use batch identifiers and duplicate-prevention logic |
| Invalid uploaded records | Implement smart batch validation |
| Inconsistent report formatting | Centralize PDF generation |
| Large prediction history tables | Implement filtering and pagination |
| Platform-specific dependency references | Maintain portable dependency specifications |
| Inconsistent analytical calculations | Centralize reusable analytics functions |
| Limited regression coverage | Expand automated testing across modules |

These improvements contributed to the final integrated application.

## 39. Application Development Limitations

The current application has several limitations.

### Interface Limitations

- No separate frontend framework is implemented.
- No dedicated native mobile application is implemented.
- Complex analytical views may be less convenient on smaller displays.

### Functional Limitations

- The application does not provide user authentication.
- Prediction records are not isolated by individual user.
- Simulation results are not automatically stored.
- Original excluded batch records are not fully retained in persistent prediction history.

### Operational Limitations

- Database operations require network connectivity.
- Large reports may require additional processing time.
- Production-scale performance has not been comprehensively evaluated.
- Public deployment requires separate environment verification.

### Machine Learning Limitations

- The model depends on a relatively small source dataset.
- Prediction performance may not generalize to other populations.
- Prediction probabilities are not established clinical risk estimates.
- The application does not provide medical diagnoses.

These limitations define the boundaries of the current educational project.

## 40. Future Application Improvements

Potential future improvements include:

- User authentication.
- Role-based access control.
- User-specific prediction history.
- Improved database auditing.
- Additional accessibility improvements.
- Improved small-screen layouts.
- Additional model explainability features.
- Model probability calibration.
- Additional dataset support.
- Advanced application monitoring.
- Automated continuous integration.
- Improved session-specific caching.
- Asynchronous processing for large reports.
- Comprehensive security testing.
- Additional deployment monitoring.

These improvements are outside the current project implementation scope.

## 41. Application Development Status

| Development Area | Status |
|---|---|
| Project Initialization | Completed |
| Application Navigation | Completed |
| Dashboard Development | Completed |
| Individual Prediction | Completed |
| What-If Simulator | Completed |
| Batch Prediction | Completed |
| Database Integration | Completed |
| Prediction History | Completed |
| Report Generation | Completed |
| Model Analytics | Completed |
| Light and Dark Themes | Completed |
| Collaborative Code Integration | Completed |
| Automated Regression Testing | Completed |
| Local Functional Verification | Completed |
| Technical Documentation | In Progress |
| Public Deployment | Pending |
| Deployed Application Verification | Pending |

The application development and local integration stages have been completed.

The remaining project activities concern documentation, deployment, and final submission preparation.

## 42. Related Documentation

| Document | Description |
|---|---|
| [System Architecture](system_architecture.md) | Overall architecture and module relationships |
| [Machine Learning Pipeline](ml_pipeline.md) | Model development and inference |
| [Data Analytics](data_analytics.md) | Statistical calculations and visualizations |
| [Batch Prediction](batch_prediction.md) | Batch processing and validation |
| [What-If Simulator](what_if_simulator.md) | Interactive simulation implementation |
| [Database Integration](database_integration.md) | Database connectivity and persistence |
| [Report Generation](report_generation.md) | Personalized PDF report implementation |
| [Software Testing Report](testing_report.md) | Automated and manual testing |
| [User Guide](user_guide.md) | Application operating instructions |
| [Deployment Guide](deployment_guide.md) | Environment setup and deployment |

## 43. Conclusion

UODA DiaML demonstrates the development of an integrated machine learning web application using Python, Streamlit, Scikit-learn, PostgreSQL, and reusable application components.

The application combines interactive user interfaces with trained model inference, exploratory data analysis, prediction simulation, batch processing, persistent prediction management, and automated report generation.

Incremental development, modular source organization, interface refinement, collaborative improvements, and automated testing contributed to the completed local application.

The project demonstrates practical integration of machine learning and software engineering concepts within an academic development environment.

UODA DiaML is intended exclusively for educational and academic purposes and must not be used as a medical diagnostic system.

---

**Project:** UODA DiaML — Diabetes Prediction & Analytics System

**Institution:** University of Development Alternative

**Department:** Computer Science and Engineering

**Group:** Group 6

**Developed and Documented By:**

- Mustabshera Binte Junayed
- Mehedi Hasan Rafid
- M Raquib Rahman

**Document:** Application Development

**Last Updated:** November 29, 2026
