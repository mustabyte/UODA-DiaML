
# System Architecture — UODA DiaML

## 1. Overview

UODA DiaML — Diabetes Prediction & Analytics System is an educational machine learning application designed to demonstrate diabetes prediction, health-related data analysis, interactive prediction simulation, persistent prediction management, and automated report generation.

The application combines a trained machine learning classification pipeline with an interactive Streamlit interface and a PostgreSQL database hosted through Supabase.

The system follows a modular architecture in which application interfaces, machine learning operations, data analytics, database operations, input validation, and report generation are organized into separate components.

This separation improves maintainability, code readability, testing, scalability, and collaboration among project members.

### Project Information

| Attribute | Description |
|---|---|
| Project Name | UODA DiaML |
| Full Name | Diabetes Prediction & Analytics System |
| Project Type | Machine Learning Web Application |
| Institution | University of Development Alternative |
| Department | Computer Science and Engineering |
| Group | Group 6 |
| Programming Language | Python |
| Application Framework | Streamlit |
| Machine Learning Framework | Scikit-learn |
| Database | PostgreSQL |
| Database Hosting | Supabase |
| Selected Model | Random Forest Classifier |
| Classification Type | Binary Classification |
| Application Purpose | Educational and Academic Demonstration |

## 2. Architectural Objectives

The architecture of UODA DiaML was designed around the following objectives:

- Maintain a clear separation between application interfaces and underlying processing logic.
- Provide consistent machine learning predictions across different application features.
- Support individual and batch prediction workflows.
- Enable interactive exploration of prediction outcomes.
- Maintain persistent prediction records.
- Generate downloadable prediction and analytical reports.
- Provide reusable validation and visualization components.
- Support automated testing of independent system modules.
- Simplify future maintenance and feature extension.
- Maintain a consistent user experience throughout the application.
- Protect database credentials from public source code exposure.

## 3. Architectural Approach

UODA DiaML follows a modular, layered application architecture.

The application is organized into logical layers rather than implementing all functionality within a single Python script.

### Architectural Layers

| Layer | Responsibility |
|---|---|
| Presentation Layer | User interfaces, navigation, forms, charts, and result presentation |
| Application Logic Layer | Workflow coordination, validation, session management, and feature integration |
| Machine Learning Layer | Preprocessing, model training, evaluation, and inference |
| Data Access Layer | Database connections, queries, and persistent prediction management |
| Data Storage Layer | Dataset files, trained model artifacts, and PostgreSQL records |
| Reporting Layer | PDF, CSV, and Excel report generation |
| Testing Layer | Automated verification of system functionality |
| Configuration Layer | Application settings, dependencies, themes, and credentials |

These layers represent logical responsibilities within a single Streamlit application rather than independently deployed microservices.

## 4. High-Level System Architecture

The following diagram illustrates the primary relationships between the system components.

```mermaid
flowchart TD
    U[Application User] --> A[Streamlit Application]

    A --> P[Presentation Layer]
    P --> C[Application Components]

    C --> V[Input Validation]
    C --> AN[Data Analytics]
    C --> R[Report Generation]

    V --> ML[Machine Learning Inference]

    ML --> M[Saved Random Forest Pipeline]
    ML --> MC[Model Configuration]

    AN --> DS[Diabetes Dataset]

    ML --> C

    C --> DB[Database Repository]
    DB --> DC[Database Connection]
    DC --> PG[(Supabase PostgreSQL)]

    C --> EX[CSV and Excel Exports]
    R --> PDF[PDF Reports]

    EX --> U
    PDF --> U
```

The Streamlit application acts as the central interface through which users access the system.

Application pages coordinate reusable components, machine learning functions, and database operations according to the selected workflow.

The trained model is loaded from saved artifacts instead of being retrained whenever a prediction is requested.

## 5. Technology Stack

### 5.1 Application Development

| Technology | Version | Purpose |
|---|---|---|
| Python | 3.11.18 | Primary programming language and development environment |
| Streamlit | 1.67.0 | Interactive web application development |
| HTML | HTML5 | Custom interface elements |
| CSS | CSS3 | Application styling and layout customization |
| TOML | Configuration format | Streamlit configuration and secrets management |

### 5.2 Machine Learning and Numerical Processing

| Technology | Version | Purpose |
|---|---|---|
| NumPy | 2.4.6 | Numerical operations and array processing |
| Pandas | 3.1.1 | Dataset manipulation and tabular data processing |
| Scikit-learn | 1.9.1 | Machine learning preprocessing, training, evaluation, and inference |
| SciPy | 1.17.1 | Scientific and numerical computation |
| Joblib | 1.6.0 | Model and configuration serialization |

### 5.3 Data Visualization

| Technology | Version | Purpose |
|---|---|---|
| Matplotlib | 3.11.2 | Statistical and model evaluation visualizations |
| Seaborn | 0.13.2 | Exploratory and statistical visualization |
| Plotly | 7.1.0 | Interactive application charts |
| Altair | 6.3.0 | Declarative visualization support |

### 5.4 Database and Configuration

| Technology | Version | Purpose |
|---|---|---|
| PostgreSQL | Hosted database | Persistent prediction storage |
| Supabase | Cloud platform | PostgreSQL database hosting |
| Psycopg | 3.3.9 | PostgreSQL database connectivity |
| SQLAlchemy | 2.1.9 | Available database toolkit dependency |
| python-dotenv | 1.2.4 | Available environment configuration utility |

The implemented database access layer uses Psycopg to communicate with PostgreSQL.

SQLAlchemy and python-dotenv are included in the project dependencies but are not identified as the primary database connection mechanism.

### 5.5 File Processing and Report Generation

| Technology | Version | Purpose |
|---|---|---|
| OpenPyXL | 3.1.5 or later | Excel file processing and report exports |
| ReportLab | 5.1.0 | PDF report generation |
| Pillow | 13.0.0 | Image processing support |
| Pandas | 3.1.1 | CSV processing and tabular exports |

### 5.6 Development and Testing

| Technology | Purpose |
|---|---|
| Pytest 9.2.0 | Automated software testing |
| Python unittest | Test case organization and assertions |
| IPython Kernel | Notebook execution environment |
| Jupyter Notebook | Exploratory analysis and model development |
| Visual Studio Code | Source code development |
| Conda | Python environment management |
| Git | Version control |
| GitHub | Repository hosting and team collaboration |

