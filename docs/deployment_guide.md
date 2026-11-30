
# Deployment Guide — UODA DiaML

## 1. Overview

UODA DiaML — Diabetes Prediction & Analytics System is deployed as a publicly accessible web application using Streamlit Community Cloud.

The application integrates a trained machine learning pipeline, interactive data analytics, PostgreSQL database connectivity and automated report generation within a cloud-hosted environment.

The deployment architecture allows users to access the complete application through a web browser without installing Python, machine learning libraries or other development dependencies.

### 1.1 Purpose of This Document

This document describes:

- Application deployment architecture.
- Local development environment requirements.
- Dependency installation and management.
- Pre-deployment verification.
- PostgreSQL and Supabase configuration.
- Secure database credential management.
- Streamlit Community Cloud deployment.
- Production environment configuration.
- Post-deployment functional verification.
- Application maintenance and updates.
- Troubleshooting procedures.
- Deployment security considerations.
- Infrastructure and hosting limitations.

### 1.2 Deployment Information

| Property | Details |
|---|---|
| Application | UODA DiaML |
| Full Name | Diabetes Prediction & Analytics System |
| Target Release | v1.0.0 |
| Hosting Platform | Streamlit Community Cloud |
| Database Provider | Supabase |
| Database Engine | PostgreSQL |
| Source Repository | GitHub |
| Repository Owner | mustabyte |
| Repository Name | UODA-DiaML |
| Deployment Branch | main |
| Application Entry Point | app.py |
| Python Runtime | Python 3.11 |
| Application Visibility | Public |
| Deployment Date | December 1, 2026 |
| Deployment Status | Successfully Deployed |
| Functional Verification | Completed |

### 1.3 Application Resources

