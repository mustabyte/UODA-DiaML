
<div align="center">

<img src="assets/logo.png" alt="UODA DiaML Logo" width="220">

# UODA DiaML

### Diabetes Prediction & Analytics System

An interactive machine learning platform for diabetes prediction, exploratory data analysis, hypothetical simulations and personalized report generation.

![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![Scikit-Learn](https://img.shields.io/badge/Scikit--Learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white)
![PostgreSQL](https://img.shields.io/badge/PostgreSQL-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)
![Supabase](https://img.shields.io/badge/Supabase-3FCF8E?style=for-the-badge&logo=supabase&logoColor=white)

![Version](https://img.shields.io/badge/Version-1.0.0-0D9488?style=flat-square)
![Purpose](https://img.shields.io/badge/Purpose-Educational-blue?style=flat-square)
![Status](https://img.shields.io/badge/Status-Deployed-success?style=flat-square)

[![Live Application](https://img.shields.io/badge/Live_Application-Launch_UODA_DiaML-0D9488?style=for-the-badge&logo=streamlit&logoColor=white)](https://uoda-diaml.streamlit.app/)

**University of Development Alternative (UODA)**

Department of Computer Science and Engineering

Machine Learning Group Project — Group 6

[Live Application](https://uoda-diaml.streamlit.app/) •
[Features](#key-features) •
[Model Performance](#model-performance) •
[Installation](#installation-and-setup) •
[Documentation](#documentation) •
[Team](#project-team)

</div>

---

## Table of Contents

- [Project Overview](#project-overview)
- [Project Objectives](#project-objectives)
- [Key Features](#key-features)
- [Original Features](#original-features)
- [Application Screenshots](#application-screenshots)
- [Technology Stack](#technology-stack)
- [System Architecture](#system-architecture)
- [Dataset](#dataset)
- [Machine Learning Pipeline](#machine-learning-pipeline)
- [Model Performance](#model-performance)
- [Input Measurements](#input-measurements)
- [Project Structure](#project-structure)
- [Installation and Setup](#installation-and-setup)
- [Cloud Deployment](#cloud-deployment)
- [Application Usage](#application-usage)
- [Database Integration](#database-integration)
- [Testing and Quality Assurance](#testing-and-quality-assurance)
- [Documentation](#documentation)
- [Project Team](#project-team)
- [Limitations](#limitations)
- [Future Improvements](#future-improvements)
- [Acknowledgements](#acknowledgements)
- [Disclaimer](#disclaimer)

---

## Project Overview

**UODA DiaML — Diabetes Prediction & Analytics System** is a web-based machine learning application developed to demonstrate the practical integration of predictive modeling, interactive data analytics, database management and automated report generation.

The system uses a trained Random Forest classification model to generate diabetes-related predictions based on eight numerical health measurements from the Pima Indians Diabetes dataset.

Unlike a conventional machine learning project limited to model training and prediction, UODA DiaML provides a complete interactive application incorporating:

- Exploratory data analysis.
- Individual diabetes prediction.
- Hypothetical measurement simulation.
- CSV and Excel batch prediction.
- Persistent prediction history.
- Interactive model performance evaluation.
- Personalized PDF report generation.

The project demonstrates an end-to-end machine learning workflow, from dataset preparation and model evaluation to application development, database integration and cloud deployment.

The application is publicly accessible through Streamlit Community Cloud.

**Live Application:** https://uoda-diaml.streamlit.app/

> **Educational Use Only:** UODA DiaML is not a medical diagnostic tool and must not be used for clinical decisions. Use fictional or synthetic demonstration measurements only. Do not submit confidential patient information.

---

## Project Objectives

The primary objectives of UODA DiaML are to:

- Develop an end-to-end supervised machine learning classification system.
- Explore and understand diabetes-related measurement data.
- Compare multiple machine learning algorithms.
- Apply preprocessing and hyperparameter optimization techniques.
- Evaluate classification performance using appropriate statistical metrics.
- Integrate a trained model into an interactive web application.
- Support individual and large-scale batch predictions.
- Implement persistent prediction storage using PostgreSQL.
- Provide interactive hypothetical prediction simulations.
- Generate structured and downloadable prediction reports.
- Maintain a modular, documented and testable software architecture.
- Deploy a publicly accessible machine learning application.

---

## Key Features

UODA DiaML consists of six integrated application modules.

### 1. Dashboard

An interactive exploratory data analysis environment for understanding the original diabetes dataset.

**Capabilities:**

- Dataset summary statistics.
- Outcome distribution and class balance.
- Missing measurement analysis.
- Record completeness analysis.
- Interactive measurement distributions.
- Correlation heatmaps and scatter plots.
- Outcome-based statistical comparisons.
- Age-group analysis.
- Parallel coordinates visualization.
- Potential outlier analysis.
- Interactive dataset preview.

### 2. Diabetes Prediction

An individual prediction interface powered by the trained Random Forest model.

**Capabilities:**

- Eight numerical measurement inputs.
- Structured input validation.
- Measurement warnings.
- Positive or negative classification.
- Predicted probability visualization.
- Configured decision threshold.
- Automatic prediction saving.
- Personalized PDF report generation.

### 3. What-If Simulator

An interactive simulation environment for exploring how hypothetical measurement changes affect model predictions.

**Capabilities:**

- Manual measurement baseline.
- Saved prediction baseline.
- Interactive measurement sliders.
- Live prediction recalculation.
- Original and simulated result comparison.
- Probability difference analysis.
- Measurement comparison table.
- Simulation reset functionality.
- Downloadable simulation reports.

### 4. Batch Prediction

A scalable prediction interface for processing multiple measurement records simultaneously.

**Capabilities:**

- CSV and Excel file uploads.
- Downloadable file templates.
- File-level and record-level validation.
- Smart Validation for partially valid datasets.
- Processing of up to 5,000 records per batch.
- Detailed validation errors and warnings.
- Interactive prediction result visualizations.
- Searchable and filterable prediction records.
- Persistent batch storage.
- CSV, Excel and PDF exports.

### 5. Prediction History

A database-integrated interface for reviewing previously saved predictions.

**Capabilities:**

- Persistent PostgreSQL storage.
- Individual prediction records.
- Saved batch prediction groups.
- Prediction ID search.
- Classification and source filters.
- Date-range filtering.
- Paginated record tables.
- Detailed measurement inspection.
- Batch-level statistical summaries.
- PDF reports for selected saved predictions and saved batches.

### 6. Model Analytics

An interactive model evaluation environment for understanding classification performance.

**Capabilities:**

- Model performance overview.
- Accuracy, precision, recall and F1 score.
- ROC-AUC evaluation.
- Confusion matrix.
- Prediction breakdown.
- ROC curve.
- Precision-Recall curve.
- Classification report.
- Feature importance analysis.
- Interactive Threshold Laboratory.
- Comprehensive Model Card.

---

## Original Features

Two additional features were designed to extend the functionality of the conventional diabetes prediction system.

### What-If Prediction Simulator

The What-If Simulator allows users to establish an original measurement profile, modify selected measurements and observe the resulting changes in model predictions.

| Capability | Description |
|---|---|
| Baseline Selection | Manual measurements or saved prediction records |
| Interactive Controls | Adjustable numerical measurement sliders |
| Live Inference | Recalculation of predictions as measurements change |
| Comparative Analysis | Original and simulated predictions |
| Probability Difference | Changes expressed in percentage points |
| Measurement Tracking | Identification of modified measurements |
| Reset Functionality | Restoration of original baseline values |
| Report Generation | Downloadable simulation PDF |

The simulator provides an educational demonstration of model sensitivity to input changes without retraining the model or modifying saved prediction records.

The saved prediction selector intentionally retrieves the 50 most recent prediction records to maintain a manageable and responsive selection interface.

Older records remain accessible through Prediction History.

### Personalized Prediction Report Generator

The report generation system converts application results into structured, downloadable PDF documents.

| Report Type | Application Module |
|---|---|
| Individual Prediction Report | Diabetes Prediction |
| What-If Simulation Report | What-If Simulator |
| Batch Prediction Report | Batch Prediction |
| Saved Prediction Report | Prediction History |
| Saved Batch Report | Prediction History |

Reports include relevant combinations of:

- Prediction metadata.
- Input measurements.
- Classification results.
- Probability visualizations.
- Comparative analysis.
- Model information.
- Validation information.
- Structured tables.
- Application branding.
- Page numbering.
- Educational disclaimers.

The reporting system uses a centralized, reusable ReportLab implementation.

---

## Application Screenshots

Explore the six integrated modules of UODA DiaML through the deployed application interface.

**[Launch Live Application](https://uoda-diaml.streamlit.app/)**

Click any screenshot to view it in full resolution.

<table>
<tr>
<td width="50%" align="center" valign="top">
<h3>Diabetes Analytics Dashboard</h3>
<a href="assets/screenshots/dashboard.png">
<img src="assets/screenshots/dashboard.png" width="100%" alt="Diabetes Analytics Dashboard">
</a>
<p>Exploratory data analysis, dataset statistics and data quality assessment.</p>
</td>
<td width="50%" align="center" valign="top">
<h3>Diabetes Prediction</h3>
<a href="assets/screenshots/prediction.png">
<img src="assets/screenshots/prediction.png" width="100%" alt="Diabetes Prediction">
</a>
<p>Individual prediction using eight numerical health measurements.</p>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<h3>What-If Simulator</h3>
<a href="assets/screenshots/what_if.png">
<img src="assets/screenshots/what_if.png" width="100%" alt="What-If Prediction Simulator">
</a>
<p>Interactive hypothetical measurement simulation and prediction comparison.</p>
</td>
<td width="50%" align="center" valign="top">
<h3>Batch Prediction</h3>
<a href="assets/screenshots/batch_prediction.png">
<img src="assets/screenshots/batch_prediction.png" width="100%" alt="Batch Prediction">
</a>
<p>CSV and Excel processing, smart validation and bulk prediction.</p>
</td>
</tr>
<tr>
<td width="50%" align="center" valign="top">
<h3>Prediction History</h3>
<a href="assets/screenshots/history.png">
<img src="assets/screenshots/history.png" width="100%" alt="Prediction History">
</a>
<p>Persistent prediction records, search filters and saved batch management.</p>
</td>
<td width="50%" align="center" valign="top">
<h3>Model Analytics</h3>
<a href="assets/screenshots/model_analytics.png">
<img src="assets/screenshots/model_analytics.png" width="100%" alt="Model Analytics">
</a>
<p>Interactive model evaluation, feature importance and threshold experimentation.</p>
</td>
</tr>
</table>

---

## Technology Stack

### Programming and Application Development

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Jupyter Notebook | Exploratory analysis and model experimentation |
| HTML and CSS | Custom interface styling |

### Machine Learning and Data Processing

| Technology | Purpose |
|---|---|
| Scikit-learn | Preprocessing, model training and evaluation |
| Pandas | Data manipulation and structured data processing |
| NumPy | Numerical computations |
| SciPy | Scientific computing |
| Joblib | Trained model and configuration persistence |

### Data Visualization

| Technology | Purpose |
|---|---|
| Plotly | Interactive analytical visualizations |
| Matplotlib | Statistical and evaluation plots |
| Seaborn | Exploratory statistical visualization |
| Altair | Declarative data visualization support |

### Database and Persistence

| Technology | Purpose |
|---|---|
| PostgreSQL | Persistent prediction storage |
| Supabase | Hosted PostgreSQL infrastructure |
| Psycopg | Python-to-PostgreSQL connectivity |

### Reporting and File Processing

| Technology | Purpose |
|---|---|
| ReportLab | Structured PDF report generation |
| OpenPyXL | Excel file processing and export |
| Pillow | Image processing support |

### Testing and Development Tools

| Technology | Purpose |
|---|---|
| Pytest | Automated software testing |
| Git | Version control |
| GitHub | Repository hosting and team collaboration |
| Conda | Python environment management |
| Visual Studio Code | Application development |

### Cloud Deployment

| Technology | Purpose |
|---|---|
| Streamlit Community Cloud | Public application hosting |
| Supabase Cloud | Remote PostgreSQL database hosting |
| GitHub | Deployment source repository |
| Streamlit Secrets | Secure runtime configuration |

---

## System Architecture

UODA DiaML follows a modular architecture that separates the application interface, machine learning logic, validation, database operations and report generation.

```mermaid
flowchart TD
    U[User] --> A[Streamlit Application]

    A --> D[Dashboard]
    A --> P[Diabetes Prediction]
    A --> W[What-If Simulator]
    A --> B[Batch Prediction]
    A --> H[Prediction History]
    A --> M[Model Analytics]

    D --> DS[(Diabetes Dataset)]
    M --> DS
    M --> ML

    P --> V[Input Validation]
    W --> V
    B --> BV[Batch Validation]

    V --> ML[Machine Learning Pipeline]
    BV --> ML

    ML --> R[Prediction Results]

    R --> DB[Database Repository]
    DB --> PG[(Supabase PostgreSQL)]

    H --> DB
    W --> DB

    R --> PDF[PDF Report Generator]
    H --> PDF

    B --> E[CSV and Excel Exports]
```

### Architectural Layers

| Layer | Responsibility |
|---|---|
| Presentation Layer | Streamlit pages, navigation and user interaction |
| Validation Layer | Measurement and uploaded file validation |
| Machine Learning Layer | Preprocessing, inference and evaluation |
| Data Access Layer | Database connections and repository operations |
| Persistence Layer | Dataset, trained models and prediction records |
| Reporting Layer | PDF, CSV and Excel generation |
| Testing Layer | Automated validation and regression testing |
| Deployment Layer | Cloud hosting and runtime configuration |

For a detailed architectural explanation, refer to the [System Architecture Documentation](docs/system_architecture.md).

---

## Dataset

The project uses the **Pima Indians Diabetes dataset**, a commonly used dataset for supervised binary classification.

### Dataset Summary

| Property | Value |
|---|---|
| Dataset | Pima Indians Diabetes |
| Total Observations | 768 |
| Input Features | 8 |
| Target Variable | Outcome |
| Classification Type | Binary Classification |
| Negative Records | 500 |
| Positive Records | 268 |
| Training Records | 614 |
| Testing Records | 154 |

### Target Distribution

| Outcome | Description | Records | Percentage |
|---|---|---:|---:|
| 0 | Negative | 500 | 65.10% |
| 1 | Positive | 268 | 34.90% |

### Input Features

| Feature | Description |
|---|---|
| Pregnancies | Number of pregnancies |
| Glucose | Plasma glucose concentration |
| BloodPressure | Diastolic blood pressure |
| SkinThickness | Triceps skinfold thickness |
| Insulin | Two-hour serum insulin concentration |
| BMI | Body mass index |
| DiabetesPedigreeFunction | Dataset-derived diabetes pedigree indicator |
| Age | Participant age in years |

The dataset is stored in [`data/diabetes.csv`](data/diabetes.csv).

The original dataset represents a specific study population and is not representative of every demographic group.

---

## Machine Learning Pipeline

### Workflow

```mermaid
flowchart LR
    A[Dataset] --> B[Exploratory Analysis]
    B --> C[Data Preparation]
    C --> D[Train-Test Split]
    D --> E[Preprocessing Pipeline]
    E --> F[Model Training]
    F --> G[Hyperparameter Tuning]
    G --> H[Model Evaluation]
    H --> I[Model Selection]
    I --> J[Saved Pipeline]
    J --> K[Application Inference]
```

### 1. Exploratory Data Analysis

The dataset was investigated using:

- Descriptive statistics.
- Outcome distribution analysis.
- Missing measurement analysis.
- Feature distributions.
- Correlation analysis.
- Outcome-based comparisons.
- Potential outlier identification.

### 2. Data Preprocessing

Invalid zero placeholders were treated as missing values for the following measurements:

- Glucose.
- BloodPressure.
- SkinThickness.
- Insulin.
- BMI.

Median imputation was incorporated into the preprocessing pipeline.

Feature scaling was applied where appropriate for the evaluated algorithms.

The selected Random Forest pipeline does not require feature scaling.

Preprocessing is integrated with the trained model to maintain consistency between training and application inference.

### 3. Train-Test Split

The dataset was divided using an 80:20 stratified train-test split.

| Partition | Records |
|---|---:|
| Training Set | 614 |
| Testing Set | 154 |
| Total | 768 |

A fixed random state of 42 was used for reproducibility.

### 4. Model Training and Comparison

Three supervised machine learning algorithms were evaluated.

| Algorithm | Best Cross-Validation F1 Score |
|---|---:|
| Logistic Regression | 0.6823 |
| Support Vector Machine | 0.6902 |
| Random Forest | **0.6980** |

Random Forest was selected based on its cross-validation F1 performance.

### 5. Selected Model Configuration

| Parameter | Selected Value |
|---|---|
| Algorithm | Random Forest Classifier |
| Number of Estimators | 100 |
| Maximum Depth | 5 |
| Minimum Samples Split | 5 |
| Minimum Samples Leaf | 1 |
| Class Weight | Balanced |
| Random State | 42 |
| Positive Class | 1 |
| Decision Threshold | 0.40 |

### 6. Model Persistence

The trained preprocessing and classification pipeline is stored using Joblib.

| Artifact | Purpose |
|---|---|
| `random_forest_pipeline.joblib` | Trained preprocessing and classification pipeline |
| `model_config.joblib` | Model configuration, feature order and threshold |

The application loads these saved artifacts during inference instead of retraining the model for every prediction.

Detailed methodology is available in the [Machine Learning Pipeline Documentation](docs/ml_pipeline.md).

---

## Model Performance

The selected Random Forest model was evaluated using the held-out test partition containing 154 records.

### Evaluation Metrics

<div align="center">

| Metric | Result |
|:---|:---:|
| Accuracy | **72.73%** |
| Precision | **57.32%** |
| Recall | **87.04%** |
| F1 Score | **69.12%** |
| ROC-AUC | **82.20%** |

</div>

### Confusion Matrix

<div align="center">

| Actual / Predicted | Negative | Positive |
|:---|:---:|:---:|
| Actual Negative | 65 | 35 |
| Actual Positive | 7 | 47 |

</div>

| Classification Result | Count |
|---|---:|
| True Negatives | 65 |
| False Positives | 35 |
| False Negatives | 7 |
| True Positives | 47 |
| Total | 154 |

### Performance Interpretation

The selected model demonstrates relatively high recall, identifying 47 of the 54 positive records in the test partition.

However, the model also produces false-positive classifications, resulting in lower precision.

The F1 score provides a combined measure of precision and recall, while ROC-AUC describes the model's ability to distinguish between the two outcome classes across classification thresholds.

These results describe performance on the project's test partition and do not establish clinical diagnostic reliability.

### Decision Threshold

The deployed model uses a classification threshold of **0.40**.

```text
Probability >= 0.40  →  Predicted Positive
Probability <  0.40  →  Predicted Negative
```

The Model Analytics module includes an interactive Threshold Laboratory for exploring alternative classification thresholds without modifying the deployed model configuration.

---

## Input Measurements

The application requires eight numerical measurements for individual prediction and simulation.

| Measurement | Unit | Minimum | Maximum |
|---|---|---:|---:|
| Pregnancies | Count | 0 | 20 |
| Glucose | mg/dL | 1 | 600 |
| Blood Pressure | mmHg | 1 | 200 |
| Skin Thickness | mm | 1 | 150 |
| Insulin | µU/mL | 1 | 1500 |
| BMI | kg/m² | 5 | 100 |
| Diabetes Pedigree Function | Numerical Score | 0 | 5 |
| Age | Years | 21 | 120 |

The application distinguishes between blocking validation errors and non-blocking measurement warnings.

These boundaries are software validation rules, not medically established healthy measurement ranges.

---

## Project Structure

```text
UODA-DiaML/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── .streamlit/
│   └── config.toml
│
├── assets/
│   ├── logo.png
│   └── screenshots/
│       ├── dashboard.png
│       ├── prediction.png
│       ├── what_if.png
│       ├── batch_prediction.png
│       ├── history.png
│       └── model_analytics.png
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
│   └── diabetes.csv
│
├── database/
│   ├── __init__.py
│   ├── connection.py
│   └── repository.py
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
│   ├── model_config.joblib
│   └── random_forest_pipeline.joblib
│
├── notebooks/
│   ├── 01_dataset_exploration.ipynb
│   ├── 02_data_preprocessing.ipynb
│   └── 03_model_training.ipynb
│
├── pages/
│   ├── __init__.py
│   ├── dashboard.py
│   ├── prediction.py
│   ├── what_if.py
│   ├── batch_prediction.py
│   ├── history.py
│   └── model_analytics.py
│
├── tests/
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
│   └── test_report_preview.py
│
└── docs/
    ├── system_architecture.md
    ├── ml_pipeline.md
    ├── data_analytics.md
    ├── application_development.md
    ├── what_if_simulator.md
    ├── batch_prediction.md
    ├── database_integration.md
    ├── report_generation.md
    ├── testing_report.md
    ├── user_guide.md
    └── deployment_guide.md
```

### Directory Responsibilities

| Directory | Responsibility |
|---|---|
| `assets/` | Application branding, screenshots and visual resources |
| `components/` | Reusable application components and utilities |
| `data/` | Original dataset |
| `database/` | PostgreSQL connectivity and repository operations |
| `ml/` | Machine learning preprocessing, training and inference |
| `models/` | Persisted trained model artifacts |
| `notebooks/` | Exploratory analysis and model experimentation |
| `pages/` | Streamlit application interfaces |
| `tests/` | Automated software tests and report preview utilities |
| `docs/` | Technical documentation and user guides |
| `.streamlit/` | Streamlit application configuration |

Local secrets, generated caches and environment-specific files are excluded from the repository.

---

## Installation and Setup

The deployed application can be accessed directly without installing any software:

**[Open UODA DiaML](https://uoda-diaml.streamlit.app/)**

The following instructions are intended for developers who want to run the application locally.

### Prerequisites

Ensure the following tools are available:

- Python 3.11.
- Git.
- Conda or another Python environment manager.
- A PostgreSQL database for persistent prediction storage.
- A modern web browser.

### 1. Clone the Repository

```bash
git clone https://github.com/mustabyte/UODA-DiaML.git
cd UODA-DiaML
```

### 2. Create a Python Environment

Using Conda:

```bash
conda create -n uoda-diaml python=3.11.18 -y
conda activate uoda-diaml
```

Alternatively, using Python's built-in virtual environment with Python 3.11:

```bash
python -m venv .venv
```

Activate the environment on Linux or macOS:

```bash
source .venv/bin/activate
```

Activate the environment on Windows PowerShell:

```powershell
.venv\Scripts\Activate.ps1
```

### 3. Install Dependencies

```bash
python -m pip install -r requirements.txt
```

Verify dependency consistency:

```bash
python -m pip check
```

The supplied dependency versions should be preserved to maintain compatibility with the saved machine learning artifacts.

### 4. Configure the Database

UODA DiaML uses PostgreSQL hosted through Supabase for persistent prediction storage.

Before enabling database-dependent functionality, configure a PostgreSQL database using the schema described in the [Database Integration Documentation](docs/database_integration.md).

Create the following local configuration file:

```text
.streamlit/secrets.toml
```

Add the appropriate database connection credentials:

```toml
[database]
host = "YOUR_DATABASE_HOST"
port = 5432
dbname = "postgres"
user = "YOUR_DATABASE_USER"
password = "YOUR_DATABASE_PASSWORD"
sslmode = "require"
```

Replace the placeholders with valid database connection information.

The database user must have the appropriate permissions for the application's repository operations.

> Never commit database credentials, passwords or the `secrets.toml` file to GitHub.

### 5. Verify Required Resources

Ensure the following resources are available:

```text
data/diabetes.csv
models/random_forest_pipeline.joblib
models/model_config.joblib
assets/logo.png
```

The supplied trained model artifacts allow the application to generate predictions without requiring model retraining.

### 6. Run the Application

```bash
streamlit run app.py
```

Open the local application address:

```text
http://localhost:8501
```

The Dashboard will open as the default application page.

---

## Cloud Deployment

UODA DiaML is deployed using Streamlit Community Cloud, with Supabase providing persistent PostgreSQL database infrastructure.

<div align="center">

[![Launch Application](https://img.shields.io/badge/Launch-UODA_DiaML-0D9488?style=for-the-badge&logo=streamlit&logoColor=white)](https://uoda-diaml.streamlit.app/)

</div>

### Deployment Configuration

| Property | Configuration |
|---|---|
| Hosting Platform | Streamlit Community Cloud |
| Source Repository | `mustabyte/UODA-DiaML` |
| Deployment Branch | `main` |
| Application Entry Point | `app.py` |
| Python Version | 3.11 |
| Database Provider | Supabase |
| Database Engine | PostgreSQL |
| Application Visibility | Public |
| Deployment Date | December 1, 2026 |
| Deployment Status | Successfully Deployed |
| Functional Verification | Completed |

### Deployment Architecture

```mermaid
flowchart TD
    U[Web Browser] --> SC[Streamlit Community Cloud]

    GH[GitHub Repository] --> SC

    SC --> APP[UODA DiaML Application]

    APP --> ML[Saved Machine Learning Pipeline]
    APP --> DS[Diabetes Dataset]
    APP --> RP[Report Generation]
    APP --> DB[Database Repository]

    SEC[Streamlit Secrets] --> DB

    DB --> PG[(Supabase PostgreSQL)]
```

### Deployment Process

The deployment process involved:

1. Preparing the application repository.
2. Verifying the required model artifacts and dataset.
3. Checking dependency consistency.
4. Running the complete automated regression test suite.
5. Configuring the Streamlit Community Cloud application.
6. Selecting Python 3.11 as the deployment runtime.
7. Configuring database credentials through Streamlit Secrets.
8. Deploying the application from the main branch.
9. Verifying database connectivity.
10. Testing all six application modules on the deployed environment.

### Runtime Configuration

Application dependencies are installed using `requirements.txt`.

The Streamlit application configuration is loaded from `.streamlit/config.toml`.

Database credentials are provided through Streamlit Community Cloud Secrets rather than being included in the public GitHub repository.

The hosted application uses the saved Random Forest pipeline for inference and does not require model retraining during deployment.

### Deployment Verification

The following functionality was manually verified after deployment:

| Application Component | Verification Status |
|---|---|
| Dashboard | Passed |
| Dataset Explorer | Passed |
| Individual Prediction | Passed |
| Automatic Prediction Saving | Passed |
| What-If Simulator | Passed |
| Saved Prediction Baseline | Passed |
| Batch File Validation | Passed |
| Batch Prediction | Passed |
| Batch Database Saving | Passed |
| Prediction History | Passed |
| Saved Batch Retrieval | Passed |
| PDF Report Generation | Passed |
| CSV and Excel Exports | Passed |
| Model Analytics | Passed |
| Threshold Laboratory | Passed |
| Public Application Access | Passed |

For detailed deployment instructions, runtime configuration, verification results and maintenance procedures, refer to the [Deployment Guide](docs/deployment_guide.md).
---

## Application Usage

### Individual Prediction

1. Open the Diabetes Prediction page.
2. Enter all eight required measurements.
3. Generate a prediction.
4. Review the classification and probability.
5. Verify the database saving confirmation.
6. Download the PDF report if required.

### What-If Simulation

1. Open the What-If Simulator.
2. Select a manual or saved prediction baseline.
3. Establish the original measurements.
4. Modify selected measurements.
5. Compare the original and simulated predictions.
6. Download the simulation report.

The saved prediction baseline selector provides access to the 50 most recent saved predictions.

Simulated results do not automatically modify or replace the original saved prediction records.

### Batch Prediction

1. Open the Batch Prediction page.
2. Download a CSV or Excel template.
3. Prepare the measurement records.
4. Upload the completed file.
5. Review validation results.
6. Generate predictions for valid records.
7. Save the batch or export the results.

The application supports CSV and XLSX files with a maximum upload size of 5 MB and a maximum of 5,000 records per batch.

### Prediction History

1. Open Prediction History.
2. Select the desired history view.
3. Apply search and filtering controls.
4. Select an individual prediction or saved batch.
5. Review detailed prediction information.
6. Generate available PDF reports.

### Model Analytics

1. Open Model Analytics.
2. Review the model overview.
3. Explore evaluation metrics and charts.
4. Inspect feature importance.
5. Experiment with alternative classification thresholds.
6. Review the Model Card.

For complete operating instructions, refer to the [User Guide](docs/user_guide.md).

---

## Database Integration

The application uses a hosted PostgreSQL database to preserve prediction records beyond individual application sessions.

### Stored Information

Successfully saved prediction records include:

- Unique prediction identifier.
- Eight input measurements.
- Predicted probability.
- Prediction classification.
- Decision threshold.
- Model name and version.
- Prediction timestamp.
- Prediction source.
- Batch identifier, when applicable.
- Original batch file row number, when applicable.

### Persistence Behavior

| Application Operation | Storage Behavior |
|---|---|
| Individual Prediction | Automatic database save attempt |
| Batch Prediction | Explicit user-controlled saving |
| What-If Simulation | Temporary session-based comparison |
| Dataset Exploration | Read-only analysis |
| Threshold Experimentation | Temporary analytical operation |

The database integration includes parameterized queries, structured repository functions, transaction handling and duplicate batch-saving safeguards.

### Database Security

Database connection credentials are maintained separately from the application source code.

The deployed application retrieves its database configuration through Streamlit Secrets.

The database integration uses restricted application-level database permissions and encrypted database connections.

Individual user authentication is not implemented in the current version. Prediction History is shared among application visitors.

Only fictional or synthetic demonstration data should be submitted to the publicly accessible application.

For database architecture, schema and configuration details, refer to the [Database Integration Documentation](docs/database_integration.md).

---

## Testing and Quality Assurance

The project includes automated testing and manual functional verification across its major components.

### Automated Testing Coverage

| Test Category | Coverage |
|---|---|
| Preprocessing | Dataset preparation and validation |
| Machine Learning Pipeline | Model loading and inference |
| Model Evaluation | Classification metrics and evaluation behavior |
| Individual Prediction | Input preparation and prediction functionality |
| Data Analytics | Statistical calculations and data quality |
| Charts | Visualization generation |
| Batch Validation | File and measurement validation |
| Batch File Processing | CSV and Excel handling |
| Batch Prediction | Model compatibility and batch inference |
| Report Generation | PDF generation and report validation |

### Recorded Regression Test Results

<div align="center">

![Tests](https://img.shields.io/badge/Tests-365_Passed-success?style=for-the-badge)
![Subtests](https://img.shields.io/badge/Subtests-16_Passed-success?style=for-the-badge)
![Failures](https://img.shields.io/badge/Failures-0-success?style=for-the-badge)

| Test Result | Count |
|:---|:---:|
| Passed Tests | **365** |
| Passed Subtests | **16** |
| Failed Tests | **0** |
| Execution Time | **10.83 seconds** |

</div>

These results were confirmed during the final local regression test run on December 1, 2026.

### Final Verification Environment

| Property | Value |
|---|---|
| Python Version | 3.11.18 |
| Environment Manager | Conda |
| Environment Name | `uoda-diaml` |
| Testing Framework | Pytest |
| Dependency Consistency | No broken requirements found |
| Regression Test Status | Passed |
| Cloud Functional Testing | Passed |

### Running the Test Suite

From the project root directory:

```bash
python -m pytest tests/ -q
```

For more detailed test output:

```bash
python -m pytest tests/ -v
```

### Manual Functional Verification

Manual testing covered:

- Application navigation.
- Dashboard filters and visualizations.
- Individual prediction.
- Input validation and warnings.
- What-If simulation and reset behavior.
- CSV and Excel batch processing.
- Smart Validation.
- Database saving and retrieval.
- Prediction history filtering.
- Report generation and downloads.
- Model Analytics interaction.
- Threshold experimentation.
- Dark and light application appearance.
- Public cloud deployment.

All major application modules were manually verified in the deployed environment.

Detailed testing methodology and recorded results are available in the [Testing Report](docs/testing_report.md).

---

## Documentation

The repository includes dedicated documentation covering the application's architecture, implementation, machine learning methodology and operational workflows.

| Document | Description |
|---|---|
| [System Architecture](docs/system_architecture.md) | Overall architecture, system layers and component integration |
| [Machine Learning Pipeline](docs/ml_pipeline.md) | Preprocessing, training, optimization and evaluation |
| [Data Analytics](docs/data_analytics.md) | Exploratory analysis, statistical methods and visualization |
| [Application Development](docs/application_development.md) | Streamlit architecture, interface and application development |
| [What-If Simulator](docs/what_if_simulator.md) | Baseline management, simulation logic and comparison |
| [Batch Prediction](docs/batch_prediction.md) | File processing, validation, inference and exports |
| [Database Integration](docs/database_integration.md) | Database schema, connectivity and persistence |
| [Report Generation](docs/report_generation.md) | PDF architecture, report types and generation workflows |
| [Testing Report](docs/testing_report.md) | Automated testing, functional verification and results |
| [User Guide](docs/user_guide.md) | Complete instructions for operating the application |
| [Deployment Guide](docs/deployment_guide.md) | Environment configuration, cloud deployment, verification and maintenance |

---

## Project Team

<div align="center">

### Group 6

Department of Computer Science and Engineering

University of Development Alternative (UODA)

</div>

<table>
<tr>
<td align="center" width="33%">

<a href="https://github.com/mustabyte">
<img src="https://github.com/mustabyte.png?size=150" width="110" alt="Mustabshera Binte Junayed">
</a>

**Mustabshera Binte Junayed**

Project Architecture & Application Development

[GitHub](https://github.com/mustabyte)

</td>
<td align="center" width="33%">

<a href="https://github.com/byrafid">
<img src="https://github.com/byrafid.png?size=150" width="110" alt="Mehedi Hasan Rafid">
</a>

**Mehedi Hasan Rafid**

Machine Learning & Model Evaluation

[GitHub](https://github.com/byrafid)

</td>
<td align="center" width="33%">

<a href="https://github.com/mraquibrahman0">
<img src="https://github.com/mraquibrahman0.png?size=150" width="110" alt="M Raquib Rahman">
</a>

**M Raquib Rahman**

Data Analytics & Batch Prediction

[GitHub](https://github.com/mraquibrahman0)

</td>
</tr>
</table>

### Team Contributions

#### Mustabshera Binte Junayed

- Project planning and system architecture.
- Machine learning pipeline development and integration.
- Model selection and optimization.
- Streamlit application development.
- User interface and user experience design.
- Dark and light theme configuration.
- Individual diabetes prediction interface.
- What-If Prediction Simulator.
- Database integration and prediction history.
- Personalized PDF report generation.
- System integration and technical documentation.
- Cloud deployment and final optimization.

#### Mehedi Hasan Rafid

- Dataset collection and preparation.
- Data cleaning and preprocessing.
- Feature preparation and missing measurement handling.
- Machine learning model training and comparison.
- Hyperparameter tuning and optimization.
- Model evaluation and performance analysis.
- Confusion matrix and classification metrics.
- ROC and Precision-Recall analysis.
- Feature importance analysis.
- Model persistence.
- Preprocessing and evaluation testing.
- Machine learning documentation.

#### M Raquib Rahman

- Exploratory data analysis.
- Dashboard statistics and visualizations.
- Interactive dataset exploration.
- CSV and Excel batch prediction.
- File processing and data quality validation.
- Batch inference reliability improvements.
- Statistical analysis and chart testing.
- Automated testing and error handling.
- Data analytics documentation.
- Batch prediction documentation.
- Software testing documentation.
- Presentation preparation.

The project was developed collaboratively, with shared responsibilities across implementation, integration, testing and documentation.

---

## Limitations

UODA DiaML has several important limitations.

### Dataset Limitations

- The dataset contains a relatively small number of observations.
- The original study population is demographically specific.
- The dataset contains missing measurement placeholders.
- The dataset has an imbalanced outcome distribution.

### Machine Learning Limitations

- The model does not achieve perfect classification accuracy.
- False-positive and false-negative predictions remain possible.
- Predicted probabilities are not clinically calibrated risk estimates.
- Model performance has not been independently validated across diverse populations.
- Feature importance does not establish medical causation.
- What-If simulations demonstrate model behavior rather than medical treatment effects.

### Application Limitations

- Database-dependent functionality requires an available PostgreSQL connection.
- Large batch files and reports may require additional processing time.
- Temporary application state may be lost when a session ends.
- Individual user authentication is not implemented.
- Saved prediction history is shared within the connected application database.
- The What-If Simulator saved prediction selector displays only the 50 most recent records.

### Deployment Limitations

- Application availability depends on the hosting platform.
- The hosted application may require initialization after periods of inactivity.
- Database connectivity depends on the availability of the external Supabase service.
- Cloud resource limitations may affect the processing time of large datasets and reports.
- The application is designed for educational demonstrations rather than production healthcare workloads.

The public application must only be used with fictional or synthetic demonstration data.

Confidential patient information must not be entered into the application.

---

## Future Improvements

Potential future development opportunities include:

- Evaluation using larger and more diverse datasets.
- External model validation.
- Probability calibration.
- Additional machine learning algorithms.
- Explainable AI using SHAP or similar methods.
- Individual prediction explanations.
- User authentication and role-based access control.
- Private user-specific prediction history.
- Enhanced database security and auditing.
- Automated continuous integration.
- Improved application accessibility.
- Additional analytical and reporting capabilities.

These improvements represent potential extensions beyond the current academic project scope.

---

## Acknowledgements

The project team acknowledges:

- The Department of Computer Science and Engineering at the University of Development Alternative for academic guidance.
- The contributors and maintainers of the Pima Indians Diabetes dataset.
- The Python and open-source machine learning communities.
- The developers and maintainers of Streamlit, Scikit-learn, Pandas, Plotly, PostgreSQL, Supabase and ReportLab.

Their educational resources, software libraries and development tools contributed to the successful implementation and deployment of this project.

---

## Disclaimer

**UODA DiaML is an educational machine learning project.**

The application is intended for academic demonstrations, software development practice and machine learning exploration.

It is not a clinically validated medical device or diagnostic system.

Predictions, probability estimates, hypothetical simulations, analytical results and generated reports must not be used for medical diagnosis, treatment decisions or professional healthcare assessments.

Medical concerns should always be evaluated by qualified healthcare professionals.

The publicly deployed application does not provide private, user-specific prediction storage. Users must not submit confidential medical records, personally identifiable health information or real patient measurements.

---

<div align="center">

<img src="assets/logo.png" alt="UODA DiaML" width="100">

**UODA DiaML — Diabetes Prediction & Analytics System**

Developed by Group 6

Department of Computer Science and Engineering

University of Development Alternative

**2026**

[Live Application](https://uoda-diaml.streamlit.app/) •
[GitHub Repository](https://github.com/mustabyte/UODA-DiaML) •
[Back to Top](#uoda-diaml)

</div>