Dependency versions are maintained in `requirements.txt`.

## 6. Project Directory Structure

The project is organized into dedicated directories according to functional responsibility.

```text
UODA-DiaML/
│
├── app.py
│
├── assets/
│   ├── .gitkeep
│   └── logo.png
│
├── components/
│   ├── __init__.py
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
├── data/
│   ├── .gitkeep
│   └── diabetes.csv
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── repository.py
│
├── docs/
│   ├── application_development.md
│   ├── batch_prediction.md
│   ├── data_analytics.md
│   ├── database_integration.md
│   ├── deployment_guide.md
│   ├── ml_pipeline.md
│   ├── report_generation.md
│   ├── system_architecture.md
│   ├── testing_report.md
│   ├── user_guide.md
│   └── what_if_simulator.md
│
├── ml/
│   ├── __init__.py
│   ├── batch_predict.py
│   ├── evaluate_models.py
│   ├── predict.py
│   ├── preprocessing.py
│   └── train_models.py
│
├── models/
│   ├── .gitkeep
│   ├── model_config.joblib
│   └── random_forest_pipeline.joblib
│
├── notebooks/
│   ├── .gitkeep
│   ├── 01_dataset_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── pages/
│   ├── __init__.py
│   ├── batch_prediction.py
│   ├── dashboard.py
│   ├── history.py
│   ├── model_analytics.py
│   ├── prediction.py
│   └── what_if.py
│
├── tests/
│   ├── .gitkeep
│   ├── test_analytics.py
│   ├── test_batch_files.py
│   ├── test_batch_prediction.py
│   ├── test_batch_validation.py
│   ├── test_charts.py
│   ├── test_individual_report.py
│   ├── test_ml_pipeline.py
│   ├── test_model_evaluation.py
│   ├── test_prediction.py
│   ├── test_preprocessing.py
│   ├── test_report_preview.py
│   └── UODA_DiaML_Report_Preview.pdf
│
├── .streamlit/
│   ├── config.toml
│   └── secrets.toml
│
├── .vscode/
│   └── settings.json
│
├── .gitignore
├── README.md
└── requirements.txt
```

The `secrets.toml` file is a local configuration file and must not be committed to the public repository.

Generated Python cache directories and temporary testing files are excluded from the architectural directory representation.

The report preview PDF represents a development and testing artifact rather than a required application runtime dependency.

## 7. Directory Responsibilities

| Directory | Responsibility |
|---|---|
| `assets/` | Application branding and static resources |
| `components/` | Reusable application functionality |
| `data/` | Source dataset storage |
| `database/` | Database connectivity and repository operations |
| `docs/` | Technical documentation and user guidance |
| `ml/` | Machine learning development and inference |
| `models/` | Serialized model and configuration artifacts |
| `notebooks/` | Experimental analysis and model development |
| `pages/` | Individual Streamlit application interfaces |
| `tests/` | Automated tests and development verification |
| `.streamlit/` | Application configuration and local credentials |
| `.vscode/` | Development environment settings |

The `__init__.py` files identify Python packages and support organized module imports.

The `.gitkeep` files preserve directory structure in Git when directories would otherwise be empty.

## 8. Application Entry Point

The primary entry point of the application is:

```text
app.py
```

The application is executed using:

```bash
python -m streamlit run app.py
```

The entry point is responsible for initializing the Streamlit application and configuring its navigation structure.

### 8.1 Application Configuration

The application uses `st.set_page_config()` to configure its initial presentation.

| Configuration | Value |
|---|---|
| Page Title | UODA DiaML |
| Page Icon | Stethoscope emoji |
| Layout | Wide |
| Initial Sidebar State | Expanded |

The wide layout provides sufficient horizontal space for analytical charts, prediction forms, comparison panels, and data tables.

### 8.2 Resource Path Management

The application determines its base directory using Python's `pathlib` module.

```python
BASE_DIR = Path(__file__).resolve().parent
LOGO_PATH = BASE_DIR / "assets" / "logo.png"
```

This approach resolves the logo relative to the application source file instead of depending on an absolute development-machine path.

It improves portability across different operating systems and deployment environments.

### 8.3 Application Branding

The application uses `st.logo()` to display the project logo.

The same logo file is provided as both the main image and the compact icon image.

The logo is displayed only when the expected asset file exists.

### 8.4 Navigation Initialization

Each application page is registered using `st.Page()`.

The registered pages are passed to `st.navigation()`.

The default Streamlit navigation interface is hidden using:

```python
position="hidden"
```

Custom sidebar navigation is then implemented using `st.page_link()`.

The selected application page is executed through:

```python
pg.run()
```

### 8.5 Educational Disclaimer

The application entry point includes a persistent educational-use disclaimer within the sidebar.

The disclaimer states that UODA DiaML is an educational project and must not be used as a medical diagnostic tool or as a basis for clinical decisions.

## 9. Application Navigation Architecture

The application contains six primary pages.

| Navigation Order | Page | Source File |
|---:|---|---|
| 1 | Dashboard | `pages/dashboard.py` |
| 2 | Diabetes Prediction | `pages/prediction.py` |
| 3 | What-If Simulator | `pages/what_if.py` |
| 4 | Batch Prediction | `pages/batch_prediction.py` |
| 5 | Prediction History | `pages/history.py` |
| 6 | Model Analytics | `pages/model_analytics.py` |

The Dashboard is configured as the default application page.

### Navigation Structure

```mermaid
flowchart TD
    A[app.py] --> N[Custom Sidebar Navigation]

    N --> D[Dashboard]
    N --> P[Diabetes Prediction]
    N --> W[What-If Simulator]
    N --> B[Batch Prediction]
    N --> H[Prediction History]
    N --> M[Model Analytics]
```

Each page is responsible for presenting its corresponding feature and coordinating the required application modules.

The application entry point does not contain the complete implementation of every feature.

This separation prevents the main application file from becoming unnecessarily large and difficult to maintain.

## 10. Presentation Layer

The presentation layer is primarily implemented within the `pages/` directory.

### 10.1 Dashboard

**Source file:** `pages/dashboard.py`

The Dashboard provides an overview of the diabetes dataset and interactive exploratory data analysis.

Its responsibilities include:

- Displaying dataset statistics.
- Presenting outcome distributions.
- Identifying missing and invalid measurements.
- Providing interactive dataset exploration.
- Displaying statistical summaries.
- Presenting relationships between health-related measurements.
- Supporting analytical filters and visualization controls.