| Resource | URL |
|---|---|
| Live Application | [UODA DiaML](https://uoda-diaml.streamlit.app/) |
| Source Repository | [GitHub Repository](https://github.com/mustabyte/UODA-DiaML) |
| Hosting Platform | [Streamlit Community Cloud](https://share.streamlit.io/) |
| Database Platform | [Supabase](https://supabase.com/) |

---

## 2. Deployment Objectives

The deployment process was designed to achieve the following objectives:

- Provide public access to the completed application.
- Eliminate installation requirements for application users.
- Maintain compatibility with the trained machine learning pipeline.
- Preserve prediction records across application sessions.
- Securely manage database credentials.
- Support all six application modules in the hosted environment.
- Enable automated dependency installation.
- Maintain a reproducible deployment configuration.
- Support future application updates through GitHub.
- Preserve the application's educational scope and limitations.

---

## 3. Deployment Architecture

UODA DiaML uses a distributed cloud deployment architecture consisting of three primary infrastructure components:

1. GitHub source repository.
2. Streamlit Community Cloud application hosting.
3. Supabase PostgreSQL database hosting.

### 3.1 Architecture Diagram

```mermaid
flowchart TD
    DEV[Development Environment] --> GH[GitHub Repository]
    GH --> SC[Streamlit Community Cloud]

    U[Application User] --> WEB[Web Browser]
    WEB --> SC

    SC --> APP[UODA DiaML Application]

    APP --> DS[(Diabetes Dataset)]
    APP --> ML[Saved Machine Learning Pipeline]
    APP --> VAL[Validation Components]
    APP --> ANA[Analytics Components]
    APP --> REP[Report Generation Components]
    APP --> DB[Database Repository]

    SEC[Streamlit Secrets] --> DB
    DB --> PG[(Supabase PostgreSQL)]
```

### 3.2 Infrastructure Responsibilities

| Component | Responsibility |
|---|---|
| GitHub | Source code storage, version control and deployment source |
| Streamlit Community Cloud | Application execution and public web hosting |
| Supabase | Persistent PostgreSQL database infrastructure |
| Streamlit Secrets | Secure runtime credential configuration |
| Joblib Artifacts | Persisted machine learning pipeline and model configuration |
| Browser | User interaction and application access |

### 3.3 Application Execution Flow

When a user accesses the deployed application:

1. The browser connects to the Streamlit application.
2. Streamlit initializes the application entry point.
3. Application navigation and configuration are loaded.
4. The selected application page is executed.
5. Required datasets, model artifacts and components are loaded.
6. User inputs are processed by the relevant application module.
7. Database operations are performed when required.
8. Results, charts and downloadable reports are presented to the user.

### 3.4 Separation of Responsibilities

Application hosting and database hosting are managed independently.

Streamlit Community Cloud is responsible for executing the Python application.

Supabase is responsible for maintaining persistent prediction records.

GitHub provides the source files required to build and execute the application.

This separation allows the application to be updated or redeployed without automatically deleting existing database records.

---

## 4. Deployment Technology Stack

### 4.1 Application Runtime

| Technology | Purpose |
|---|---|
| Python 3.11 | Application execution |
| Streamlit | Web application framework |
| Streamlit Community Cloud | Hosted execution environment |

### 4.2 Machine Learning and Analytics

| Technology | Purpose |
|---|---|
| Scikit-learn | Model inference and evaluation |
| NumPy | Numerical processing |
| Pandas | Dataset and batch processing |
| SciPy | Scientific computation |
| Joblib | Model artifact loading |
| Plotly | Interactive visualizations |
| Matplotlib | Statistical and report visualizations |
| Seaborn | Statistical visualization |
| Altair | Declarative visualization support |

### 4.3 Database Infrastructure

| Technology | Purpose |
|---|---|
| PostgreSQL | Persistent relational data storage |
| Supabase | Managed PostgreSQL hosting |
| Psycopg | Python database connectivity |
| Streamlit Secrets | Database credential management |

### 4.4 Reporting and File Processing

| Technology | Purpose |
|---|---|
| ReportLab | PDF report generation |
| OpenPyXL | Excel file processing and export |
| Pillow | Image processing support |

### 4.5 Development and Version Control

| Technology | Purpose |
|---|---|
| Conda | Local Python environment management |
| Git | Version control |
| GitHub | Repository hosting and collaboration |
| Pytest | Automated software testing |
| Visual Studio Code | Development environment |

---

## 5. Local Development Environment

### 5.1 Environment Requirements

The application was developed and verified using the following local environment.

| Property | Configuration |
|---|---|
| Operating System | Linux |
| Python Version | 3.11.18 |
| Environment Manager | Conda |
| Environment Name | uoda-diaml |
| Application Framework | Streamlit |
| Testing Framework | Pytest |

The project also underwent development and automated testing in a Windows environment during team collaboration.

### 5.2 Clone the Repository

```bash
git clone https://github.com/mustabyte/UODA-DiaML.git
cd UODA-DiaML
```

### 5.3 Create the Conda Environment

```bash
conda create -n uoda-diaml python=3.11.18 -y
```

Activate the environment:

```bash
conda activate uoda-diaml
```

Verify the Python version:

```bash
python --version
```

Expected local development version:

```text
Python 3.11.18
```

### 5.4 Install Project Dependencies

Install the dependencies defined in the repository:

```bash
python -m pip install -r requirements.txt
```

Verify dependency consistency:

```bash
python -m pip check
```

The expected result is:

```text
No broken requirements found.
```

### 5.5 Alternative Virtual Environment

Developers who do not use Conda may create a standard Python virtual environment using Python 3.11.

```bash
python -m venv .venv
```

Linux or macOS activation:

```bash
source .venv/bin/activate
```

Windows PowerShell activation:

```powershell
.venv\Scripts\Activate.ps1
```

Install the project dependencies:

```bash
python -m pip install -r requirements.txt
```

---

## 6. Dependency Management

### 6.1 Requirements File

The application dependencies are maintained in the root-level file:

```text
requirements.txt
```

Streamlit Community Cloud uses this file to install the packages required by the application.

The dependency file includes the libraries required for:

- Application execution.
- Machine learning inference.
- Statistical analysis.
- Interactive visualizations.
- PostgreSQL connectivity.
- Excel file processing.
- PDF report generation.
- Automated testing.

### 6.2 Dependency Version Compatibility

The saved Random Forest pipeline was created using a specific machine learning environment.

Changing package versions without verification may introduce compatibility problems involving:

- Serialized model artifacts.
- Scikit-learn estimators.
- NumPy numerical representations.
- Pandas data structures.
- Joblib deserialization.
- Visualization components.
- Streamlit application APIs.

The repository's dependency specifications should therefore be preserved unless a change is necessary.

### 6.3 Cross-Platform Dependency Management

The dependency configuration avoids references to machine-specific installation paths.

This allows dependencies to be installed across supported development environments and the cloud-hosted Linux environment.

Local environment paths must not be included in the deployment requirements file.

### 6.4 Dependency Verification

Before deploying or updating the application, execute:

```bash
python -m pip check
```

Then run the automated regression tests:

```bash
python -m pytest tests/ -q
```

Dependency changes should only be accepted after confirming that the application and saved model artifacts remain compatible.

---

## 7. Required Deployment Resources

The application requires several resources to be available within the GitHub repository.

### 7.1 Essential Files

| File | Purpose |
|---|---|
| `app.py` | Main application entry point |
| `requirements.txt` | Python dependency installation |
| `.streamlit/config.toml` | Application appearance and Streamlit configuration |
| `assets/logo.png` | Application branding |
| `data/diabetes.csv` | Original diabetes dataset |
| `models/random_forest_pipeline.joblib` | Trained preprocessing and classification pipeline |
| `models/model_config.joblib` | Model configuration and decision threshold |

### 7.2 Essential Directories

| Directory | Purpose |
|---|---|
| `pages/` | Application page implementations |
| `components/` | Reusable application utilities |
| `ml/` | Machine learning operations |
| `database/` | Database connectivity and repository operations |
| `models/` | Persisted model artifacts |
| `data/` | Dataset resources |
| `assets/` | Application branding and screenshots |

### 7.3 Verify Tracked Resources

The following command verifies that the essential deployment resources are tracked by Git:

```bash
git ls-files app.py requirements.txt data/diabetes.csv models/ assets/logo.png .streamlit/config.toml
```

The output should include:

```text
.streamlit/config.toml
app.py
assets/logo.png
data/diabetes.csv
models/model_config.joblib
models/random_forest_pipeline.joblib
requirements.txt
```

Missing resources must be restored before deployment.

### 7.4 Model Artifact Requirements

The application loads its trained Random Forest pipeline from:

```text
models/random_forest_pipeline.joblib
```

The associated model configuration is loaded from:

```text
models/model_config.joblib
```

The deployed application does not require model retraining during startup.

The saved artifacts provide the trained preprocessing pipeline, classification model and associated inference configuration.

Only trusted model artifacts from the project repository should be loaded.

---

## 8. Streamlit Application Configuration

### 8.1 Application Entry Point

The main application entry point is:

```text
app.py
```

The entry point is responsible for:

- Configuring the application page.
- Initializing application navigation.
- Loading application branding.
- Defining the six application pages.
- Displaying the navigation sidebar.
- Displaying the educational-use disclaimer.
- Executing the selected application page.

### 8.2 Application Navigation

The deployed application contains six primary pages.

| Page | Source File |
|---|---|
| Dashboard | `pages/dashboard.py` |
| Diabetes Prediction | `pages/prediction.py` |
| What-If Simulator | `pages/what_if.py` |
| Batch Prediction | `pages/batch_prediction.py` |
| Prediction History | `pages/history.py` |
| Model Analytics | `pages/model_analytics.py` |

The Dashboard is configured as the default application page.

### 8.3 Streamlit Configuration File

Application appearance is configured through:

```text
.streamlit/config.toml
```

The configuration defines:

- Default application theme.
- Dark-mode color palette.
- Light-mode color palette.
- Sidebar appearance.
- Typography.
- Streamlit toolbar behavior.

### 8.4 Theme Configuration

The application uses dark mode as its default appearance.

The dark theme uses a combination of deep navy backgrounds, lighter component surfaces and teal accents.

The light theme uses lighter backgrounds, dark text and corresponding teal accents.

Both themes are configured within the same Streamlit configuration file.

### 8.5 Configuration Portability

The Streamlit configuration is included in the GitHub repository.

Consequently, the deployed application can use the same appearance configuration as the local development environment.

Database credentials are maintained separately and are not included in `config.toml`.

---

## 9. Supabase Database Infrastructure

### 9.1 Database Purpose

UODA DiaML uses PostgreSQL to preserve prediction records beyond individual application sessions.

The database supports:

- Individual prediction storage.
- Batch prediction storage.
- Prediction history retrieval.
- Saved prediction baseline retrieval.
- Saved batch grouping.
- Prediction filtering and searching.
- Historical report generation.

### 9.2 Hosted Database

Supabase provides the managed PostgreSQL infrastructure used by the application.

The database operates independently from the Streamlit hosting environment.

This allows prediction records to remain available after:

- Browser refreshes.
- Application session termination.
- Streamlit application restarts.
- Application redeployment.

Database persistence remains subject to the availability and configuration of the Supabase project.

### 9.3 Database Schema

The prediction storage schema maintains information including:

- Unique prediction identifier.
- Eight input measurements.
- Predicted probability.
- Prediction classification.
- Decision threshold.
- Model name.
- Model version.
- Creation timestamp.
- Prediction source.
- Batch identifier.
- Original batch file row number.

Detailed schema definitions and database implementation information are available in the [Database Integration Documentation](database_integration.md).

### 9.4 Database Connection Layer

Database connectivity is implemented in:

```text
database/connection.py
```

This module establishes PostgreSQL connections using Psycopg and database credentials supplied through Streamlit Secrets.

### 9.5 Database Repository Layer

Database operations are implemented in:

```text
database/repository.py
```

The repository layer separates database queries from application interface logic.

It supports structured operations for:

- Saving individual predictions.
- Saving batch predictions.
- Retrieving prediction records.
- Counting prediction records.
- Retrieving individual records by identifier.
- Retrieving saved batch information.
- Applying prediction history filters.

### 9.6 Database Connection Configuration

The deployed application uses the existing Supabase PostgreSQL database configured during local development.

A Supabase session-pooler connection is used with the appropriate database host, port, database name, user and password.

The connection configuration requires encrypted database communication through the configured SSL mode.

The actual database hostname, username and password are not published in this documentation.

### 9.7 Database Permissions

The application uses a restricted database role rather than relying on unrestricted administrative credentials.

Database permissions should be limited to the operations required by the application.

Database access policies and repository-level safeguards contribute to controlled application access.

These controls do not provide individual application-user authentication.

---

## 10. Secure Credential Management

### 10.1 Credential Separation

Database credentials must remain separate from the application's public source code.

The application retrieves its database configuration from Streamlit Secrets.

Credentials must not be embedded directly within:

- Python source files.
- Jupyter notebooks.
- README documentation.
- Screenshots.
- Git commit messages.
- Public deployment logs.
- Generated reports.

### 10.2 Local Secrets Configuration

For local development, database credentials are stored in:

```text
.streamlit/secrets.toml
```

Create the file if it does not already exist.

Use the following configuration structure:

```toml
[database]
host = "YOUR_DATABASE_HOST"
port = 5432
dbname = "postgres"
user = "YOUR_DATABASE_USER"
password = "YOUR_DATABASE_PASSWORD"
sslmode = "require"
```

Replace the placeholders with the actual connection details for the configured database.

The example contains placeholders only and cannot establish a working database connection without valid credentials.

### 10.3 Git Ignore Configuration

The local secrets file must be excluded from version control.

The repository's `.gitignore` should include:

```gitignore
.streamlit/secrets.toml
```

Verify that Git ignores the file:

```bash
git check-ignore .streamlit/secrets.toml
```

Expected output:

```text
.streamlit/secrets.toml
```

### 10.4 Verify That Secrets Are Not Tracked

Execute:

```bash
git ls-files .streamlit/secrets.toml
```

The command should return no output.

A file being listed in `.gitignore` does not automatically remove it from Git tracking if it was previously committed.

Both checks are therefore necessary.

### 10.5 Cloud Secrets Configuration

Streamlit Community Cloud provides a separate Secrets configuration interface.

The contents of the working local `secrets.toml` file can be transferred into this interface.

The hosted application can then access the same configuration structure without requiring the local secrets file to be included in GitHub.

### 10.6 Credential Rotation

If database credentials become exposed:

1. Revoke or rotate the affected database credentials.
2. Update the local secrets configuration.
3. Update Streamlit Community Cloud Secrets.
4. Restart or reboot the application if necessary.
5. Verify database connectivity.
6. Investigate and remove exposed credentials from public resources.

Removing an exposed credential from the latest Git commit does not invalidate the credential or remove it from historical commits.

Credential rotation is therefore essential following accidental exposure.

---

## 11. Pre-Deployment Verification

Before deploying UODA DiaML, a final local verification procedure was completed.

### 11.1 Repository Synchronization

Verify the current repository status:

```bash
git status
```

The main branch should be synchronized with the remote repository.

Required application files must be committed and pushed before deployment.

### 11.2 Python Runtime Verification

Activate the development environment:

```bash
conda activate uoda-diaml
```

Check the Python version:

```bash
python --version
```

The verified local Python version was:

```text
Python 3.11.18
```

### 11.3 Dependency Verification

```bash
python -m pip check
```

The dependency consistency check completed successfully.

### 11.4 Required Resource Verification

The dataset, trained model artifacts, application logo, dependency file and Streamlit configuration were verified as tracked repository resources.

### 11.5 Secrets Protection Verification

The local secrets file was confirmed to be ignored by Git and was not tracked in the repository.

### 11.6 Final Regression Testing

The complete automated test suite was executed using:

```bash
python -m pytest tests/ -q
```

### 11.7 Recorded Test Results

| Verification Metric | Result |
|---|---:|
| Passed Tests | 365 |
| Passed Subtests | 16 |
| Failed Tests | 0 |
| Execution Time | 10.83 seconds |
| Dependency Consistency | Passed |
| Required Resources | Verified |
| Secrets Protection | Verified |

The final local regression test run was completed on December 1, 2026.

### 11.8 Pre-Deployment Summary

| Verification Item | Status |
|---|---|
| GitHub repository synchronization | Passed |
| Python version compatibility | Passed |
| Dependency consistency | Passed |
| Dataset availability | Passed |
| Trained model availability | Passed |
| Model configuration availability | Passed |
| Application branding availability | Passed |
| Streamlit configuration availability | Passed |
| Database secrets protection | Passed |
| Automated regression testing | Passed |

The application was considered ready for cloud deployment after completing these checks.

---

## 12. Local Application Execution

Before cloud deployment, the application can be launched locally.

### 12.1 Start the Application

From the project root directory:

```bash
conda activate uoda-diaml
streamlit run app.py
```

### 12.2 Access the Application

The local application is typically available at:

```text
http://localhost:8501
```

### 12.3 Local Functional Verification

Before deployment, verify that:

- The Dashboard loads successfully.
- The navigation sidebar displays all six pages.
- Individual predictions can be generated.
- Database-dependent functionality operates correctly.
- What-If simulations can be performed.
- Batch files can be processed.
- Prediction history can be retrieved.
- PDF reports can be downloaded.
- Model Analytics visualizations are available.

### 12.4 Local Database Requirements

Database-dependent features require a valid database configuration.

The local secrets file must contain working credentials for the intended PostgreSQL database.

For development and testing, synthetic demonstration records should be used.

---

## 13. Streamlit Community Cloud Deployment

### 13.1 Hosting Platform Selection

Streamlit Community Cloud was selected because it provides a deployment environment designed for Streamlit applications.

The platform supports:

- GitHub repository integration.
- Automated dependency installation.
- Configurable Python runtimes.
- Public application URLs.
- Secure application secrets.
- Application management.
- Deployment logs.
- Repository-based application updates.

### 13.2 Access Streamlit Community Cloud

Open:

```text
https://share.streamlit.io/
```

Sign in using the GitHub account associated with the project repository.

For UODA DiaML, the deployment was performed using the repository owner's GitHub account.

### 13.3 Create a New Application

From the Streamlit Community Cloud dashboard:

1. Select **Create app**.
2. Choose the option to deploy an existing GitHub repository.
3. Select or enter the project repository.
4. Select the deployment branch.
5. Specify the application entry point.
6. Configure the preferred application subdomain.

### 13.4 Repository Configuration

The following configuration was used for UODA DiaML.

| Configuration Field | Value |
|---|---|
| Repository | mustabyte/UODA-DiaML |
| Branch | main |
| Main File Path | app.py |
| App Subdomain | uoda-diaml |

The selected application subdomain was available during deployment.

### 13.5 Advanced Settings

Before deploying, open **Advanced settings**.

The advanced configuration allows the Python runtime and application secrets to be specified.

### 13.6 Python Runtime Selection

Select:

```text
Python 3.11
```

The local development environment uses Python 3.11.18.

The cloud deployment specifies the Python 3.11 runtime family rather than requiring the same exact patch version.

### 13.7 Database Secrets Configuration

Within Advanced settings, locate the Secrets configuration area.

Transfer the working database configuration using the following structure:

```toml
[database]
host = "YOUR_DATABASE_HOST"
port = 5432
dbname = "postgres"
user = "YOUR_DATABASE_USER"
password = "YOUR_DATABASE_PASSWORD"
sslmode = "require"
```

Use the actual credentials from the existing local configuration.

Do not use the placeholder values shown in this document.

Save the advanced settings before starting deployment.

### 13.8 Start Deployment

After verifying the repository and advanced configuration:

1. Select **Deploy**.
2. Allow Streamlit to retrieve the repository.
3. Wait for dependency installation.
4. Allow the application environment to initialize.
5. Monitor the deployment logs if necessary.
6. Wait for the public application interface to become available.

### 13.9 Deployment Build Process

During deployment, Streamlit Community Cloud performs the following general operations:

```mermaid
flowchart TD
    A[Deployment Request] --> B[Retrieve GitHub Repository]
    B --> C[Initialize Python Environment]
    C --> D[Install Project Dependencies]
    D --> E[Load Streamlit Configuration]
    E --> F[Make Runtime Secrets Available]
    F --> G[Execute app.py]
    G --> H[Initialize Application]
    H --> I[Serve Public Web Application]
```

The application loads the existing model artifacts when required.

Model retraining is not part of the normal deployment startup process.

---

## 14. Final Deployment Configuration

The final deployment used the following configuration.

| Property | Value |
|---|---|
| Hosting Platform | Streamlit Community Cloud |
| Repository | mustabyte/UODA-DiaML |
| Branch | main |
| Entry Point | app.py |
| Python Runtime | 3.11 |
| Dependency Source | requirements.txt |
| Application Configuration | .streamlit/config.toml |
| Database Configuration | Streamlit Secrets |
| Database Provider | Supabase |
| Database Engine | PostgreSQL |
| Application Subdomain | uoda-diaml |
| Application Visibility | Public |

### 14.1 Public Application URL

The successfully deployed application is available at:

**[https://uoda-diaml.streamlit.app/](https://uoda-diaml.streamlit.app/)**

### 14.2 Deployment Status

The application was successfully deployed on December 1, 2026.

The deployment completed with working application navigation, model inference, database connectivity, analytical visualizations and report generation.

### 14.3 Deployment Configuration Summary

```text
GitHub Repository
    |
    |-- main branch
    |-- app.py
    |-- requirements.txt
    |-- dataset
    |-- trained model artifacts
    |-- application components
    |
    v
Streamlit Community Cloud
    |
    |-- Python 3.11
    |-- Streamlit configuration
    |-- Secure runtime secrets
    |
    v
UODA DiaML
    |
    |-- Public application interface
    |-- Machine learning inference
    |-- Analytics and visualization
    |-- PDF and spreadsheet exports
    |
    v
Supabase PostgreSQL
    |
    |-- Individual predictions
    |-- Batch predictions
    |-- Persistent prediction history
```

---

## 15. Actual Deployment Experience

### 15.1 Initial Deployment Attempt

During the initial deployment setup, the application was accidentally deployed before completing the Advanced settings configuration.

The intended Python runtime and database secrets had not been explicitly configured during that initial setup.

### 15.2 Deployment Correction

The initial deployment was deleted through the Streamlit Community Cloud application management interface.

A new deployment was then configured using:

- The correct GitHub repository.
- The main deployment branch.
- The `app.py` entry point.
- The preferred application subdomain.
- Python 3.11.
- The existing Supabase database credentials.

The corrected deployment configuration was saved before launching the application.

### 15.3 Database Connectivity Verification

After deployment, the Prediction History page successfully displayed previously saved prediction records.

This confirmed that the hosted application could establish a connection to the existing Supabase PostgreSQL database and retrieve stored information.

A separate database project or replacement database schema was not required.

### 15.4 Final Deployment Outcome

The corrected deployment completed successfully.

All six application modules were subsequently verified in the hosted environment.

No additional application source code changes were required to complete the deployment.

### 15.5 Lessons from Deployment

The deployment process demonstrated the importance of:

- Verifying the runtime configuration before deployment.
- Configuring database secrets before launching database-dependent features.
- Preserving trained model artifacts.
- Maintaining compatible dependency specifications.
- Verifying database connectivity separately from application startup.
- Testing the complete application after deployment.

---

## 16. Post-Deployment Functional Verification

Following successful deployment, manual functional verification was performed using the public application.

### 16.1 Dashboard Verification

The Dashboard was checked for:

- Successful dataset loading.
- Dataset summary statistics.
- Outcome distribution.
- Data quality information.
- Data Explorer navigation.
- Interactive filters.
- Analytical visualizations.
- Dataset preview functionality.

### 16.2 Diabetes Prediction Verification

The individual prediction module was checked for:

- Measurement input availability.
- Input validation.
- Successful model inference.
- Prediction classification.
- Probability visualization.
- Automatic database saving.
- PDF report generation.

### 16.3 What-If Simulator Verification

The simulation module was checked for:

- Manual measurement baseline selection.
- Saved prediction baseline selection.
- Interactive measurement controls.
- Live prediction recalculation.
- Original and simulated prediction comparison.
- Probability difference calculation.
- Reset functionality.
- PDF report generation.

The saved prediction selector retrieves the 50 most recent prediction records.

This existing design was retained to maintain a manageable selection interface.

Older saved records remain available through Prediction History.

### 16.4 Batch Prediction Verification

The batch prediction module was checked for:

- CSV and Excel file support.
- File template downloads.
- File validation.
- Record-level validation.
- Smart Validation.
- Batch inference.
- Prediction result visualizations.
- Explicit database saving.
- CSV exports.
- Excel exports.
- PDF report generation.

### 16.5 Prediction History Verification

The history module was checked for:

- Database connectivity.
- Retrieval of existing prediction records.
- Retrieval of newly saved predictions.
- Individual prediction filtering.
- Prediction ID searching.
- Date and classification filtering.
- Saved batch retrieval.
- Detailed prediction inspection.
- Saved prediction report generation.
- Saved batch report generation.

### 16.6 Model Analytics Verification

The Model Analytics module was checked for:

- Model overview.
- Evaluation metrics.
- Confusion matrix.
- Prediction breakdown.
- ROC curve.
- Precision-Recall curve.
- Classification report.
- Feature importance analysis.
- Threshold Laboratory.
- Model Card.

### 16.7 Application Appearance Verification

The application appearance was checked for:

- Sidebar navigation.
- Application branding.
- Dark-mode appearance.
- Light-mode appearance.
- Chart rendering.
- Table rendering.
- Download controls.

### 16.8 Public Accessibility Verification

The public application was verified through its deployed URL.

Application users do not need access to the GitHub repository or local development environment to use the hosted application.

No application-level account registration or login is required.

---

## 17. Deployment Verification Results

### 17.1 Functional Verification Summary

| Application Component | Status |
|---|---|
| Application Startup | Passed |
| Public Application Access | Passed |
| Sidebar Navigation | Passed |
| Dashboard Overview | Passed |
| Data Explorer | Passed |
| Individual Prediction | Passed |
| Input Validation | Passed |
| Automatic Prediction Saving | Passed |
| Manual What-If Baseline | Passed |
| Saved Prediction Baseline | Passed |
| What-If Simulation | Passed |
| Simulation Reset | Passed |
| Batch File Upload | Passed |
| Batch Validation | Passed |
| Smart Validation | Passed |
| Batch Prediction | Passed |
| Batch Database Saving | Passed |
| CSV Export | Passed |
| Excel Export | Passed |
| PDF Report Generation | Passed |
| Prediction History | Passed |
| Prediction Searching and Filtering | Passed |
| Saved Batch Retrieval | Passed |
| Model Analytics | Passed |
| Threshold Laboratory | Passed |
| Application Appearance | Passed |

### 17.2 Verification Environment Comparison

| Property | Local Environment | Cloud Environment |
|---|---|---|
| Python | 3.11.18 | 3.11 runtime family |
| Application Framework | Streamlit | Streamlit |
| Database | Supabase PostgreSQL | Supabase PostgreSQL |
| Model | Saved Random Forest Pipeline | Saved Random Forest Pipeline |
| Dataset | Repository Dataset | Repository Dataset |
| Credentials | Local Secrets File | Streamlit Cloud Secrets |
| Automated Regression Tests | Passed | Not separately executed |
| Manual Functional Testing | Passed | Passed |

### 17.3 Testing Scope

The automated regression test suite was executed in the local development environment before deployment.

The deployed application was subsequently verified through manual functional testing.

The recorded automated test count must not be interpreted as a separate cloud-based automated test execution.

### 17.4 Final Verification Status

The project maintainer confirmed that the live application tests completed successfully.

The existing 50-record limit in the What-If saved prediction selector was reviewed and intentionally retained.

No unresolved deployment-blocking issue was reported following functional verification.

---

## 18. Deployed Application Screenshots

The following screenshots document the appearance of the successfully deployed application.

### 18.1 Dashboard

![Dashboard](../assets/screenshots/dashboard.png)

The Dashboard provides dataset statistics, outcome analysis, data quality information and interactive exploratory analysis.

### 18.2 Diabetes Prediction

![Diabetes Prediction](../assets/screenshots/prediction.png)

The individual prediction module provides structured measurement inputs and machine learning prediction results.

### 18.3 What-If Simulator

![What-If Simulator](../assets/screenshots/what_if.png)

The simulator provides manual and saved prediction baselines for hypothetical measurement analysis.

### 18.4 Batch Prediction

![Batch Prediction](../assets/screenshots/batch_prediction.png)

The batch prediction module supports structured file uploads, validation, inference and result exports.

### 18.5 Prediction History

![Prediction History](../assets/screenshots/history.png)

The history module retrieves persistent prediction records and saved batches from the connected PostgreSQL database.

### 18.6 Model Analytics

![Model Analytics](../assets/screenshots/model_analytics.png)

The analytics module provides interactive model evaluation, feature importance analysis and threshold experimentation.

---

## 19. Application State and Persistence

### 19.1 Persistent Database Information

Successfully saved prediction records are maintained within Supabase PostgreSQL.

These records remain independent of individual Streamlit browser sessions.

### 19.2 Temporary Application Information

Certain application operations use temporary session state.

Examples include:

- Current measurement inputs.
- Active What-If simulations.
- Unsaved batch prediction results.
- Temporary analytical filters.
- Experimental decision thresholds.
- Prepared report download information.

Temporary information may become unavailable after a session ends or the application restarts.

### 19.3 Persistence Behavior

| Application Operation | Persistence |
|---|---|
| Individual Prediction | Automatic database save attempt |
| Batch Prediction | Explicit database saving |
| What-If Simulation | Temporary session state |
| Dataset Exploration | Read-only analysis |
| Threshold Experimentation | Temporary analytical state |
| Downloaded PDF Report | Stored by the user's device |
| Downloaded CSV or Excel File | Stored by the user's device |

### 19.4 Cloud File Storage

The hosted application's local filesystem should not be treated as permanent prediction storage.

Persistent prediction records are maintained in the external PostgreSQL database.

Generated reports and spreadsheet exports are provided as downloadable files.

### 19.5 Application Restart Behavior

Restarting the Streamlit application may clear temporary session information and cached resources.

Previously saved PostgreSQL records remain available provided the database remains accessible.

---

## 20. Application Performance Considerations

### 20.1 Model Loading

The application uses a saved machine learning pipeline instead of training a new model during each prediction.

This reduces unnecessary computation during application execution.

### 20.2 Resource Caching

Streamlit caching mechanisms are used where appropriate to reduce repeated loading and computation.

Cached resources may include:

- Trained model artifacts.
- Dataset information.
- Analytical results.
- Prepared export data.

Caching behavior depends on the relevant application component.

### 20.3 Batch Processing Limits

The application enforces limits on uploaded batch files.

| Property | Limit |
|---|---|
| Supported Formats | CSV and XLSX |
| Maximum File Size | 5 MB |
| Maximum Batch Records | 5,000 |
| Excel Worksheet Processing | First Worksheet |

These limits help maintain manageable processing requirements within the hosted environment.

### 20.4 Prediction History Pagination

Prediction history uses paginated record retrieval rather than displaying the entire database in one table.

This improves interface readability and reduces unnecessary record loading.

### 20.5 Saved Prediction Selector

The What-If Simulator retrieves the 50 most recent prediction records for its saved baseline selector.

This avoids loading an unrestricted number of database records into a single selection control.

The limitation affects direct baseline selection only and does not delete or restrict the underlying database records.

### 20.6 Report Generation

PDF and spreadsheet generation may require additional processing time for large batches.

Report generation performance depends on:

- Number of processed records.
- Number of validation issues.
- Report length.
- Available hosting resources.
- Current application workload.

### 20.7 Application Startup

The hosted application may require initialization following periods of inactivity.

Users may experience a temporary delay while the application environment starts.

---

## 21. Application Updates and Maintenance

### 21.1 Repository-Based Updates

UODA DiaML is deployed from the GitHub main branch.

Changes pushed to the configured deployment branch can be reflected in the hosted application through Streamlit Community Cloud's repository integration.

### 21.2 Recommended Update Workflow

```mermaid
flowchart TD
    A[Modify Local Project] --> B[Run Local Application]
    B --> C[Execute Automated Tests]
    C --> D{Verification Successful?}
    D -->|No| E[Investigate and Correct]
    E --> B
    D -->|Yes| F[Review Git Changes]
    F --> G[Commit Changes]
    G --> H[Push to GitHub]
    H --> I[Cloud Application Update]
    I --> J[Verify Hosted Application]
```

### 21.3 Synchronize the Local Repository

Before implementing changes:

```bash
git pull --ff-only origin main
```

This ensures that the local main branch includes the latest remote changes when a fast-forward update is possible.

### 21.4 Verify Changes Locally

After making application changes:

```bash
python -m pip check
python -m pytest tests/ -q
```

Launch the application locally:

```bash
streamlit run app.py
```

Verify the affected functionality before committing changes.

### 21.5 Review Repository Changes

```bash
git status --short
git diff
```

Stage only the intended files.

```bash
git add path/to/modified_file
```

Review staged changes:

```bash
git diff --cached --stat
```

### 21.6 Commit and Push Changes

```bash
git commit -m "Describe the application update"
git push origin main
```

### 21.7 Verify the Hosted Application

After the repository update:

1. Open the deployed application.
2. Allow any required application rebuild or restart to complete.
3. Verify the modified functionality.
4. Check database connectivity if relevant.
5. Review deployment logs if an error occurs.

### 21.8 Documentation Maintenance

Application changes should be reflected in the relevant documentation.

Examples include:

| Change Type | Documentation |
|---|---|
| Model configuration | Machine Learning Pipeline |
| Application interface | Application Development |
| Simulation behavior | What-If Simulator |
| Database schema | Database Integration |
| Batch validation | Batch Prediction |
| Report generation | Report Generation |
| Deployment configuration | Deployment Guide |
| User workflow | User Guide |
| Project overview | README |

---

## 22. Application Management

### 22.1 Streamlit Application Dashboard

The deployed application can be managed through the Streamlit Community Cloud dashboard.

Application management capabilities may include:

- Viewing deployed applications.
- Accessing application settings.
- Updating secrets.
- Reviewing deployment logs.
- Rebooting applications.
- Deleting deployments.

### 22.2 Updating Database Secrets

If the database configuration changes:

1. Open the application management interface.
2. Locate the application settings.
3. Open the Secrets configuration.
4. Replace the outdated database connection values.
5. Save the updated configuration.
6. Restart or reboot the application if necessary.
7. Verify database connectivity.

Database credentials must not be committed to GitHub as part of this process.

### 22.3 Rebooting the Application

An application reboot may be useful when:

- Temporary runtime problems occur.
- Updated configuration needs to be loaded.
- Cached resources require reinitialization.
- The application becomes unresponsive.

Rebooting may interrupt active application sessions.

It does not automatically delete records stored in Supabase.

### 22.4 Deleting the Deployment

Deleting the Streamlit deployment removes the hosted application instance.

It does not automatically delete:

- The GitHub repository.
- Local project files.
- The Supabase database.
- Previously saved PostgreSQL prediction records.
- Trained model artifacts stored in GitHub.

Deleting the deployment may release its application subdomain.

The same subdomain is not guaranteed to remain available for future deployment.

### 22.5 Redeployment

If redeployment becomes necessary:

1. Verify the GitHub repository.
2. Verify required deployment resources.
3. Confirm dependency compatibility.
4. Create a new Streamlit application.
5. Configure the repository and entry point.
6. Select the compatible Python runtime.
7. Configure database secrets.
8. Deploy the application.
9. Complete post-deployment verification.

---

## 23. Troubleshooting

### 23.1 Application Fails to Start

Possible causes include:

- Incorrect application entry point.
- Missing Python dependencies.
- Missing repository resources.
- Incompatible Python runtime.
- Application initialization errors.

Recommended actions:

1. Review the deployment logs.
2. Confirm that the main file path is `app.py`.
3. Verify the configured Python runtime.
4. Check `requirements.txt`.
5. Verify that all required files are tracked in GitHub.
6. Correct the identified problem.
7. Push the corrected changes and verify the deployment.

### 23.2 Dependency Installation Failure

Possible causes include:

- Unsupported package versions.
- Python version incompatibility.
- Invalid dependency specifications.
- Machine-specific dependency paths.
- Conflicting package requirements.

Recommended actions:

- Review the dependency installation logs.
- Confirm the Python 3.11 runtime.
- Check the affected dependency specification.
- Reproduce the problem locally when possible.
- Preserve compatibility with the saved model artifacts.
- Run regression tests before deploying dependency changes.

Dependencies should not be upgraded indiscriminately.

### 23.3 Module Not Found Error

An import error may occur when a required dependency or project module is unavailable.

Check:

- Whether the dependency is included in `requirements.txt`.
- Whether the relevant Python file is tracked by Git.
- Whether the import path matches the repository structure.
- Whether filename capitalization is correct.

The cloud environment uses case-sensitive filesystem behavior.

### 23.4 Dataset Loading Failure

Possible causes include:

- Missing `data/diabetes.csv`.
- Incorrect dataset path.
- Invalid dataset structure.
- Unexpected dataset content.

Verify the dataset resource:

```bash
git ls-files data/diabetes.csv
```

Confirm that the dataset is available in the deployed repository.

### 23.5 Model Loading Failure

Possible causes include:

- Missing Joblib artifacts.
- Incompatible machine learning dependencies.
- Corrupted model artifacts.
- Incorrect model paths.

Verify the model files:

```bash
git ls-files models/
```

The repository should contain:

```text
models/model_config.joblib
models/random_forest_pipeline.joblib
```

Restore the verified model artifacts if necessary.

Do not replace or retrain the model without evaluating the impact on application behavior.

### 23.6 Missing Secrets Error

A missing secrets error may occur when database configuration is unavailable in the hosted environment.

Recommended actions:

1. Open Streamlit Community Cloud application settings.
2. Locate the Secrets configuration.
3. Verify that the `[database]` section exists.
4. Verify all required configuration keys.
5. Save the corrected configuration.
6. Retry the affected database-dependent feature.

### 23.7 Database Connection Failure

Possible causes include:

- Incorrect database hostname.
- Incorrect database username.
- Incorrect database password.
- Incorrect connection port.
- Database service unavailability.
- Network connectivity problems.
- Incorrect SSL configuration.
- Incorrect connection-pooler configuration.

Recommended actions:

- Verify the connection details through Supabase.
- Confirm that the database project is available.
- Check the configured connection method.
- Confirm that the Streamlit Secrets values are correct.
- Review the database connection error.
- Retry the database operation.

Actual credentials must not be included in publicly shared troubleshooting information.

### 23.8 Database Permission Error

Database connectivity may succeed while specific queries fail because of insufficient permissions.

Verify:

- The configured database role.
- Required table permissions.
- Database access policies.
- Required schema availability.
- Permissions associated with the attempted operation.

Do not grant unrestricted administrative privileges solely to resolve an application permission error.

### 23.9 Prediction History Does Not Load

Prediction History requires access to the configured PostgreSQL database.

Check:

- Database connectivity.
- Database secrets.
- Database permissions.
- Required prediction table availability.
- Supabase service availability.

If the database connection is working but no records exist, the history interface may display an empty state.

### 23.10 Individual Prediction Is Not Saved

A successful model prediction does not necessarily guarantee successful database storage.

If the application does not display a saving confirmation:

1. Review the displayed message.
2. Check database connectivity.
3. Verify the database permissions.
4. Inspect Prediction History.
5. Retry the operation only when appropriate.

Avoid repeatedly submitting identical records without verifying whether a previous save succeeded.

### 23.11 Saved What-If Baseline Is Unavailable

Possible causes include:

- No saved prediction records.
- Database connection failure.
- Temporary database unavailability.
- The desired record is older than the 50 most recent predictions.

The saved prediction selector intentionally retrieves a limited number of recent records.

For older records, users may retrieve the measurements through Prediction History and enter them manually as a simulation baseline.

### 23.12 Batch File Processing Failure

Check whether:

- The file uses CSV or XLSX format.
- The file is within the 5 MB limit.
- The file contains no more than 5,000 data records.
- The required feature columns are available.
- The file is readable.
- At least one record passes validation.

Use the application's downloadable templates when preparing batch files.

### 23.13 Batch Saving Failure

Possible causes include:

- Database connectivity problems.
- Database permission errors.
- Invalid batch metadata.
- Transaction failure.
- Previously saved batch identifiers.

The application includes safeguards against duplicate batch saving.

Review the saving result before repeating the operation.

### 23.14 PDF Report Generation Failure

Possible causes include:

- Missing report information.
- Invalid prediction data.
- ReportLab processing errors.
- Large report content.
- Temporary application resource limitations.

Recommended actions:

- Verify that the prediction or simulation completed successfully.
- Retry report preparation when available.
- Review the displayed error message.
- Check deployment logs if the problem persists.

For large batch results, CSV or Excel exports may provide an alternative representation of the available data.

### 23.15 Application Responds Slowly

Possible causes include:

- Initial application startup.
- Large uploaded files.
- Large report generation operations.
- Database network latency.
- Shared cloud resource limitations.
- Temporary hosting platform workload.

Allow the current operation to complete before repeating the same action.

### 23.16 Application Changes Are Not Visible

Possible causes include:

- Changes were not pushed to GitHub.
- Changes were pushed to a different branch.
- The hosted application has not completed its update.
- Cached application resources remain active.
- A deployment rebuild encountered an error.

Verify:

```bash
git status
git log -1
```

Confirm that the latest intended commit is available on the configured deployment branch.

Review the Streamlit application logs and reboot the application if necessary.

---

## 24. Logging and Error Investigation

### 24.1 Deployment Logs

Streamlit Community Cloud provides logs that can assist with investigating application startup and runtime errors.

Logs may contain information about:

- Dependency installation.
- Application initialization.
- Python exceptions.
- Import failures.
- Resource loading errors.
- Database connectivity problems.

### 24.2 Error Investigation Workflow

```mermaid
flowchart TD
    A[Application Error] --> B[Identify Affected Feature]
    B --> C[Review Application Message]
    C --> D[Inspect Deployment Logs]
    D --> E[Reproduce Locally if Possible]
    E --> F[Identify Root Cause]
    F --> G[Apply Targeted Correction]
    G --> H[Run Regression Tests]
    H --> I[Deploy Correction]
    I --> J[Verify Application]
```

### 24.3 Safe Log Sharing

Before sharing deployment logs or screenshots, remove sensitive information.

Sensitive information may include:

- Database passwords.
- Connection strings.
- Access tokens.
- Private configuration values.
- Personal information.
- Confidential uploaded measurements.

Logs should only be shared with the information necessary to investigate the issue.

### 24.4 Error Handling Principles

Deployment problems should be resolved through targeted corrections.

Avoid making unrelated changes to working application modules.

Changes to dependencies, trained models or database schemas should be evaluated carefully before deployment.

---

## 25. Security Considerations

### 25.1 Public Application Access

UODA DiaML is publicly accessible through Streamlit Community Cloud.

The application does not implement individual user authentication.

Any visitor with access to the application URL can interact with its publicly available features.

### 25.2 Shared Prediction History

The current application uses a shared PostgreSQL prediction database.

Prediction records are not separated into private user-specific histories.

Visitors may be able to view prediction records saved through the shared application.

### 25.3 Responsible Data Usage

Only fictional or synthetic demonstration measurements should be submitted to the public application.

Users must not upload:

- Confidential patient records.
- Personally identifiable medical information.
- Real patient measurements.
- Medical records containing names or identification numbers.
- Unauthorized healthcare datasets.

The application is not designed to satisfy production healthcare privacy or regulatory requirements.

### 25.4 Database Credential Protection

Database credentials are stored separately from public application source files.

The local secrets file is excluded from Git tracking.

The cloud application uses Streamlit Secrets for runtime database configuration.

### 25.5 Encrypted Database Connections

The database configuration specifies:

```toml
sslmode = "require"
```

This requires an encrypted PostgreSQL connection.

Encryption protects database communication in transit but does not independently establish complete application security or user-level privacy.

### 25.6 Database Access Control

The application uses restricted database permissions and structured repository operations.

Database access should follow the principle of least privilege.

Administrative credentials should not be used for normal application operations when a restricted application role is sufficient.

### 25.7 Parameterized Database Queries

Database operations use parameterized queries to separate SQL statements from user-provided values.

This contributes to protection against SQL injection within the implemented repository operations.

### 25.8 Uploaded File Validation

The batch processing system validates uploaded files and measurement records before inference.

File size, supported extensions, required columns and record-level validation rules help reduce invalid or excessive processing requests.

These safeguards do not replace comprehensive production security testing.

### 25.9 Trusted Model Artifacts

Joblib model files must only be loaded from trusted sources.

Serialized Python artifacts may execute code during deserialization.

The application should use the verified model artifacts maintained within the project repository.

### 25.10 Security Scope

The implemented security measures are appropriate for the project's educational demonstration scope.

The application has not undergone a comprehensive production security audit, clinical validation or healthcare compliance assessment.

---

## 26. Database Maintenance and Data Preservation

### 26.1 Independent Database Lifecycle

The Supabase database operates independently from the Streamlit application deployment.

Updating or redeploying the application does not automatically recreate or remove the database.

### 26.2 Database Schema Changes

Future schema changes should be performed carefully.

Before modifying the database schema:

1. Review the existing schema.
2. Identify affected application operations.
3. Preserve important existing records.
4. Prepare the required migration.
5. Test the migration in a suitable environment.
6. Update repository functions if necessary.
7. Verify application compatibility.

### 26.3 Database Backups

Database backup and recovery capabilities depend on the configured Supabase service and subscription.

Project maintainers should review the available backup options before performing destructive database operations.

A separate automated backup and disaster recovery workflow has not been established as part of the current project scope.

### 26.4 Database Cleanup

Demonstration records may accumulate during application testing and public usage.

Any cleanup operation should be performed deliberately by an authorized database maintainer.

Application deployment does not automatically clear existing prediction history.

### 26.5 Credential Maintenance

Database credentials should be reviewed periodically and rotated when necessary.

Following credential rotation, both local and cloud configuration must be updated.

---

## 27. Version Control and Release Management

### 27.1 Deployment Branch

The application is deployed from:

```text
main
```

The main branch contains the integrated application source code and deployment resources.

### 27.2 Version Control Practices

The project uses Git and GitHub to maintain:

- Source code history.
- Team contributions.
- Application changes.
- Technical documentation.
- Model artifacts.
- Testing improvements.
- Deployment configuration.

### 27.3 Initial Stable Release

The intended initial stable release is:

```text
v1.0.0
```

The release represents the completed educational application, including:

- Six integrated application modules.
- Trained Random Forest prediction pipeline.
- Interactive data analytics.
- What-If Prediction Simulator.
- CSV and Excel batch prediction.
- Persistent PostgreSQL prediction history.
- Personalized PDF report generation.
- Interactive model evaluation.
- Automated regression testing.
- Cloud deployment.
- Technical documentation.

### 27.4 GitHub Release Publication

After completing the final documentation and repository updates, the initial release can be published through GitHub.

The release should include:

- Version identifier.
- Release title.
- Application feature summary.
- Machine learning evaluation results.
- Automated testing results.
- Live application URL.
- Educational-use disclaimer.

### 27.5 Release Tag and Deployment Relationship

A GitHub release tag identifies a particular repository revision.

The Streamlit deployment remains connected to the configured main branch.

Publishing a GitHub release does not automatically change the deployment branch to the release tag.

Future commits to the main branch may update the live application independently of the published release.

---

## 28. Deployment Limitations

### 28.1 Hosting Availability

Application availability depends on Streamlit Community Cloud.

Temporary hosting interruptions may affect application access.

### 28.2 Application Initialization

The hosted application may require initialization following inactivity.

This can introduce temporary startup delays.

### 28.3 Shared Computing Resources

The application operates within the resource constraints of its hosting environment.

Large batch prediction operations and report generation may require additional processing time.

### 28.4 Database Availability

Database-dependent functionality relies on the availability of Supabase PostgreSQL.

Database service interruptions may affect:

- Automatic prediction saving.
- Batch prediction saving.
- Prediction history retrieval.
- Saved prediction baseline selection.
- Historical report generation.

### 28.5 Temporary Session State

Unsaved application information may be lost when a browser session ends or the application restarts.

### 28.6 User Authentication

Individual user authentication is not implemented.

The application does not provide private user-specific prediction storage.

### 28.7 Saved Baseline Selection

The What-If Simulator displays the 50 most recent saved prediction records.

Older records are not directly available in the simulator's saved prediction selector.

### 28.8 Monitoring and Recovery

The current deployment does not include a dedicated external monitoring service, automated disaster recovery system or formal availability guarantee.

### 28.9 Production Healthcare Usage

The deployment is intended for educational demonstrations.

It has not been designed or validated as production healthcare infrastructure.

---

## 29. Future Deployment Improvements

Potential future deployment improvements include:

- Automated continuous integration.
- Automated deployment verification.
- Dedicated staging and production environments.
- Environment-specific database configuration.
- User authentication.
- Role-based application access.
- Private user-specific prediction history.
- Database migration automation.
- Automated database backup procedures.
- Centralized application logging.
- External application monitoring.
- Performance monitoring.
- Automated dependency compatibility checks.
- Enhanced deployment security.
- Improved application accessibility.
- Dedicated production hosting infrastructure.

These improvements are outside the current academic project scope.

---

## 30. Deployment Checklist

### 30.1 Repository Preparation

- [x] Application source code completed.
- [x] Team contributions integrated.
- [x] Main branch synchronized with GitHub.
- [x] Required dataset tracked.
- [x] Trained model artifacts tracked.
- [x] Model configuration tracked.
- [x] Application branding tracked.
- [x] Streamlit configuration tracked.
- [x] Dependency file available.

### 30.2 Environment Verification

- [x] Python 3.11.18 local environment verified.
- [x] Dependency consistency verified.
- [x] Automated regression tests completed.
- [x] Local application functionality verified.
- [x] Database connectivity verified.

### 30.3 Security Preparation

- [x] Local secrets file excluded from Git.
- [x] Secrets file confirmed as untracked.
- [x] Database credentials separated from source code.
- [x] Restricted database configuration established.
- [x] Educational-use disclaimer available.

### 30.4 Cloud Deployment

- [x] Streamlit Community Cloud application created.
- [x] GitHub repository configured.
- [x] Main branch selected.
- [x] Application entry point configured.
- [x] Python 3.11 runtime selected.
- [x] Database secrets configured.
- [x] Public application subdomain configured.
- [x] Application successfully deployed.

### 30.5 Post-Deployment Verification

- [x] Public application access verified.
- [x] Dashboard verified.
- [x] Individual prediction verified.
- [x] What-If Simulator verified.
- [x] Batch prediction verified.
- [x] Prediction History verified.
- [x] Model Analytics verified.
- [x] Database saving and retrieval verified.
- [x] PDF report generation verified.
- [x] CSV and Excel exports verified.
- [x] Application appearance verified.
- [x] Application screenshots captured.

---

## 31. Quick Deployment Reference

| Configuration | Value |
|---|---|
| Repository | mustabyte/UODA-DiaML |
| Branch | main |
| Entry Point | app.py |
| Python Runtime | 3.11 |
| Local Environment | uoda-diaml |
| Dependency File | requirements.txt |
| Streamlit Configuration | .streamlit/config.toml |
| Local Secrets File | .streamlit/secrets.toml |
| Cloud Secrets | Streamlit Community Cloud Secrets |
| Database Provider | Supabase |
| Database Engine | PostgreSQL |
| Live Application | https://uoda-diaml.streamlit.app/ |

### 31.1 Local Startup Commands

```bash
conda activate uoda-diaml
python -m pip install -r requirements.txt
python -m pip check
streamlit run app.py
```

### 31.2 Regression Testing Command

```bash
python -m pytest tests/ -q
```

### 31.3 Repository Verification Commands

```bash
git status
git ls-files app.py requirements.txt data/diabetes.csv models/ assets/logo.png .streamlit/config.toml
git check-ignore .streamlit/secrets.toml
git ls-files .streamlit/secrets.toml
```

### 31.4 Application Update Commands

```bash
git status --short
git diff
git add path/to/modified_file
git diff --cached --stat
git commit -m "Describe the application update"
git push origin main
```

---

## 32. Related Documentation

The following documents provide additional information about the deployed application.

| Document | Description |
|---|---|
| [System Architecture](system_architecture.md) | Overall system architecture and component integration |
| [Machine Learning Pipeline](ml_pipeline.md) | Dataset preprocessing, model training and evaluation |
| [Data Analytics](data_analytics.md) | Statistical analysis and dataset visualization |
| [Application Development](application_development.md) | Streamlit application implementation |
| [What-If Simulator](what_if_simulator.md) | Simulation architecture and functionality |
| [Batch Prediction](batch_prediction.md) | Batch file processing, validation and inference |
| [Database Integration](database_integration.md) | Database schema, connectivity and persistence |
| [Report Generation](report_generation.md) | PDF reporting architecture and implementation |
| [Testing Report](testing_report.md) | Automated testing and functional verification |
| [User Guide](user_guide.md) | Application operation and user workflows |

The main project overview is available in the [README](../README.md).

---

## 33. External Resources

The following official resources provide additional information about the technologies used during deployment.

| Resource | Link |
|---|---|
| Streamlit Documentation | https://docs.streamlit.io/ |
| Streamlit Community Cloud | https://share.streamlit.io/ |
| Supabase Documentation | https://supabase.com/docs |
| PostgreSQL Documentation | https://www.postgresql.org/docs/ |
| Psycopg Documentation | https://www.psycopg.org/psycopg3/docs/ |
| Python Documentation | https://docs.python.org/3/ |
| Scikit-learn Documentation | https://scikit-learn.org/stable/ |
| Git Documentation | https://git-scm.com/doc |
| GitHub Documentation | https://docs.github.com/ |
| Pytest Documentation | https://docs.pytest.org/ |

---

## 34. Conclusion

UODA DiaML was successfully deployed using Streamlit Community Cloud and Supabase PostgreSQL infrastructure.

The deployment integrates a trained machine learning pipeline, interactive data analytics, individual and batch prediction, hypothetical simulation, persistent prediction history and automated report generation within a publicly accessible application.

Before deployment, the project underwent dependency verification, repository resource verification, credential protection checks and automated regression testing.

The final local regression test run recorded 365 passed tests, 16 passed subtests and zero failed tests.

Following deployment, all six application modules were manually verified in the hosted environment.

The deployment successfully demonstrates the practical integration of machine learning, software engineering, database management and cloud application hosting.

The application remains strictly educational and must not be used for medical diagnosis or clinical decision-making.

---

## Document Information

| Property | Details |
|---|---|
| Project | UODA DiaML — Diabetes Prediction & Analytics System |
| Document | Deployment Guide |
| Document Version | 1.0 |
| Group | Group 6 |
| Author | Mustabshera Binte Junayed |
| Department | Computer Science and Engineering |
| Institution | University of Development Alternative |
| Deployment Date | December 1, 2026 |
| Last Updated | December 1, 2026 |
| Hosting Platform | Streamlit Community Cloud |
| Database Platform | Supabase PostgreSQL |
| Application Status | Successfully Deployed |
| Live Application | https://uoda-diaml.streamlit.app/ |

---

**Educational Use Only**

UODA DiaML is an educational machine learning project and is not a medical diagnostic tool. Predictions must not be used for clinical decisions.

The public application must only be used with fictional or synthetic demonstration data. Confidential medical records and personally identifiable health information must not be submitted.