The Dashboard primarily interacts with:

- `data/diabetes.csv`
- `components/analytics.py`
- `components/charts.py`
- `components/theme.py`

### 10.2 Diabetes Prediction

**Source file:** `pages/prediction.py`

The Diabetes Prediction page provides an interface for generating individual predictions from eight health-related measurements.

Its responsibilities include:

- Collecting input measurements.
- Validating user inputs.
- Generating machine learning predictions.
- Displaying predicted classifications and probabilities.
- Presenting measurement-related warnings.
- Saving successful predictions to persistent storage.
- Providing personalized PDF reports.

Its primary supporting modules include:

- `components/validation.py`
- `ml/predict.py`
- `database/repository.py`
- `components/report_generator.py`

### 10.3 What-If Simulator

**Source file:** `pages/what_if.py`

The What-If Simulator allows users to modify health-related measurements and observe changes in model predictions.

The feature supports two baseline sources:

- Manually entered measurements.
- Previously saved prediction records.

Its responsibilities include:

- Establishing an original prediction baseline.
- Managing simulation state.
- Providing interactive measurement controls.
- Recalculating model predictions.
- Comparing original and simulated probabilities.
- Displaying changes in measurements.
- Generating simulation comparison reports.

Simulated predictions are not automatically inserted into prediction history.

### 10.4 Batch Prediction

**Source file:** `pages/batch_prediction.py`

The Batch Prediction page processes multiple prediction records through uploaded CSV or Excel files.

Its responsibilities include:

- Providing downloadable input templates.
- Accepting supported file formats.
- Validating uploaded file structures.
- Identifying valid and invalid records.
- Presenting validation summaries.
- Generating predictions for accepted records.
- Displaying batch analytical results.
- Supporting explicit database saving.
- Providing CSV, Excel, and PDF exports.

The page delegates specialized processing tasks to reusable batch components.

### 10.5 Prediction History

**Source file:** `pages/history.py`

The Prediction History page provides access to previously saved prediction records.

Its responsibilities include:

- Retrieving persistent prediction records.
- Displaying individual and batch predictions.
- Providing search and filtering functionality.
- Organizing records through pagination.
- Displaying detailed prediction information.
- Presenting saved batch summaries.
- Supporting report generation from stored records.

The page accesses persistent data through the database repository rather than directly managing database connection details.

### 10.6 Model Analytics

**Source file:** `pages/model_analytics.py`

The Model Analytics page provides information about the trained machine learning model and its evaluated performance.

Its responsibilities include:

- Presenting classification performance metrics.
- Displaying confusion matrix information.
- Explaining prediction outcome categories.
- Presenting model evaluation visualizations.
- Supporting interpretation of model performance.

Unlike the Dashboard, which focuses on dataset characteristics, Model Analytics focuses on machine learning model behavior and evaluation results.

## 11. Reusable Component Architecture

The `components/` directory contains reusable functionality that supports application pages.

### Component Responsibilities

| Component | Responsibility |
|---|---|
| `analytics.py` | Dataset validation, statistical calculations, and analytical summaries |
| `charts.py` | Reusable analytical and statistical visualizations |
| `validation.py` | Individual measurement validation and input preparation |
| `batch_validation.py` | Batch structure and record-level validation |
| `batch_files.py` | CSV and Excel file processing and template generation |
| `batch_results.py` | Batch result presentation and analytical visualizations |
| `batch_actions.py` | Batch persistence and export coordination |
| `batch_exports.py` | CSV and Excel export generation |
| `report_generator.py` | Centralized PDF report generation |
| `theme.py` | Shared application styling and visual consistency |

### 11.1 Benefits of Component Reusability

Reusable components provide the following benefits:

- Reduced code duplication.
- Consistent validation across workflows.
- Consistent chart presentation.
- Simplified maintenance.
- Improved automated test coverage.
- Independent development of specialized functionality.
- Easier integration of future features.

For example, measurement validation rules can be maintained centrally instead of being independently defined within every application page.

Similarly, report generation is centralized to maintain consistent report styling and structure.

## 12. Machine Learning Architecture

The machine learning layer is implemented within the `ml/` directory.

It separates model development from application-time prediction.

### Machine Learning Modules

| Module | Responsibility |
|---|---|
| `preprocessing.py` | Dataset preparation, validation, and preprocessing |
| `train_models.py` | Model training, comparison, and selection |
| `evaluate_models.py` | Model performance evaluation |
| `predict.py` | Individual prediction inference |
| `batch_predict.py` | Batch prediction inference and result preparation |

### 12.1 Model Development Architecture

```mermaid
flowchart TD
    A[Diabetes Dataset] --> B[Dataset Exploration]
    B --> C[Data Preprocessing]
    C --> D[Training and Testing Split]

    D --> E[Logistic Regression]
    D --> F[Support Vector Machine]
    D --> G[Random Forest]

    E --> H[Model Comparison]
    F --> H
    G --> H

    H --> I[Selected Random Forest Pipeline]
    I --> J[Performance Evaluation]

    J --> K[Saved Pipeline]
    J --> L[Saved Model Configuration]
```

The model development workflow includes dataset preparation, training, model comparison, evaluation, and artifact persistence.

The selected model is stored as a serialized pipeline for subsequent application use.

### 12.2 Runtime Inference Architecture

During application execution, the trained model is loaded from the saved model artifacts.

The runtime prediction workflow does not require retraining the machine learning model.

```mermaid
flowchart LR
    A[Validated Measurements] --> B[Feature Preparation]
    B --> C[Saved ML Pipeline]
    C --> D[Preprocessing]
    D --> E[Random Forest]
    E --> F[Positive-Class Probability]
    F --> G[Classification Threshold]
    G --> H[Prediction Result]
```

Separating training from inference reduces unnecessary computation and maintains consistent prediction behavior.

## 13. Dataset Architecture

The source dataset is stored at:

```text
data/diabetes.csv
```

The project uses the Pima Indians Diabetes Dataset.

| Dataset Attribute | Value |
|---|---:|
| Total Records | 768 |
| Input Features | 8 |
| Target Variables | 1 |
| Total Columns | 9 |
| Negative Records | 500 |
| Positive Records | 268 |

### Input Feature Structure

| Feature | Description |
|---|---|
| Pregnancies | Number of pregnancies |
| Glucose | Plasma glucose concentration |
| BloodPressure | Diastolic blood pressure |
| SkinThickness | Triceps skinfold thickness |
| Insulin | Two-hour serum insulin |
| BMI | Body mass index |
| DiabetesPedigreeFunction | Diabetes hereditary indicator |
| Age | Age in years |

The target variable is `Outcome`.

- `0` represents a negative classification.
- `1` represents a positive classification.

### Dataset Usage

The dataset supports two primary workflows:

1. Machine learning model development and evaluation.
2. Exploratory data analysis through the Dashboard.

The source dataset remains separate from prediction records stored in PostgreSQL.

New application predictions do not automatically modify the original training dataset or retrain the machine learning model.

## 14. Model Artifact Architecture

The `models/` directory contains the serialized machine learning artifacts required for prediction.

### 14.1 Trained Model Pipeline

```text
models/random_forest_pipeline.joblib
```

This artifact contains the trained Random Forest prediction pipeline and its associated preprocessing operations.

The saved pipeline maintains consistency between model development and runtime inference.

### 14.2 Model Configuration

```text
models/model_config.joblib
```

The configuration artifact contains metadata required for consistent prediction behavior.

The configuration includes:

- Selected model name.
- Expected feature names.
- Classification threshold.
- Positive-class identifier.

### Model Configuration Summary

| Configuration | Value |
|---|---|
| Model Name | Random Forest |
| Input Features | 8 |
| Classification Threshold | 0.40 |
| Positive Class | 1 |

The feature ordering defined in the model configuration is important because the prediction pipeline expects measurements in the same structure used during training.

### 14.3 Classification Logic

The model generates a probability associated with the positive class.

The application converts this probability into a binary classification using the configured threshold.

```text
Probability >= 0.40 → Positive Classification

Probability < 0.40 → Negative Classification
```

The classification threshold is a model decision boundary rather than a clinically established diagnostic threshold.

### 14.4 Artifact Compatibility

Serialized machine learning artifacts depend on compatible Python and machine learning library versions.

The project maintains dependency versions in `requirements.txt` to reduce compatibility issues.

Only trusted model artifacts maintained within the project should be loaded because Joblib deserialization can execute code contained in serialized objects.

## 15. Input Validation Architecture

Input validation is implemented before machine learning inference.

The architecture distinguishes between individual input validation and batch validation.

### 15.1 Individual Validation

Individual measurement validation is primarily implemented in:

```text
components/validation.py
```

The validation process checks:

- Required measurements.
- Numeric input types.
- Missing values.
- Invalid measurement ranges.
- Integer requirements for selected features.
- Unusual measurement values.
- Expected feature structure.

Validation errors prevent prediction generation.

Warnings provide additional information about unusual but accepted measurements.

### 15.2 Batch Validation

Batch validation is primarily implemented in:

```text
components/batch_validation.py
```

The batch validation architecture extends individual measurement rules to multiple uploaded records.

It evaluates:

- Required columns.
- Unexpected or duplicate columns.
- Record-level measurement validity.
- Missing values.
- Invalid numeric values.
- Duplicate records.
- Measurement warnings.

Valid records can be processed independently of excluded invalid records.

### 15.3 Validation Workflow

```mermaid
flowchart TD
    A[User Input] --> B[Input Validation]
    B --> C{Validation Result}

    C -->|Invalid| D[Display Validation Errors]
    C -->|Valid| E{Warnings Present}

    E -->|Yes| F[Display Warnings]
    E -->|No| G[Prepare Model Input]

    F --> G
    G --> H[Machine Learning Inference]
```

Validation rules are application-level safeguards and should not be interpreted as clinically validated medical reference ranges.

## 16. Individual Prediction Workflow

The individual prediction workflow connects the presentation, validation, machine learning, database, and reporting layers.

### Workflow Diagram

```mermaid
flowchart TD
    A[Diabetes Prediction Page] --> B[Enter Eight Measurements]
    B --> C[Validate Measurements]

    C --> D{Valid Input?}

    D -->|No| E[Display Errors]
    D -->|Yes| F[Prepare Feature Data]

    F --> G[Load Trained Pipeline]
    G --> H[Generate Probability]
    H --> I[Apply Classification Threshold]

    I --> J[Display Prediction Result]
    I --> K[Save Prediction]

    K --> L[Database Repository]
    L --> M[(PostgreSQL)]

    J --> N[Generate PDF Report]
    N --> O[Download Report]
```

### Processing Stages

| Stage | Responsible Module |
|---|---|
| Measurement Collection | `pages/prediction.py` |
| Input Validation | `components/validation.py` |
| Feature Preparation | `ml/predict.py` |
| Model Inference | `ml/predict.py` |
| Result Presentation | `pages/prediction.py` |
| Prediction Persistence | `database/repository.py` |
| PDF Generation | `components/report_generator.py` |

A successful individual prediction is automatically saved to prediction history when the database operation succeeds.

Prediction results and database-saving status are separate concerns, allowing persistence failures to be reported without treating them as model inference failures.

## 17. What-If Simulation Architecture

The What-If Simulator extends the individual prediction workflow through interactive measurement modification.

The feature uses the same trained machine learning model rather than maintaining a separate simulation model.

### Simulation Workflow

```mermaid
flowchart TD
    A[Select Baseline Source] --> B{Baseline Type}

    B -->|Manual| C[Enter Measurements]
    B -->|Saved| D[Retrieve Saved Prediction]

    C --> E[Establish Baseline]
    D --> E

    E --> F[Original Prediction]
    E --> G[Interactive Measurement Controls]

    G --> H[Modified Measurements]
    H --> I[Validate Simulation Inputs]
    I --> J[Simulated Prediction]

    F --> K[Compare Predictions]
    J --> K

    K --> L[Probability Comparison]
    K --> M[Measurement Comparison]
    K --> N[Simulation PDF Report]
```

### Architectural Characteristics

- The original baseline is maintained separately from simulated measurements.
- Streamlit session state preserves the active simulation.
- Interactive controls modify the simulated measurement values.
- Prediction inference uses the existing Random Forest pipeline.
- Original and simulated probabilities are compared.
- Reset functionality restores the simulation to its baseline.
- Simulation results are not automatically saved to PostgreSQL.

The simulator demonstrates how changes in model inputs influence prediction outputs.

It does not establish causal relationships between health measurements and diabetes outcomes.

Detailed implementation information is provided in [What-If Simulator](what_if_simulator.md).

## 18. Batch Prediction Architecture

The batch prediction system is designed as a multi-stage processing workflow.

Instead of combining file processing, validation, prediction, visualization, persistence, and exporting into one module, each major responsibility is handled separately.

### Batch Processing Workflow

```mermaid
flowchart TD
    A[Upload CSV or Excel File] --> B[File Processing]
    B --> C[File Structure Validation]

    C --> D{Valid File?}

    D -->|No| E[Display File Errors]
    D -->|Yes| F[Record Validation]

    F --> G[Accepted Records]
    F --> H[Excluded Records]
    F --> I[Validation Warnings]

    G --> J[Batch Prediction Engine]
    J --> K[Prediction Results]

    K --> L[Analytical Visualizations]
    K --> M[Explicit Save Action]
    K --> N[Export Generation]

    M --> O[(PostgreSQL)]

    N --> P[CSV]
    N --> Q[Excel]
    N --> R[PDF]
```

### Batch Module Relationships

| Processing Stage | Responsible Module |
|---|---|
| User Interface | `pages/batch_prediction.py` |
| File Reading | `components/batch_files.py` |
| Input Validation | `components/batch_validation.py` |
| Prediction Inference | `ml/batch_predict.py` |
| Result Presentation | `components/batch_results.py` |
| Database Save Coordination | `components/batch_actions.py` |
| Database Persistence | `database/repository.py` |
| CSV and Excel Exports | `components/batch_exports.py` |
| PDF Report Generation | `components/report_generator.py` |

The architecture supports processing accepted records while maintaining information about excluded records and validation warnings.

Unlike individual predictions, batch predictions require an explicit save action before being inserted into persistent storage.

Detailed implementation information is provided in [Batch Prediction](batch_prediction.md).

## 19. Database Architecture

UODA DiaML uses PostgreSQL hosted through Supabase for persistent prediction storage.

The database architecture separates connection management from application-level database operations.

### Database Modules

```text
database/
├── __init__.py
├── connection.py
└── repository.py
```

### 19.1 Connection Layer

**Source file:** `database/connection.py`

The connection layer is responsible for establishing PostgreSQL connections using the configured database credentials.

It isolates database connection details from the application pages.

### 19.2 Repository Layer

**Source file:** `database/repository.py`

The repository layer provides reusable database operations.

Its responsibilities include:

- Saving individual predictions.
- Saving batch predictions.
- Retrieving prediction records.
- Retrieving specific prediction details.
- Filtering prediction records.
- Counting matching records.
- Retrieving saved batch information.
- Supporting pagination.
- Coordinating batch transaction handling.

### 19.3 Database Communication

```mermaid
flowchart LR
    A[Application Pages] --> B[Repository Layer]
    B --> C[Connection Layer]
    C --> D[Psycopg]
    D --> E[(Supabase PostgreSQL)]
```

Application pages do not need to independently implement database connection configuration.

Database-related changes can therefore be concentrated within the data access layer.

### 19.4 Stored Prediction Information

Persistent prediction records include information such as:

- Unique prediction identifier.
- Input health measurements.
- Prediction probability.
- Predicted classification.
- Classification threshold.
- Model name.
- Model version.
- Record creation timestamp.
- Prediction source.
- Batch identifier where applicable.
- Original batch file row number where applicable.

Individual and batch prediction records share a common storage structure.

Batch-specific metadata allows records originating from the same batch to be grouped and retrieved together.

### 19.5 Batch Persistence

Batch persistence uses a unique batch identifier to associate multiple prediction records with the same processing operation.

Database constraints and repository logic support duplicate-save prevention.

Transaction handling helps prevent partially saved batch operations.

### 19.6 Database Independence

The database is not used as the source of the trained machine learning model.

Model artifacts are stored separately within the project.

This separation allows prediction inference and persistent storage to remain distinct system responsibilities.

Detailed implementation information is provided in [Database Integration](database_integration.md).

## 20. Prediction History Architecture

Prediction History provides a presentation layer for persistent prediction records.

The history interface supports three primary views:

- All Records.
- Individual Predictions.
- Saved Batches.

### History Retrieval Workflow

```mermaid
flowchart TD
    A[Prediction History Page] --> B[Select History View]
    B --> C[Apply Search and Filters]
    C --> D[Database Repository]

    D --> E[(PostgreSQL)]
    E --> F[Matching Records]

    F --> G[Paginated Record Table]
    F --> H[Summary Statistics]

    G --> I[Selected Prediction Details]
    G --> J[Saved Batch Details]

    I --> K[Prediction Report]
    J --> L[Batch Report]
```

The history page retrieves stored prediction information rather than regenerating predictions for every displayed record.

This preserves the original saved prediction result and associated model metadata.

Filtering and pagination reduce the amount of information that must be presented at one time.

Saved batch records retain their batch association and original file row information.

Original validation errors and excluded records are not fully reconstructed from saved prediction records because these details are not stored as part of the prediction database structure.

## 21. Reporting and Export Architecture

The reporting layer provides downloadable representations of application results.

PDF generation is centralized within:

```text
components/report_generator.py
```

CSV and Excel batch exports are implemented within:

```text
components/batch_exports.py
```

### 21.1 Supported Report Workflows

| Report Type | Source |
|---|---|
| Individual Prediction Report | Current individual prediction |
| What-If Simulation Report | Original and simulated prediction comparison |
| Batch Prediction Report | Current batch prediction results |
| Saved Prediction Report | Previously stored prediction record |
| History Report | Retrieved prediction history records |

### 21.2 Reporting Architecture

```mermaid
flowchart TD
    A[Individual Prediction] --> R[Centralized PDF Generator]
    B[What-If Simulation] --> R
    C[Batch Prediction] --> R
    D[Prediction History] --> R

    R --> S[Report Builder]

    S --> E[Report Metadata]
    S --> F[Summary Tables]
    S --> G[Prediction Charts]
    S --> H[Educational Disclaimer]

    E --> P[PDF Document]
    F --> P
    G --> P
    H --> P

    C --> X[Batch Export Generator]
    X --> Y[CSV Document]
    X --> Z[Excel Workbook]
```

### 21.3 Reusable Reporting Components

The PDF generation architecture includes reusable functionality for:

- Report styles.
- Document layouts.
- Headers and footers.
- Page numbering.
- Summary cards.
- Metadata tables.
- Measurement tables.
- Probability indicators.
- Prediction comparison charts.
- Classification distribution charts.
- Educational disclaimers.

Centralizing report generation ensures that reports produced from different application pages maintain consistent presentation and terminology.

Detailed implementation information is provided in [Report Generation](report_generation.md).

## 22. Data Flow Architecture

The application handles several categories of data.

### 22.1 Source Dataset Data

The original diabetes dataset is used for:

- Exploratory data analysis.
- Statistical visualization.
- Model development.
- Model evaluation.

The dataset is maintained independently of user-generated prediction records.

### 22.2 Individual Input Data

Individual input data originates from measurement forms.

It passes through validation and machine learning inference before prediction results are displayed and stored.

### 22.3 Simulation Data

Simulation data consists of:

- Original baseline measurements.
- Modified measurements.
- Original prediction results.
- Simulated prediction results.
- Comparison information.

Simulation state is maintained during the active application session.

### 22.4 Batch Input Data

Batch input data originates from uploaded CSV or Excel files.

It is transformed into structured tabular data and separated into accepted records, excluded records, and validation warnings.

### 22.5 Prediction Result Data

Prediction result data includes:

- Input measurements.
- Positive-class probability.
- Binary classification.
- Classification threshold.
- Model metadata.

### 22.6 Persistent Data

Persistent data consists of successfully saved individual and batch prediction records.

It remains available beyond the current Streamlit session through PostgreSQL.

### 22.7 Export Data

Export data consists of generated PDF documents, CSV files, and Excel workbooks.

Export generation transforms application results into downloadable formats without requiring model retraining.

### Data Lifecycle Summary

| Data Category | Origin | Primary Destination |
|---|---|---|
| Source Dataset | CSV file | Analytics and model development |
| Individual Measurements | User input | Validation and inference |
| Simulation Measurements | Interactive controls | Simulation inference |
| Batch Records | Uploaded files | Batch validation and inference |
| Prediction Results | Trained model | Application interface |
| Saved Predictions | Application workflows | PostgreSQL |
| Exported Reports | Prediction and analytical results | User downloads |

## 23. State Management Architecture

Streamlit applications operate through a rerun-based execution model.

When users interact with widgets, application code may execute again.

UODA DiaML uses session state to preserve information required across these reruns.

### State Management Responsibilities

| Application Feature | State Responsibility |
|---|---|
| Individual Prediction | Current prediction result and associated report state |
| What-If Simulator | Original baseline and modified measurement values |
| Batch Prediction | Uploaded file, validation results, predictions, and save status |
| Prediction History | Filters, pagination, and selected records |

Session state supports interactive workflows without requiring every temporary application value to be stored in PostgreSQL.

### Session State and Persistent Storage

| Characteristic | Session State | PostgreSQL |
|---|---|---|
| Storage Duration | Active application session | Persistent |
| Primary Purpose | Interactive workflow management | Prediction record storage |
| Survives Widget Reruns | Yes | Yes |
| Guaranteed After Session Ends | No | Yes, subject to database availability and retention |
| Used for Simulation Controls | Yes | No |
| Used for Saved Prediction History | Not as primary storage | Yes |

The application uses different storage mechanisms according to the required lifetime and purpose of the information.

## 24. Caching Architecture

Caching is used in selected application workflows to reduce unnecessary repeated computation.

Streamlit provides caching mechanisms for reusable resources and processed data.

### Resource Caching

Resource caching is suitable for objects such as loaded machine learning models that do not need to be recreated after every widget interaction.

### Data Caching

Data caching is suitable for reusable processed results and selected export-generation operations.

### Architectural Benefits

- Reduced repeated model loading.
- Improved application responsiveness.
- Reduced unnecessary processing.
- More efficient interactive workflows.

Cached data must be managed carefully to avoid outdated results or unintended sharing of sensitive information.

Session-specific prediction information should not be treated as unrestricted shared application data.

## 25. Theme and Configuration Architecture

Application appearance is configured through:

```text
.streamlit/config.toml
```

Reusable styling functionality is maintained within:

```text
components/theme.py
```

The application supports both dark and light visual themes.

The default configured theme is dark.

### 25.1 Dark Theme Configuration

| Property | Value |
|---|---|
| Primary Color | `#2DD4BF` |
| Background Color | `#0B1220` |
| Secondary Background | `#19283D` |
| Text Color | `#F1F5F9` |
| Border Color | `#283B52` |
| Sidebar Background | `#111D30` |

### 25.2 Light Theme Configuration

| Property | Value |
|---|---|
| Primary Color | `#0D9488` |
| Background Color | `#F6F8FB` |
| Secondary Background | `#FFFFFF` |
| Text Color | `#14243A` |
| Border Color | `#E2E8F0` |
| Sidebar Background | `#FFFFFF` |

### 25.3 Configuration Responsibilities

The configuration architecture separates visual settings from feature implementation.

This allows the application's appearance to be maintained without modifying the machine learning or database layers.

Shared styling supports consistent presentation across analytical charts, prediction forms, summary cards, result panels, and navigation elements.

## 26. Notebook Architecture

The `notebooks/` directory contains the experimental machine learning development workflow.

### Notebook Responsibilities

| Notebook | Purpose |
|---|---|
| `01_dataset_exploration.ipynb` | Dataset inspection, exploratory analysis, and statistical visualization |
| `02_data_preprocessing.ipynb` | Data cleaning, feature preparation, and preprocessing |
| `03_model_training.ipynb` | Model training, comparison, evaluation, and selection |

The notebooks document the experimental development process.

Production application functionality is organized into reusable Python modules rather than requiring notebook execution during normal application use.

### Development-to-Application Relationship

```mermaid
flowchart LR
    A[Exploration Notebook] --> B[Preprocessing Notebook]
    B --> C[Training Notebook]

    C --> D[Machine Learning Modules]
    C --> E[Saved Model Artifacts]

    D --> F[Streamlit Application]
    E --> F
```

This separation maintains a reproducible development workflow while keeping application execution independent of interactive notebook sessions.

## 27. Testing Architecture

Automated tests are maintained within the `tests/` directory.

The testing architecture verifies individual modules and selected integrated workflows.

### Test File Responsibilities

| Test File | Testing Scope |
|---|---|
| `test_analytics.py` | Statistical calculations and analytical functions |
| `test_batch_files.py` | CSV and Excel processing |
| `test_batch_prediction.py` | Batch prediction engine |
| `test_batch_validation.py` | Batch input validation |
| `test_charts.py` | Chart generation and visualization functions |
| `test_individual_report.py` | Individual PDF report generation |
| `test_ml_pipeline.py` | Machine learning pipeline functionality |
| `test_model_evaluation.py` | Model evaluation functions |
| `test_prediction.py` | Individual prediction functionality |
| `test_preprocessing.py` | Dataset preprocessing and validation |
| `test_report_preview.py` | Report generation preview verification |

### Automated Test Execution

The complete test suite can be executed using:

```bash
python -m pytest tests/ -q
```

### Recorded Regression Test Results

| Result | Count |
|---|---:|
| Passed Tests | 365 |
| Passed Subtests | 16 |
| Failed Tests | 0 |

These results represent the recorded successful regression test execution following the integrated development contributions.

They do not constitute clinical validation of the machine learning model.

### Manual Testing

Manual application testing complements automated testing by verifying:

- Navigation and page accessibility.
- Interactive user interfaces.
- Individual prediction workflows.
- What-If simulation workflows.
- Batch file processing.
- Database saving and retrieval.
- Prediction history.
- Report downloads.
- Export functionality.
- Theme presentation.

Detailed testing information is provided in [Software Testing Report](testing_report.md).

## 28. Error Handling Architecture

Error handling is distributed across the application according to functional responsibility.

### Error Categories

| Error Category | Handling Responsibility |
|---|---|
| Invalid Individual Measurements | Individual validation component |
| Invalid Batch Records | Batch validation component |
| Unsupported File Formats | Batch file processing component |
| Malformed Uploaded Files | Batch file processing component |
| Invalid Model Configuration | Machine learning inference layer |
| Prediction Processing Errors | Machine learning and application layers |
| Database Connection Errors | Database and application layers |
| Database Persistence Errors | Repository and application layers |
| Report Generation Errors | Reporting and application layers |

The architecture aims to identify errors at the appropriate processing stage.

Invalid input should be rejected before reaching the machine learning model.

Database and reporting failures should be communicated without unnecessarily exposing internal implementation details or credentials.

Error handling improves application reliability but does not guarantee that every possible failure condition has been eliminated.

## 29. Security and Data Protection Architecture

The project includes application-level safeguards intended to support responsible educational use.

### 29.1 Credential Management

Database credentials are maintained separately from public application source code.

Local database configuration is stored in:

```text
.streamlit/secrets.toml
```

This file must remain excluded from Git version control.

Deployment credentials should be configured through the hosting platform's secrets management interface.

### 29.2 Database Access Control

The database integration uses a dedicated application database role with restricted permissions.

Database access controls and row-level security policies are used to limit database operations.

The application does not require unrestricted administrative database access for ordinary prediction workflows.

### 29.3 Input Protection

Individual and batch inputs are validated before inference.

Batch file processing includes safeguards related to:

- Supported file extensions.
- File size limitations.
- Maximum record counts.
- Maximum column counts.
- File structure validation.
- Invalid numeric values.
- Selected malformed or unsupported Excel archive conditions.

These safeguards reduce common processing risks but are not a comprehensive security boundary for arbitrary untrusted files.

### 29.4 Database Query Handling

Database operations are centralized within the repository layer.

Parameterized database queries support safer handling of user-provided filter and prediction values.

### 29.5 Export Protection

Spreadsheet export functionality includes handling intended to reduce spreadsheet formula injection risks.

Report generation should avoid exposing database credentials or internal configuration values.

### 29.6 Current Security Limitations

UODA DiaML is an educational demonstration system and does not implement a complete clinical information security architecture.

The current application does not provide:

- Individual user authentication.
- Per-user prediction ownership.
- User-specific database record isolation.
- Clinical consent management.
- Comprehensive security auditing.
- Regulatory compliance certification.

Because the application does not implement user authentication or per-user record isolation, users of a shared deployment may be able to access prediction records created by other users.

The database must therefore contain only synthetic or appropriately non-sensitive demonstration data.

Real patient information and personally identifiable health records must not be entered into the public demonstration application.

Database role restrictions do not replace application-level authentication or user-specific authorization.

## 30. Performance and Scalability Considerations

The application architecture includes several design decisions intended to improve responsiveness and maintainability.

### Performance-Oriented Decisions

| Design Decision | Benefit |
|---|---|
| Saved Model Pipeline | Avoids retraining during prediction |
| Resource Caching | Reduces repeated model initialization |
| Batch Inference | Processes multiple records efficiently |
| Modular Validation | Rejects invalid data before inference |
| History Pagination | Limits records presented simultaneously |
| Database Filtering | Retrieves relevant records |
| Reusable Components | Reduces implementation duplication |
| File Processing Limits | Restricts excessive batch workloads |

The application is designed primarily for academic demonstrations and moderate interactive workloads.

Large batch reports, concurrent database operations, and multiple simultaneous users may introduce additional processing requirements.

The system has not been established as suitable for high-volume production healthcare workloads.

## 31. Deployment Architecture

The application is designed to operate as a Streamlit web application connected to an externally hosted PostgreSQL database.

The intended public deployment platform is Streamlit Community Cloud.

### Intended Deployment Structure

```mermaid
flowchart TD
    U[User Web Browser] --> S[Streamlit Community Cloud]

    G[GitHub Repository] --> S

    S --> A[UODA DiaML Application]
    A --> M[Saved Model Artifacts]
    A --> D[Source Dataset]
    A --> C[Secure Deployment Secrets]

    C --> P[(Supabase PostgreSQL)]
    A --> P

    A --> R[Generated Reports and Exports]
    R --> U
```

### Deployment Responsibilities

| Component | Responsibility |
|---|---|
| GitHub | Application source code and version control |
| Streamlit Community Cloud | Intended application hosting environment |
| Supabase | Persistent PostgreSQL database hosting |
| requirements.txt | Python dependency specification |
| config.toml | Streamlit configuration |
| Deployment Secrets | Secure database connection configuration |
| Model Artifacts | Runtime prediction resources |

The application hosting environment and database hosting environment are separate services.

This allows persistent prediction storage to remain independent of the application's temporary runtime environment.

At the time of writing, local application integration and functional verification have been completed.

Public deployment and deployed-environment verification remain pending.

Detailed deployment instructions and final deployment information are maintained in [Deployment Guide](deployment_guide.md).

## 32. Architectural Design Decisions

Several architectural decisions were made during project development.

### 32.1 Streamlit Instead of a Separate Frontend and Backend

Streamlit was selected to simplify interactive machine learning application development using Python.

The framework allows user interfaces, data processing, model inference, and visualization to be integrated without developing a separate JavaScript frontend or REST API.

### 32.2 Modular Application Structure

Application functionality was separated into dedicated pages and reusable modules.

This improves maintainability and supports independent development contributions.

### 32.3 Centralized Machine Learning Pipeline

The selected trained pipeline is reused across individual, simulation, and batch prediction workflows.

This maintains consistent preprocessing and model behavior.

### 32.4 Persistent PostgreSQL Storage

PostgreSQL was selected to support prediction history beyond individual application sessions.

Supabase provides externally hosted database infrastructure suitable for the intended public deployment.

### 32.5 Repository-Based Database Access

Database operations are centralized within a repository module.

This reduces repeated database logic and separates persistence concerns from user interface implementation.

### 32.6 Centralized Validation

Reusable validation components maintain consistent input requirements across prediction workflows.

### 32.7 Centralized Report Generation

PDF generation is maintained within a shared reporting module.

This improves report consistency and simplifies future changes to report formatting.

### 32.8 Separation of Model Development and Inference

Model training and experimentation are separated from application-time prediction.

This improves runtime efficiency and preserves the selected model configuration.

### 32.9 Explicit Batch Persistence

Batch predictions are saved only after an explicit user action.

This allows users to review generated batch results before inserting multiple records into persistent storage.

### 32.10 Non-Persistent Simulation Results

What-If simulation results are not automatically saved as prediction history records.

This prevents exploratory measurement modifications from being treated as ordinary saved predictions.

## 33. Architectural Limitations

Although UODA DiaML provides a complete educational machine learning application, several architectural limitations remain.

### Machine Learning Limitations

- The model is trained on a relatively small dataset.
- The dataset represents a specific population.
- Prediction performance may not generalize to other populations.
- Predicted probabilities are model outputs rather than clinically validated risk estimates.
- The model does not establish causal relationships.

### Application Limitations

- The application uses a single Streamlit-based architecture.
- No independent REST API is implemented.
- No separate frontend service is implemented.
- No user authentication system is implemented.
- Application state depends on the active Streamlit session.

### Database Limitations

- Database operations depend on network connectivity.
- Prediction records are not isolated by individual application user.
- Original excluded batch records and validation details are not fully persisted.
- Database availability depends on the external hosting service.

### Operational Limitations

- Large reports may require additional processing time.
- The application has not undergone comprehensive production load testing.
- Public deployment compatibility requires separate verification.
- Comprehensive penetration testing has not been performed.

### Clinical Limitations

- The application is not a medical diagnostic system.
- The application is not clinically certified.
- Prediction results must not be used to determine treatment.
- The system is not intended for real patient record management.

## 34. Future Architectural Improvements

The modular architecture provides opportunities for future extension.

Potential improvements include:

- User authentication and role-based access control.
- Per-user prediction ownership and record isolation.
- Additional database auditing.
- Improved data retention and deletion controls.
- External model validation using additional datasets.
- Model probability calibration.
- Explainable machine learning integration.
- Automated model version management.
- Automated deployment pipelines.
- Continuous integration and regression testing.
- Advanced monitoring and application logging.
- Asynchronous processing for large batch workloads.
- Improved session-specific caching.
- Comprehensive security and performance testing.

These items represent possible future development opportunities rather than features included in the current project scope.

## 35. Team Collaboration Architecture

UODA DiaML was developed as a collaborative academic project.

The modular project structure allowed team members to contribute to specialized technical areas while maintaining a shared application architecture.

### Team Members

| Team Member | Primary Contribution Areas |
|---|---|
| Mustabshera Binte Junayed | System architecture, application development, machine learning integration, UI/UX, What-If Simulator, database integration, prediction history, and report generation |
| Mehedi Hasan Rafid | Dataset preprocessing, machine learning development, model evaluation, automated ML testing, and technical documentation |
| M Raquib Rahman | Exploratory data analysis, dashboard analytics, batch prediction, input validation, automated testing, and technical documentation |

Git branches and pull requests were used to integrate development contributions into the main project repository.

The responsibilities represent primary contribution areas rather than strict ownership of every related source file.

## 36. Related Documentation

The project maintains specialized documentation for its major technical components.

| Document | Description |
|---|---|
| [Machine Learning Pipeline](ml_pipeline.md) | Dataset preparation, model development, evaluation, and inference |
| [Data Analytics](data_analytics.md) | Exploratory analysis, statistical calculations, and visualization |
| [Batch Prediction](batch_prediction.md) | Batch file processing, validation, prediction, and exports |
| [Software Testing Report](testing_report.md) | Automated testing and functional verification |
| [Application Development](application_development.md) | Streamlit development, navigation, interface design, and application integration |
| [What-If Simulator](what_if_simulator.md) | Interactive prediction simulation architecture |
| [Database Integration](database_integration.md) | PostgreSQL connectivity, persistence, and repository operations |
| [Report Generation](report_generation.md) | PDF report architecture and generation workflows |
| [User Guide](user_guide.md) | Application operating instructions |
| [Deployment Guide](deployment_guide.md) | Environment configuration, deployment, and maintenance |

Each document focuses on a specific functional area while this document provides the overall architectural perspective.

## 37. Conclusion

UODA DiaML implements a modular machine learning application architecture that integrates data analytics, trained model inference, interactive simulation, batch processing, persistent prediction management, and automated report generation.

The separation of presentation, application logic, machine learning, database operations, reporting, configuration, and testing improves maintainability and supports collaborative development.

The use of reusable components and shared model artifacts maintains consistency across different application workflows.

The architecture provides a functional foundation for academic machine learning demonstrations while preserving clear boundaries between educational prediction functionality and real-world clinical applications.

UODA DiaML is intended exclusively for educational and academic purposes.

---

**Project:** UODA DiaML — Diabetes Prediction & Analytics System

**Institution:** University of Development Alternative

**Department:** Computer Science and Engineering

**Group:** Group 6

**Technical Documentation:** Mustabshera Binte Junayed

**Document:** System Architecture

**Last Updated:** November 29, 2026
