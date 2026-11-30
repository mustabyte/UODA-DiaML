
# Database Integration — UODA DiaML

## 1. Overview

UODA DiaML integrates a cloud-hosted PostgreSQL database through Supabase to provide persistent storage and retrieval of machine learning prediction records.

The database enables the application to preserve individual predictions and batch prediction results beyond the lifetime of a Streamlit session.

Instead of storing prediction records exclusively in temporary session state or local files, the application uses a centralized relational database that supports structured storage, filtering, pagination, batch grouping, and historical analysis.

The database integration is implemented through a dedicated connection module and repository layer, separating database operations from the application interface and machine learning components.

## 2. Objectives

The primary objectives of the database integration are:

- Provide persistent prediction storage.
- Preserve prediction results across application restarts.
- Support individual and batch prediction records.
- Maintain consistent prediction metadata.
- Retrieve historical predictions efficiently.
- Support classification and date-based filtering.
- Enable prediction retrieval using unique identifiers.
- Organize batch predictions using unique batch identifiers.
- Prevent duplicate batch record insertion.
- Maintain transactional consistency during batch saving.
- Support the What-If Prediction Simulator.
- Provide historical data for downloadable reports.
- Protect database credentials through external configuration.
- Separate database operations from application interface logic.

## 3. Database Technology Selection

UODA DiaML uses PostgreSQL hosted through Supabase.

PostgreSQL is a relational database management system that supports structured data storage, transactions, constraints, indexing, aggregation, and advanced query operations.

Supabase provides the hosted PostgreSQL infrastructure used by the application.

### 3.1 Technology Stack

| Technology | Responsibility |
|---|---|
| PostgreSQL | Relational database management |
| Supabase | Cloud-hosted database infrastructure |
| Psycopg 3 | Python-to-PostgreSQL connectivity |
| Streamlit Secrets | Database credential management |
| Python | Repository and database integration logic |
| SQL | Data insertion, retrieval, filtering and aggregation |
| UUID | Unique batch identification |
| Python Datetime | UTC-based date filtering |

### 3.2 Reasons for Selecting PostgreSQL

PostgreSQL was selected to support:

- Structured relational data storage.
- Persistent cloud-based prediction history.
- Transactional database operations.
- Unique record identification.
- Batch-level data organization.
- Parameterized SQL queries.
- Database-side filtering and aggregation.
- Compatibility with Python applications.
- Deployment without relying on local database files.

### 3.3 Comparison with Alternative Storage Methods

| Capability | Session State | JSON File | SQLite | Supabase PostgreSQL |
|---|---|---|---|---|
| Persistent storage | No | Yes | Yes | Yes |
| Relational queries | No | No | Yes | Yes |
| Cloud-hosted storage | No | Not inherently | Not inherently | Yes |
| Transaction support | No | Not inherently | Yes | Yes |
| SQL filtering | No | No | Yes | Yes |
| Concurrent database access | Limited | Limited | Supported with limitations | Supported |
| Database-level constraints | No | No | Yes | Yes |
| Remote database access | No | Not inherently | Not inherently | Yes |

The selected database architecture supports persistent application functionality without depending on the local filesystem of the deployed Streamlit application.

## 4. Database Integration Architecture

The database integration follows a layered architecture.

```mermaid
flowchart TD
    A[Streamlit Application] --> B[Individual Prediction]
    A --> C[Batch Prediction]
    A --> D[Prediction History]
    A --> E[What-If Simulator]

    B --> F[Database Repository]
    C --> F
    D --> F
    E --> F

    F --> G[Database Connection Module]
    H[Streamlit Secrets] --> G

    G --> I[Psycopg Driver]
    I --> J[(Supabase PostgreSQL)]

    J --> I
    I --> F
```

The application interface communicates with the database through repository functions rather than directly constructing SQL queries within individual pages.

This architecture separates presentation logic, prediction processing, database operations, and connection management.

## 5. Database Module Structure

The database integration is organized within the `database` directory.

```text
database/
├── __init__.py
├── connection.py
└── repository.py
```

### 5.1 File Responsibilities

| File | Responsibility |
|---|---|
| `database/__init__.py` | Defines the database Python package |
| `database/connection.py` | Establishes PostgreSQL connections and tests connectivity |
| `database/repository.py` | Implements prediction storage, retrieval, filtering and aggregation |
| `.streamlit/secrets.toml` | Stores local database connection settings |
| `.gitignore` | Excludes sensitive local configuration from version control |

### 5.2 Related Application Components

| Component | Database Integration |
|---|---|
| `pages/prediction.py` | Stores individual prediction results |
| `pages/batch_prediction.py` | Coordinates batch prediction workflow |
| `components/batch_actions.py` | Handles explicit batch saving |
| `pages/history.py` | Retrieves and displays stored predictions |
| `pages/what_if.py` | Retrieves saved baseline measurements |
| `components/report_generator.py` | Generates reports using supplied prediction information |

The database modules do not perform model training or generate machine learning predictions.

Their responsibilities are focused on persistence and retrieval.

## 6. Database Connection Management

Database connectivity is implemented in:

```text
database/connection.py
```

The module uses Psycopg to establish connections to PostgreSQL.

### 6.1 Connection Function

The `get_connection()` function is responsible for creating a database connection.

```python
def get_connection():
    settings = st.secrets["database"]

    return psycopg.connect(
        host=settings["host"],
        port=settings["port"],
        dbname=settings["dbname"],
        user=settings["user"],
        password=settings["password"],
        sslmode=settings["sslmode"],
        connect_timeout=10,
    )
```

The function retrieves database connection settings from Streamlit Secrets and passes them to the Psycopg connection interface.

### 6.2 Connection Parameters

| Parameter | Description |
|---|---|
| `host` | PostgreSQL server or connection pooler address |
| `port` | Database connection port |
| `dbname` | Target database name |
| `user` | Database account username |
| `password` | Database account password |
| `sslmode` | SSL connection behavior |
| `connect_timeout` | Maximum connection establishment timeout |

The connection establishment timeout is configured as 10 seconds.

This timeout applies to establishing a connection rather than imposing a maximum execution time on every SQL query.

### 6.3 Connection Lifecycle

Each repository operation obtains a connection through `get_connection()`.

Connections and cursors are managed using Python context managers.

```python
with get_connection() as connection:
    with connection.cursor() as cursor:
        cursor.execute(query, parameters)
```

Context managers provide controlled resource management and transaction handling.

Under normal execution, the connection context commits pending transactions before closing.

When an exception occurs, pending transactions are rolled back.

The current connection module does not implement an application-side connection pool or persistent cached database connection.

### 6.4 SSL Configuration

The connection function obtains its SSL mode from the database secrets configuration.

The actual SSL behavior therefore depends on the configured value.

For deployment, encrypted database connections should be required, with certificate verification enabled where supported by the database connection configuration.

## 7. Database Configuration and Secrets Management

Database credentials are maintained outside the application's Python source code.

The application retrieves its configuration through:

```python
st.secrets["database"]
```

### 7.1 Local Configuration

The local configuration file is located at:

```text
.streamlit/secrets.toml
```

An illustrative configuration structure is shown below.

```toml
[database]
host = "YOUR_DATABASE_HOST"
port = 5432
dbname = "YOUR_DATABASE_NAME"
user = "YOUR_DATABASE_USER"
password = "YOUR_DATABASE_PASSWORD"
sslmode = "require"
```

The values shown are placeholders and must be replaced with the actual database connection settings.

### 7.2 Configuration Security

The following information must not be included in public source code or technical documentation:

- Database passwords.
- Actual database connection strings.
- Private service credentials.
- Sensitive connection configuration.
- Administrative database credentials.

The local secrets file must remain excluded from Git version control.

```gitignore
.streamlit/secrets.toml
```

### 7.3 Deployment Configuration

When deploying the application through Streamlit Community Cloud, the database settings must be supplied through the platform's secrets management interface.

The deployed application uses the same `st.secrets["database"]` interface as the local development environment.

This allows the application to use different database connection settings without modifying its Python source code.

Detailed deployment instructions are maintained separately in `docs/deployment_guide.md`.

## 8. Database Connectivity Testing

The connection module includes a dedicated connectivity testing function.

```python
def test_connection():
    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                "SELECT current_user, current_database();"
            )
            return cursor.fetchone()
```

### 8.1 Purpose

The function verifies that:

- The database configuration can be accessed.
- A PostgreSQL connection can be established.
- Database authentication succeeds.
- The connected account can execute a basic SQL query.
- The current database identity can be retrieved.

### 8.2 SQL Query

```sql
SELECT current_user, current_database();
```

The query returns:

| Value | Description |
|---|---|
| `current_user` | Authenticated PostgreSQL account |
| `current_database` | Connected database name |

### 8.3 Connectivity Test Limitations

A successful connectivity test does not independently verify:

- Prediction table availability.
- Table schema compatibility.
- INSERT permissions.
- SELECT permissions on the predictions table.
- Row-level security policies.
- Required database indexes.
- Complete application functionality.

These requirements must be verified through additional database integration testing.

## 9. Database Schema

The repository operates on the following PostgreSQL table:

```text
public.predictions
```

Individual and batch prediction records are stored within the same table.

The repository expects the table to contain eight model input features, prediction metadata, source information, and record identification fields.

### 9.1 Logical Schema

| Column | Logical Data Type | Description |
|---|---|---|
| `id` | Integer identifier | Unique prediction record ID |
| `pregnancies` | Integer | Number of pregnancies |
| `glucose` | Numeric | Glucose measurement |
| `blood_pressure` | Numeric | Diastolic blood pressure |
| `skin_thickness` | Numeric | Skin thickness measurement |
| `insulin` | Numeric | Serum insulin measurement |
| `bmi` | Decimal | Body Mass Index |
| `diabetes_pedigree_function` | Decimal | Diabetes Pedigree Function |
| `age` | Integer | Participant age |
| `probability` | Decimal | Positive-class model probability |
| `classification` | Text | Positive or Negative classification |
| `threshold` | Decimal | Classification decision threshold |
| `model_name` | Text | Name of the prediction model |
| `model_version` | Text | Model version identifier |
| `source` | Text | Individual or batch prediction source |
| `batch_id` | UUID | Identifier of the associated batch |
| `batch_row_number` | Integer | Original uploaded file row number |
| `created_at` | Timestamp | Record creation time |

The data types listed above describe the logical schema expected by the repository.

The exact PostgreSQL column definitions, precision settings, defaults, and database-side constraints are maintained in the hosted database configuration.

### 9.2 Record Identification

The `id` column identifies an individual stored prediction record.

The repository uses:

```sql
RETURNING id;
```

after successful insertion to retrieve the assigned record identifier.

Because the repository does not explicitly insert `id` or `created_at`, the database must provide appropriate defaults or equivalent generation mechanisms for these fields.

### 9.3 Logical Entity Diagram

```mermaid
erDiagram
    PREDICTIONS {
        integer id PK
        integer pregnancies
        numeric glucose
        numeric blood_pressure
        numeric skin_thickness
        numeric insulin
        decimal bmi
        decimal diabetes_pedigree_function
        integer age
        decimal probability
        string classification
        decimal threshold
        string model_name
        string model_version
        string source
        uuid batch_id
        integer batch_row_number
        timestamp created_at
    }
```

Batch grouping is represented through the `batch_id` field rather than a separate batch metadata table in the current repository design.

## 10. Feature-to-Database Mapping

The machine learning pipeline uses feature names that follow the original dataset naming convention.

The database uses lowercase snake_case column names.

The repository maintains an explicit mapping between these naming conventions.

```python
FEATURE_COLUMNS = {
    "Pregnancies": "pregnancies",
    "Glucose": "glucose",
    "BloodPressure": "blood_pressure",
    "SkinThickness": "skin_thickness",
    "Insulin": "insulin",
    "BMI": "bmi",
    "DiabetesPedigreeFunction": "diabetes_pedigree_function",
    "Age": "age",
}
```

### 10.1 Mapping Table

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

### 10.2 Purpose of Explicit Mapping

The mapping provides:

- Consistent database column naming.
- Compatibility with the trained model's input features.
- Predictable insertion order.
- Reduced duplication of column definitions.
- Clear separation between model and database naming conventions.

### 10.3 Prediction Column Configuration

The `PREDICTION_COLUMNS` collection combines the eight measurement columns with prediction metadata.

```python
PREDICTION_COLUMNS = [
    *FEATURE_COLUMNS.values(),
    "probability",
    "classification",
    "threshold",
    "model_name",
    "model_version",
    "source",
    "batch_id",
    "batch_row_number",
]
```

This configuration defines the 16 columns supplied during prediction insertion.

The same column ordering is reused for both individual and batch prediction storage.

## 11. Repository Design Pattern

Database operations are centralized in:

```text
database/repository.py
```

The repository acts as an intermediary between the application interface and PostgreSQL.

### 11.1 Responsibilities

The repository is responsible for:

- Preparing prediction values.
- Validating prediction metadata.
- Constructing parameterized SQL queries.
- Saving individual predictions.
- Saving batch predictions.
- Retrieving prediction records.
- Counting matching records.
- Applying reusable query filters.
- Retrieving complete saved batches.
- Calculating saved batch statistics.
- Managing database transactions.

### 11.2 Separation of Responsibilities

| Application Layer | Responsibility |
|---|---|
| Streamlit pages | User interaction and result presentation |
| Validation components | Measurement screening and normalization |
| Machine learning modules | Probability estimation and classification |
| Database repository | Prediction persistence and retrieval |
| Connection module | PostgreSQL connection establishment |
| PostgreSQL | Persistent storage and SQL execution |

The repository does not generate prediction probabilities or retrain machine learning models.

It receives prediction information that has already been calculated by the application.

## 12. Prediction Value Preparation

The repository implements a reusable internal function:

```python
_prepare_prediction_values()
```

This function prepares prediction records before database insertion.

### 12.1 Function Interface

```python
def _prepare_prediction_values(
    measurements,
    probability,
    classification,
    threshold=0.40,
    model_name="Random Forest",
    model_version="v1.0",
    source="individual",
    batch_id=None,
    batch_row_number=None,
):
```

### 12.2 Input Parameters

| Parameter | Description |
|---|---|
| `measurements` | Dictionary containing the eight model features |
| `probability` | Positive-class prediction probability |
| `classification` | Positive or Negative prediction label |
| `threshold` | Model classification threshold |
| `model_name` | Name of the prediction model |
| `model_version` | Model version identifier |
| `source` | Individual or batch prediction source |
| `batch_id` | Associated batch UUID |
| `batch_row_number` | Original uploaded file row number |

### 12.3 Preparation Workflow

```mermaid
flowchart TD
    A[Prediction Information] --> B[Validate Classification]
    B --> C[Convert Probability and Threshold]
    C --> D[Validate Numerical Ranges]
    D --> E[Verify Classification Consistency]
    E --> F[Check Required Measurements]
    F --> G[Validate Prediction Source]
    G --> H{Prediction Source}
    H -->|Individual| I[Reject Batch Metadata]
    H -->|Batch| J[Validate Batch UUID and Row Number]
    I --> K[Arrange Database Values]
    J --> K
    K --> L[Prepared Insertion Values]
```

The function returns a list of values arranged in the same order as `PREDICTION_COLUMNS`.

This prevents differences in value ordering between individual and batch insertion operations.

## 13. Repository-Level Validation

The repository performs additional validation before prediction records are inserted.

This validation complements the measurement validation performed by the application.

### 13.1 Classification Validation

Only the following classification labels are accepted:

```text
Positive
Negative
```

Any other classification value results in a `ValueError`.

### 13.2 Probability Validation

Prediction probabilities are converted into floating-point values.

The accepted range is:

```text
0 <= probability <= 1
```

Values outside this interval are rejected.

### 13.3 Threshold Validation

The classification threshold is also converted into a floating-point value.

The accepted range is:

```text
0 <= threshold <= 1
```

The repository uses `0.40` as the default threshold when no alternative value is supplied.

### 13.4 Classification Consistency

The repository independently determines the expected classification from the supplied probability and threshold.

```python
expected_classification = (
    "Positive" if probability >= threshold else "Negative"
)
```

The supplied classification must match the expected classification.

For example:

| Probability | Threshold | Supplied Classification | Result |
|---:|---:|---|---|
| 0.65 | 0.40 | Positive | Accepted |
| 0.25 | 0.40 | Negative | Accepted |
| 0.40 | 0.40 | Positive | Accepted |
| 0.65 | 0.40 | Negative | Rejected |
| 0.25 | 0.40 | Positive | Rejected |

This prevents inconsistent probability and classification combinations from being stored.

### 13.5 Required Measurement Validation

The repository checks whether all eight required model features exist in the supplied measurement dictionary.

Missing features cause the insertion preparation process to fail.

The repository does not independently repeat every measurement range and data type validation rule implemented in `components/validation.py`.

Detailed measurement screening remains the responsibility of the upstream validation components.

### 13.6 Prediction Source Validation

Only two source values are accepted:

```text
individual
batch
```

The source determines the applicable batch metadata requirements.

### 13.7 Individual Prediction Requirements

Individual predictions must not contain:

- A batch ID.
- A batch row number.

Both fields must be `None` before insertion.

### 13.8 Batch Prediction Requirements

Batch predictions must contain:

- A valid batch UUID.
- A valid original file row number.

The row number must be a whole number greater than or equal to two.

Boolean row numbers are explicitly rejected.

The minimum row number is two because the first row of an uploaded tabular file represents the column headers.

## 14. Individual Prediction Storage

Individual prediction records are saved through:

```python
save_prediction()
```

### 14.1 Function Interface

```python
def save_prediction(
    measurements,
    probability,
    classification,
    threshold=0.40,
    model_name="Random Forest",
    model_version="v1.0",
):
```

### 14.2 Individual Prediction Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant P as Prediction Page
    participant V as Validation
    participant M as ML Pipeline
    participant R as Repository
    participant D as PostgreSQL

    U->>P: Submit measurements
    P->>V: Validate measurements
    V-->>P: Validated input
    P->>M: Generate prediction
    M-->>P: Probability and classification
    P->>R: Save prediction
    R->>R: Validate prediction metadata
    R->>D: INSERT prediction
    D-->>R: Generated record ID
    R-->>P: Prediction ID
    P-->>U: Display prediction and save status
```

### 14.3 SQL Insertion

The repository constructs an insertion query using the configured database columns.

```sql
INSERT INTO public.predictions (
    pregnancies,
    glucose,
    blood_pressure,
    skin_thickness,
    insulin,
    bmi,
    diabetes_pedigree_function,
    age,
    probability,
    classification,
    threshold,
    model_name,
    model_version,
    source,
    batch_id,
    batch_row_number
)
VALUES (
    %s, %s, %s, %s,
    %s, %s, %s, %s,
    %s, %s, %s, %s,
    %s, %s, %s, %s
)
RETURNING id;
```

The `%s` placeholders are populated through Psycopg parameter binding.

Prediction values are not directly concatenated into the SQL statement.

### 14.4 Returned Result

The function returns the generated prediction ID.

This identifier can be used to:

- Confirm successful storage.
- Locate the record in Prediction History.
- Retrieve the original measurements.
- Associate the prediction with a downloadable report.
- Establish a saved What-If simulation baseline.

### 14.5 Individual Prediction Example

```python
measurements = {
    "Pregnancies": 2,
    "Glucose": 145,
    "BloodPressure": 78,
    "SkinThickness": 25,
    "Insulin": 110,
    "BMI": 29.5,
    "DiabetesPedigreeFunction": 0.45,
    "Age": 35,
}

prediction_id = save_prediction(
    measurements=measurements,
    probability=0.5706,
    classification="Positive",
    threshold=0.40,
    model_name="Random Forest",
    model_version="v1.0",
)
```

This example illustrates the repository interface using demonstration measurements and a supplied prediction result.

Executing the example against a configured database would create a persistent prediction record.

## 15. Prediction Source Management

Individual and batch predictions share the same database table.

The `source` field distinguishes their origin.

### 15.1 Source Comparison

| Attribute | Individual Prediction | Batch Prediction |
|---|---|---|
| Source | `individual` | `batch` |
| Record ID | Required | Required |
| Batch ID | NULL | Required |
| Batch row number | NULL | Required |
| Prediction metadata | Required | Required |
| Measurement fields | Required | Required |
| Storage operation | Single-record insertion | Transactional batch insertion |
| History grouping | Individual record | Batch and individual record |

### 15.2 Advantages of a Shared Table

The shared-table design provides:

- Unified prediction history.
- Consistent measurement storage.
- Common prediction metadata.
- Reusable retrieval functions.
- Combined classification statistics.
- Simplified report integration.
- Reduced duplication of database structures.

Batch-specific information is represented through additional nullable fields.

## 16. Batch Prediction Storage

Batch prediction results are stored using:

```python
save_batch_predictions()
```

The function supports saving multiple prediction records within a single database transaction.

### 16.1 Function Interface

```python
def save_batch_predictions(
    predictions,
    batch_id,
    threshold=0.40,
    model_name="Random Forest",
    model_version="v1.0",
):
```

### 16.2 Expected Prediction Structure

Each prediction supplied to the function contains:

```python
{
    "measurements": {
        "Pregnancies": 2,
        "Glucose": 145,
        "BloodPressure": 78,
        "SkinThickness": 25,
        "Insulin": 110,
        "BMI": 29.5,
        "DiabetesPedigreeFunction": 0.45,
        "Age": 35,
    },
    "probability": 0.570641360863246,
    "classification": "Positive",
    "batch_row_number": 2,
}
```

The batch identifier is supplied separately and shared across all records in the batch.

### 16.3 Batch Preparation

Before opening the database transaction, the repository:

1. Converts the supplied predictions into a list.
2. Rejects empty prediction collections.
3. Validates and normalizes the batch UUID.
4. Prepares each prediction record.
5. Validates prediction metadata.
6. Checks original file row numbers.
7. Rejects duplicate row numbers within the submitted batch.
8. Collects prepared insertion values.

Preparing the complete batch before insertion reduces the possibility of discovering ordinary input validation errors after database writes have started.

### 16.4 Batch Storage Workflow

```mermaid
flowchart TD
    A[Validated Batch Prediction Results] --> B[Prepare Batch Records]
    B --> C[Normalize Batch UUID]
    C --> D[Validate Every Prediction]
    D --> E{Duplicate Row Numbers?}
    E -->|Yes| F[Reject Batch]
    E -->|No| G[Open Database Connection]
    G --> H[Begin Transaction]
    H --> I[Insert Prediction Records]
    I --> J{Insertion Outcome}
    J -->|All Inserted| K[Commit Transaction]
    J -->|All Already Exist| L[Return Already Saved Status]
    J -->|Mixed Insertions and Conflicts| M[Raise Error]
    J -->|Database Error| M
    M --> N[Rollback Transaction]
    K --> O[Return Saved Record IDs]
```

### 16.5 Explicit Batch Saving

Unlike the individual prediction workflow, batch prediction results are saved through an explicit user action.

This allows users to review validation results, prediction summaries, and generated classifications before committing the accepted records to persistent storage.

Only processed prediction records are supplied to the repository.

Excluded records and original validation error details are not stored by the current batch insertion function.

## 17. Batch Identification Using UUID

Every saved batch is associated with a unique batch identifier.

The repository validates batch identifiers using Python's `UUID` class.

### 17.1 UUID Normalization

```python
def _normalize_batch_id(batch_id):
    try:
        return UUID(str(batch_id))
    except (ValueError, TypeError, AttributeError):
        raise ValueError("Invalid batch ID.") from None
```

### 17.2 Purpose of UUID-Based Identification

UUID-based batch identification supports:

- Unique batch grouping.
- Retrieval of related prediction records.
- Duplicate prevention.
- Retry-safe batch saving.
- Batch-level statistics.
- Identification without relying on uploaded filenames.

The repository normalizes supplied UUID values rather than generating new batch identifiers itself.

Batch identifier generation is handled by the application workflow before repository insertion.

### 17.3 Example Batch Identifier

```text
550e8400-e29b-41d4-a716-446655440000
```

This is an illustrative UUID rather than an actual stored project batch identifier.

### 17.4 Batch Record Organization

| Prediction ID | Source | Batch ID | File Row |
|---:|---|---|---:|
| 101 | batch | Batch A | 2 |
| 102 | batch | Batch A | 3 |
| 103 | batch | Batch A | 6 |
| 104 | individual | NULL | NULL |
| 105 | batch | Batch B | 2 |
| 106 | batch | Batch B | 3 |

The example demonstrates how multiple prediction records can belong to different logical batches while sharing the same database table.

## 18. Original File Row Tracking

Batch predictions preserve the original row number from the uploaded file.

The row number is stored in:

```text
batch_row_number
```

### 18.1 Purpose

Original file row tracking allows users to:

- Identify the source of a stored prediction.
- Match prediction results with uploaded records.
- Preserve row references after invalid records are excluded.
- Review saved batches in their original record order.
- Distinguish records with identical measurement values.

### 18.2 Example

| Original File Row | Validation Result | Database Storage |
|---:|---|---|
| 2 | Valid | Saved |
| 3 | Valid | Saved |
| 4 | Invalid | Not saved |
| 5 | Invalid | Not saved |
| 6 | Valid | Saved |
| 7 | Invalid | Not saved |
| 8 | Valid with warning | Saved |

The stored batch row numbers would be:

```text
2, 3, 6, 8
```

The original row numbers are preserved rather than renumbering the accepted records sequentially.

## 19. Duplicate Prevention

The repository implements duplicate prevention at two levels.

### 19.1 Application-Level Duplicate Detection

Before database insertion, the repository maintains a set of encountered batch row numbers.

```python
row_numbers = set()
```

Each prepared record is checked against this collection.

```python
if row_number in row_numbers:
    raise ValueError(
        f"Duplicate row number in batch: {row_number}."
    )
```

This prevents multiple submitted records from using the same original row number within a single batch-saving request.

### 19.2 Database-Level Conflict Handling

The batch insertion query uses PostgreSQL conflict handling.

```sql
ON CONFLICT (batch_id, batch_row_number)
WHERE source = 'batch'
DO NOTHING
RETURNING id;
```

The conflict target combines:

- Batch identifier.
- Original file row number.

The same original row number can exist in different batches because their batch identifiers differ.

### 19.3 Required Unique Index

The conflict-handling implementation requires a compatible unique index or equivalent unique inference target in PostgreSQL.

A compatible partial unique index can be defined as:

```sql
CREATE UNIQUE INDEX IF NOT EXISTS
    predictions_batch_row_unique
ON public.predictions (
    batch_id,
    batch_row_number
)
WHERE source = 'batch';
```

The SQL statement illustrates the database-side requirement of the repository's conflict-handling implementation.

The actual index definition and name should be verified in the Supabase database configuration.

### 19.4 Duplicate Measurement Values

Duplicate measurement values are different from duplicate batch record identifiers.

Two records containing identical measurements may still be stored when their original file row numbers differ.

The uniqueness mechanism identifies records using their batch UUID and original row number rather than their measurement values.

## 20. Transaction Management

Batch prediction storage uses an explicit database transaction.

```python
with get_connection() as connection:
    with connection.transaction():
        with connection.cursor() as cursor:
            ...
```

### 20.1 Purpose of Transactions

Transactions allow multiple database operations to be treated as a single logical unit.

The batch storage transaction helps prevent incomplete batch insertion when an error occurs during processing.

### 20.2 Successful Transaction

When every prepared record is inserted successfully:

- Each generated record ID is collected.
- The transaction completes successfully.
- The inserted records become persistent.
- The repository returns the batch-saving summary.

### 20.3 Failed Transaction

When an exception occurs during insertion:

- The transaction is rolled back.
- New records inserted during that transaction are not committed.
- The error is propagated to the calling application component.

### 20.4 Partial Conflict Detection

The repository also checks whether only some submitted records were inserted.

```python
if saved_ids and len(saved_ids) != len(prepared_rows):
    raise ValueError(
        "Batch contains previously saved rows. "
        "No new records were saved."
    )
```

This condition prevents a partially overlapping batch-saving request from silently adding new records to an existing batch.

Raising the exception inside the transaction causes the newly inserted records to be rolled back.

Previously committed records remain unchanged.

### 20.5 Transaction Outcomes

| Scenario | Database Behavior |
|---|---|
| All records are new | Insert and commit all records |
| All records already exist | Skip all conflicting records |
| Some records already exist | Roll back newly inserted records |
| Invalid record before insertion | Reject batch before transaction |
| Database error during insertion | Roll back transaction |

The transaction strategy improves consistency between the batch-saving operation and persistent database state.

## 21. Batch Saving Idempotency

Idempotency describes the ability to repeat an operation without unintentionally producing additional effects.

The batch-saving implementation supports key-based retry behavior using:

```text
batch_id + batch_row_number
```

### 21.1 First Save Attempt

When a batch is saved for the first time, all valid prediction records are inserted.

### 21.2 Repeated Save Attempt

When the same batch UUID and row numbers are submitted again, the database conflict-handling mechanism skips existing records.

If every submitted record already exists, the repository returns an already-saved status.

### 21.3 Example

| Save Attempt | Submitted Records | Inserted | Skipped |
|---|---:|---:|---:|
| First attempt | 5 | 5 | 0 |
| Repeated attempt | 5 | 0 | 5 |
| Further retry | 5 | 0 | 5 |

### 21.4 Idempotency Limitations

The duplicate prevention mechanism compares batch identifiers and row numbers.

It does not compare the complete measurement values or prediction metadata of conflicting records.

Therefore, the repository does not independently verify that a repeated batch-saving request contains exactly the same content as the previously saved batch.

Retry safety depends on reusing the original batch identifier for the same logical batch.

Generating a new UUID for an identical uploaded file creates a separate logical batch.

Individual prediction insertion does not implement the same batch-based idempotency mechanism.

## 22. Batch Saving Result Structure

After a successful batch-saving operation or a fully conflicting retry, the repository returns a structured dictionary.

```python
{
    "batch_id": str(batch_id),
    "total_records": len(prepared_rows),
    "saved_count": len(saved_ids),
    "skipped_count": len(prepared_rows) - len(saved_ids),
    "prediction_ids": saved_ids,
    "already_saved": len(saved_ids) == 0,
}
```

### 22.1 Returned Fields

| Field | Description |
|---|---|
| `batch_id` | String representation of the batch UUID |
| `total_records` | Total submitted prediction records |
| `saved_count` | Number of newly inserted records |
| `skipped_count` | Number of conflicting records skipped |
| `prediction_ids` | IDs of newly inserted records |
| `already_saved` | Indicates that no new records were inserted |

### 22.2 Successful Save Example

```python
{
    "batch_id": "550e8400-e29b-41d4-a716-446655440000",
    "total_records": 5,
    "saved_count": 5,
    "skipped_count": 0,
    "prediction_ids": [101, 102, 103, 104, 105],
    "already_saved": False,
}
```

### 22.3 Repeated Save Example

```python
{
    "batch_id": "550e8400-e29b-41d4-a716-446655440000",
    "total_records": 5,
    "saved_count": 0,
    "skipped_count": 5,
    "prediction_ids": [],
    "already_saved": True,
}
```

These examples use illustrative identifiers.

The returned structure allows the application interface to distinguish successful insertion from a repeated save operation.

A partially conflicting batch raises an exception instead of returning a successful summary.

## 23. Reusable Query Filtering

The repository provides a shared internal filtering function:

```python
_build_filters()
```

This function constructs SQL filtering conditions and their associated parameter values.

### 23.1 Function Interface

```python
def _build_filters(
    classification=None,
    search_id=None,
    start_date=None,
    end_date=None,
    source=None,
    batch_id=None,
):
```

### 23.2 Supported Filters

| Filter | Description |
|---|---|
| `classification` | Positive or Negative predictions |
| `search_id` | Exact prediction record ID |
| `start_date` | Earliest included UTC date |
| `end_date` | Latest included UTC date |
| `source` | Individual or batch prediction source |
| `batch_id` | Specific batch UUID |

All filters are optional.

### 23.3 Filter Combination

When multiple filters are supplied, their conditions are combined using SQL `AND`.

For example:

```sql
WHERE classification = %s
AND source = %s
```

This retrieves records that satisfy both conditions.

### 23.4 Filter Output

The function returns:

```python
where_sql, parameters
```

The SQL fragment contains the applicable filtering conditions.

The parameter list contains the corresponding values in the correct order.

### 23.5 Filter Reusability

The same filtering function is used by:

```python
get_all_predictions()
get_prediction_count()
```

This ensures that prediction retrieval and record counting apply the same filtering logic.

Consistent filtering is particularly important when calculating pagination and displaying filtered history summaries.

### 23.6 Filter Validation

The function rejects:

- Unsupported classification labels.
- Unsupported prediction sources.
- Invalid batch UUIDs.
- Start dates occurring after end dates.
- Batch IDs combined with the individual prediction source.

Prediction IDs are converted into integers before query execution.

## 24. UTC-Based Date Filtering

The repository implements date filtering using timezone-aware UTC timestamps.

This provides a consistent interpretation of date boundaries regardless of the application user's local timezone.

### 24.1 Start Date

The start date is converted into midnight at the beginning of the selected date.

```python
datetime.combine(
    start_date,
    time.min,
    tzinfo=timezone.utc,
)
```

The corresponding SQL condition is:

```sql
created_at >= %s
```

### 24.2 End Date

The end date is converted into midnight at the beginning of the following day.

```python
datetime.combine(
    end_date + timedelta(days=1),
    time.min,
    tzinfo=timezone.utc,
)
```

The corresponding SQL condition is:

```sql
created_at < %s
```

### 24.3 Inclusive Date Selection

Although the SQL end boundary is exclusive, the selected end date is included in the requested date range.

For example, selecting November 28 through November 30 produces the following logical boundaries:

```text
Start: 2026-11-28 00:00:00 UTC
End:   2026-12-01 00:00:00 UTC
```

The query includes records created on November 28, November 29, and November 30.

### 24.4 Advantages of Exclusive Upper Boundaries

Using the beginning of the following day avoids relying on an artificial end-of-day value such as `23:59:59`.

This allows records containing fractional-second timestamps near midnight to be included correctly.

### 24.5 Timezone Considerations

The filtering implementation interprets selected dates in UTC.

These boundaries may differ from calendar-day boundaries in a user's local timezone.

The database timestamp configuration should remain compatible with the repository's timezone-aware query parameters.

## 25. Prediction Retrieval

Stored prediction records are retrieved using:

```python
get_all_predictions()
```

### 25.1 Function Interface

```python
def get_all_predictions(
    classification=None,
    search_id=None,
    start_date=None,
    end_date=None,
    limit=50,
    offset=0,
    source=None,
    batch_id=None,
):
```

### 25.2 SQL Query Structure

```sql
SELECT *
FROM public.predictions
WHERE ...
ORDER BY created_at DESC, id DESC
LIMIT %s OFFSET %s;
```

The `WHERE` clause is included only when filters are supplied.

### 25.3 Record Ordering

Records are ordered using:

```sql
ORDER BY created_at DESC, id DESC
```

This displays the newest records first.

The record ID acts as a secondary ordering field when multiple records share the same creation timestamp.

### 25.4 Dictionary-Based Results

The repository uses Psycopg's `dict_row` row factory.

```python
with connection.cursor(
    row_factory=dict_row
) as cursor:
```

Retrieved records are returned as dictionaries rather than positional tuples.

For example:

```python
{
    "id": 101,
    "glucose": 145,
    "bmi": 29.5,
    "probability": 0.5706,
    "classification": "Positive",
    "source": "individual",
}
```

The example shows a subset of the fields returned by the query.

Dictionary-based records allow application components to access values using meaningful column names.

### 25.5 Retrieval Examples

Retrieve the 50 most recent predictions:

```python
records = get_all_predictions()
```

Retrieve positive individual predictions:

```python
records = get_all_predictions(
    classification="Positive",
    source="individual",
)
```

Retrieve records from a specific batch:

```python
records = get_all_predictions(
    source="batch",
    batch_id=batch_id,
)
```

Retrieve a limited number of records:

```python
records = get_all_predictions(
    limit=10,
    offset=0,
)
```

## 26. Pagination

The repository supports database-level pagination using SQL `LIMIT` and `OFFSET`.

### 26.1 Pagination Parameters

| Parameter | Default | Accepted Range |
|---|---:|---|
| `limit` | 50 | 1–500 |
| `offset` | 0 | Non-negative integer |

Both values are converted to integers before validation.

### 26.2 Pagination Formula

For a page size of 10 records:

```text
Offset = (Page Number - 1) × Page Size
```

### 26.3 Example

| Page | Limit | Offset |
|---:|---:|---:|
| 1 | 10 | 0 |
| 2 | 10 | 10 |
| 3 | 10 | 20 |
| 4 | 10 | 30 |
| 5 | 10 | 40 |

### 26.4 Pagination Query

```sql
SELECT *
FROM public.predictions
ORDER BY created_at DESC, id DESC
LIMIT 10 OFFSET 20;
```

This query retrieves the third page when the page size is 10.

### 26.5 Pagination Advantages

Database-level pagination provides:

- Smaller result sets.
- Reduced data transfer.
- Lower application memory usage.
- Improved history navigation.
- Controlled record retrieval.

### 26.6 Pagination Limitations

Offset-based pagination can become less efficient for very large offsets.

New records inserted between page requests may also change the records associated with a particular offset.

Cursor-based pagination could be introduced if the prediction history grows substantially.

## 27. Prediction Retrieval by ID

The repository provides a dedicated function for retrieving one prediction record.

```python
get_prediction_by_id(prediction_id)
```

### 27.1 SQL Query

```sql
SELECT *
FROM public.predictions
WHERE id = %s;
```

### 27.2 Function Behavior

The function:

1. Converts the supplied prediction ID into an integer.
2. Establishes a database connection.
3. Executes a parameterized SQL query.
4. Retrieves one matching record.
5. Returns the record as a dictionary.

If no matching record exists, the function returns `None`.

### 27.3 Application Use Cases

Prediction retrieval by ID supports:

- Viewing detailed prediction information.
- Searching historical prediction records.
- Loading saved What-If simulation baselines.
- Preparing saved prediction reports.
- Accessing original model measurements.

## 28. Prediction Counting

The repository provides:

```python
get_prediction_count()
```

This function returns the number of prediction records matching the supplied filters.

### 28.1 Function Interface

```python
def get_prediction_count(
    classification=None,
    search_id=None,
    start_date=None,
    end_date=None,
    source=None,
    batch_id=None,
):
```

### 28.2 SQL Query

```sql
SELECT COUNT(*)
FROM public.predictions
WHERE ...;
```

The function returns the count as a single numerical value.

### 28.3 Counting Examples

Count all prediction records:

```python
total = get_prediction_count()
```

Count positive predictions:

```python
positive = get_prediction_count(
    classification="Positive"
)
```

Count individual predictions:

```python
individual = get_prediction_count(
    source="individual"
)
```

Count batch prediction records:

```python
batch = get_prediction_count(
    source="batch"
)
```

### 28.4 Pagination Integration

The total number of matching records can be used to calculate the number of available history pages.

```text
Total Pages = Ceiling(
    Total Matching Records / Page Size
)
```

For example, 53 matching records with a page size of 10 require six pages.

### 28.5 Consistent Filtering

Because retrieval and counting share `_build_filters()`, both operations use consistent SQL filtering conditions.

The operations are executed separately, however, so concurrent database changes may cause their results to differ temporarily.

## 29. Saved Batch Retrieval

The repository supports retrieving all records belonging to a particular batch.

```python
get_batch_predictions(batch_id)
```

### 29.1 SQL Query

```sql
SELECT *
FROM public.predictions
WHERE source = 'batch'
  AND batch_id = %s
ORDER BY batch_row_number ASC;
```

### 29.2 Retrieval Behavior

The function:

- Validates the batch UUID.
- Restricts retrieval to batch prediction records.
- Selects records belonging to the specified batch.
- Orders results by original file row number.
- Returns records as dictionaries.

### 29.3 Original Record Ordering

Unlike general prediction history, which is ordered by creation time, saved batch records are ordered using:

```sql
ORDER BY batch_row_number ASC
```

This reconstructs the accepted records in their original uploaded file order.

### 29.4 Use Cases

Saved batch retrieval supports:

- Reviewing historical batch results.
- Displaying batch-specific prediction records.
- Examining individual records within a batch.
- Preparing batch-level summaries.
- Exporting available saved prediction information.

The function retrieves the complete matching batch rather than applying the general prediction pagination limit.

## 30. Saved Batch Aggregation

The repository provides:

```python
get_available_batches()
```

This function retrieves grouped batch information and summary statistics directly from PostgreSQL.

### 30.1 SQL Aggregation Query

```sql
SELECT
    batch_id,
    MIN(created_at) AS created_at,
    COUNT(*) AS total_predictions,
    COUNT(*) FILTER (
        WHERE classification = 'Positive'
    ) AS positive_count,
    COUNT(*) FILTER (
        WHERE classification = 'Negative'
    ) AS negative_count,
    AVG(probability) AS average_probability
FROM public.predictions
WHERE source = 'batch'
  AND batch_id IS NOT NULL
GROUP BY batch_id
ORDER BY MIN(created_at) DESC;
```

### 30.2 Returned Statistics

| Field | Description |
|---|---|
| `batch_id` | Unique batch identifier |
| `created_at` | Earliest stored record creation time in the batch |
| `total_predictions` | Total stored prediction records |
| `positive_count` | Number of positive predictions |
| `negative_count` | Number of negative predictions |
| `average_probability` | Mean positive-class model probability |

### 30.3 Grouping Logic

The query uses:

```sql
GROUP BY batch_id
```

This combines all stored records associated with the same batch UUID into a single summary result.

### 30.4 Conditional Aggregation

PostgreSQL's `FILTER` clause calculates classification-specific counts.

```sql
COUNT(*) FILTER (
    WHERE classification = 'Positive'
)
```

This allows the repository to calculate positive and negative counts within the same grouped query.

### 30.5 Average Probability

The average probability is calculated using:

```sql
AVG(probability)
```

Conceptually:

```text
Average Probability =
    Sum of Stored Probabilities / Number of Probabilities
```

The returned value remains on the original probability scale from zero to one.

The application can multiply it by 100 for percentage-based display.

### 30.6 Illustrative Batch Summary

| Statistic | Value |
|---|---:|
| Total stored predictions | 5 |
| Positive predictions | 3 |
| Negative predictions | 2 |
| Positive prediction rate | 60% |
| Negative prediction rate | 40% |
| Average probability | 45.95% |

The positive and negative prediction rates can be derived from the returned counts.

They are not returned directly as separate fields by `get_available_batches()`.

### 30.7 Database-Side Aggregation

Performing aggregation in PostgreSQL reduces the need to retrieve every prediction record solely to calculate batch-level counts and averages.

The returned summaries can be used directly by the application interface.

## 31. Prediction History Integration

Prediction History uses the repository to retrieve and organize persistent prediction records.

The application provides separate views for combined history, individual predictions, and saved batches.

### 31.1 All Records

The combined history view can retrieve both individual and batch prediction records.

Supported repository operations include:

- General prediction retrieval.
- Classification filtering.
- Exact prediction ID search.
- Source filtering.
- Date filtering.
- Record counting.
- Pagination.

### 31.2 Individual Predictions

Individual prediction records are retrieved using:

```python
get_all_predictions(
    source="individual"
)
```

This excludes records generated through batch prediction.

### 31.3 Saved Batches

The saved batch view obtains grouped batch information using:

```python
get_available_batches()
```

After a batch is selected, its associated prediction records can be retrieved using:

```python
get_batch_predictions(batch_id)
```

### 31.4 Prediction Details

A selected prediction record can provide:

- Prediction ID.
- Record creation timestamp.
- Original input measurements.
- Positive-class probability.
- Predicted classification.
- Classification threshold.
- Model name.
- Model version.
- Prediction source.
- Associated batch information.

### 31.5 History Retrieval Architecture

```mermaid
flowchart TD
    A[Prediction History] --> B{History View}
    B --> C[All Records]
    B --> D[Individual Predictions]
    B --> E[Saved Batches]

    C --> F[Shared Query Filters]
    D --> F

    F --> G[get_all_predictions]
    F --> H[get_prediction_count]

    E --> I[get_available_batches]
    I --> J[Select Batch]
    J --> K[get_batch_predictions]

    G --> L[(PostgreSQL)]
    H --> L
    I --> L
    K --> L

    L --> M[History Tables and Details]
```

## 32. What-If Simulator Integration

The What-If Prediction Simulator uses the database to retrieve previously saved prediction measurements.

### 32.1 Saved Baseline Retrieval

The simulator requests up to 50 recent prediction records.

```python
get_all_predictions(
    limit=50,
    offset=0,
)
```

Users can select an available prediction as the original simulation baseline.

### 32.2 Selected Record Retrieval

After a record is selected, the simulator retrieves its details using:

```python
get_prediction_by_id(selected_id)
```

The stored measurements are converted into the feature naming convention expected by the trained model.

### 32.3 Baseline Recalculation

The simulator uses the stored measurements as input to the currently loaded machine learning pipeline.

The original baseline probability is recalculated using the current model and classification threshold.

Consequently, the recalculated probability may differ from the historical stored probability if model settings or numerical precision have changed.

### 32.4 Read-Only Simulation Behavior

The simulator does not automatically insert hypothetical prediction results into the database.

Original stored prediction records remain unchanged.

This separates actual saved prediction submissions from temporary hypothetical model exploration.

Detailed simulator functionality is documented in `docs/what_if_simulator.md`.

## 33. Report Generation Integration

The database provides historical prediction information that can be used by the report-generation system.

### 33.1 Individual Prediction Reports

Stored individual prediction records provide:

- Prediction identification.
- Original measurements.
- Stored probability.
- Stored classification.
- Model metadata.
- Record creation time.

### 33.2 Prediction History Reports

Historical records can be retrieved using the repository's filtering and pagination functions.

When generating reports containing more records than a single retrieval limit permits, the calling application must retrieve the required records across multiple requests.

### 33.3 Saved Batch Information

Saved batch retrieval and aggregation functions provide the stored predictions and batch-level statistics required for historical batch analysis.

### 33.4 Report Storage Behavior

The repository does not store generated PDF files.

PDF reports are generated by the application using the available prediction information.

### 33.5 Historical Data Limitations

The database repository does not store:

- Original uploaded CSV or Excel files.
- Excluded batch records.
- Complete batch validation error tables.
- Original validation warning details.
- Generated PDF files.
- Complete hypothetical simulation sessions.

Historical reports can only reproduce information that remains available in the stored prediction records or other supplied application data.

## 34. SQL Query Security

The repository uses parameterized SQL queries through Psycopg.

### 34.1 Parameterized Query Example

```python
cursor.execute(
    "SELECT * FROM public.predictions WHERE id = %s;",
    (int(prediction_id),),
)
```

The SQL statement and parameter values are supplied separately.

### 34.2 Benefits

Parameterized queries help:

- Prevent user-supplied values from being interpreted as SQL syntax.
- Reduce SQL injection exposure.
- Maintain consistent value handling.
- Improve query readability.
- Simplify database parameter conversion.

### 34.3 Dynamic SQL Construction

The repository constructs certain SQL fragments dynamically.

These include:

- Insertion column lists.
- Parameter placeholder lists.
- Optional filtering conditions.

The dynamic fragments are constructed using predefined column names and internally controlled SQL conditions.

User-supplied filter values are passed through query parameters rather than directly inserted into SQL fragments.

### 34.4 Classification and Source Restrictions

Classification values are restricted to:

```text
Positive
Negative
```

Prediction sources are restricted to:

```text
individual
batch
```

These restrictions provide additional input consistency before database query execution.

### 34.5 Security Scope

Parameterized queries reduce SQL injection risks but do not independently provide:

- User authentication.
- User-specific record authorization.
- Database permission enforcement.
- Protection against every application security vulnerability.

Database security requires additional controls beyond query parameterization.

## 35. Database Access Control

The application connects to PostgreSQL using credentials supplied through Streamlit Secrets.

### 35.1 Required Application Permissions

Based on the repository's implemented operations, the database account requires permissions to:

- Connect to the configured database.
- Access the relevant database schema.
- Select prediction records.
- Insert prediction records.
- Access record identifiers returned during insertion.
- Use any required identifier-generation sequences.

The exact privileges depend on the deployed PostgreSQL schema.

### 35.2 Principle of Least Privilege

The application should use a restricted database account rather than an unrestricted administrative account.

Permissions should be limited to operations required by the application.

The current repository does not implement:

- Prediction updates.
- Prediction deletion.
- Database schema modification.
- Database administration.
- User account management.

These operations are not required by the repository's current public interface.

### 35.3 Row-Level Security

PostgreSQL Row-Level Security can restrict access to database records through database-side policies.

Supabase supports configuring these policies independently of the application source code.

The deployed database role, grants, and Row-Level Security policies must be verified directly in Supabase.

The repository source files alone do not establish the exact active database permissions.

### 35.4 Application Authentication

UODA DiaML does not currently implement an application-level user authentication system.

Prediction records are therefore not associated with individual authenticated application users.

The current shared prediction history must not be treated as a private patient-specific medical record system.

## 36. Data Privacy and Educational Use

UODA DiaML is an educational machine learning application.

The database stores health-related measurements and model-generated prediction information.

Although the repository does not include dedicated fields for names, addresses, contact information, or patient identification numbers, health-related measurements can still constitute sensitive information.

### 36.1 Stored Information

The repository stores:

- Eight health-related model input features.
- Model-generated prediction probabilities.
- Predicted classifications.
- Model configuration metadata.
- Prediction source information.
- Batch identifiers and original row references.

### 36.2 Responsible Data Usage

Users should use synthetic, demonstration, or appropriately authorized educational data.

Real identifiable patient information should not be submitted to a publicly accessible deployment of the application.

### 36.3 Shared History Limitations

The current repository does not include user ownership fields or user-specific access filters.

Consequently, application-level isolation between different users' prediction records is not implemented.

### 36.4 Medical Limitations

Stored predictions represent machine learning outputs.

They do not constitute:

- Confirmed medical diagnoses.
- Verified patient medical records.
- Clinical treatment recommendations.
- Clinically validated individual risk assessments.

The database integration supports educational prediction management rather than production healthcare record management.

## 37. Error Handling

The repository performs explicit validation and relies on controlled exception propagation for database failures.

### 37.1 Validation Errors

| Error Scenario | Repository Behavior |
|---|---|
| Unsupported classification | Raise `ValueError` |
| Probability outside accepted range | Raise `ValueError` |
| Threshold outside accepted range | Raise `ValueError` |
| Inconsistent probability and classification | Raise `ValueError` |
| Missing measurements | Raise `ValueError` |
| Unsupported prediction source | Raise `ValueError` |
| Batch metadata supplied for individual prediction | Raise `ValueError` |
| Missing batch metadata | Raise `ValueError` |
| Invalid batch UUID | Raise `ValueError` |
| Invalid batch row number | Reject insertion preparation |
| Duplicate row number in submitted batch | Raise `ValueError` |
| Empty batch | Raise `ValueError` |
| Invalid date range | Raise `ValueError` |
| Invalid pagination limit | Raise `ValueError` |
| Negative pagination offset | Raise `ValueError` |
| Partial batch insertion conflict | Raise `ValueError` and roll back |

### 37.2 Database Connection Errors

Database connection failures may occur because of:

- Missing secrets configuration.
- Incorrect database credentials.
- Network connectivity problems.
- Incorrect database host or port.
- Database service unavailability.
- SSL configuration problems.
- Connection establishment timeout.
- Database driver installation problems.

The connection module does not suppress these exceptions.

They are propagated to the calling application component.

### 37.3 Query Execution Errors

SQL execution may fail because of:

- Missing database tables.
- Incompatible table definitions.
- Insufficient database permissions.
- Missing required unique indexes.
- Database constraint violations.
- Connection interruptions.
- Incompatible parameter values.

The calling application is responsible for displaying appropriate user-facing feedback.

### 37.4 Transaction Failure Handling

The batch-saving transaction ensures that newly inserted records are rolled back when an exception occurs before transaction completion.

This avoids silently committing a partially successful batch.

## 38. Performance Considerations

### 38.1 Database-Level Filtering

Filtering is performed within PostgreSQL rather than retrieving the complete prediction table and filtering it exclusively in Python.

This reduces unnecessary data transfer for filtered history requests.

### 38.2 Pagination

The general retrieval function limits each query to a maximum of 500 records.

Pagination reduces the amount of prediction data loaded for ordinary history navigation.

### 38.3 Database-Side Counting

The repository uses `COUNT(*)` to calculate matching record totals without retrieving complete measurement records.

### 38.4 Database-Side Aggregation

Saved batch summaries are calculated using PostgreSQL aggregation functions.

This avoids performing all batch grouping and summary calculations in the application.

### 38.5 Connection Management

Connections are opened when repository functions are called and closed through context managers.

This provides straightforward resource management.

However, establishing new connections for frequent repository calls introduces connection overhead.

The current connection module does not implement an application-managed connection pool.

### 38.6 Batch Insertion Strategy

Batch records are inserted individually inside a shared transaction.

This supports per-record identifier retrieval and conflict detection.

For larger batches, alternative insertion strategies such as multi-row insertion or staging-table-based processing could improve throughput.

### 38.7 Indexing Considerations

Indexes may improve query performance for commonly accessed fields.

Potential indexing candidates include:

- `created_at`
- `classification`
- `source`
- `batch_id`
- `batch_row_number`

The batch conflict-handling implementation specifically requires a compatible unique index or inference target.

Additional indexes should be evaluated using actual query patterns and PostgreSQL execution plans.

The repository source does not independently confirm which optional performance indexes exist in the deployed database.

## 39. Repository Function Reference

### 39.1 Connection Functions

| Function | Responsibility | Return Value |
|---|---|---|
| `get_connection()` | Establish PostgreSQL connection | Connection object |
| `test_connection()` | Verify database connectivity | Database identity tuple |

### 39.2 Internal Repository Functions

| Function | Responsibility | Return Value |
|---|---|---|
| `_normalize_batch_id()` | Validate and normalize batch identifier | UUID object |
| `_prepare_prediction_values()` | Validate and arrange insertion values | List |
| `_build_filters()` | Construct SQL filters and parameters | Tuple |

### 39.3 Prediction Storage Functions

| Function | Responsibility | Return Value |
|---|---|---|
| `save_prediction()` | Save individual prediction | Prediction ID |
| `save_batch_predictions()` | Save batch prediction records transactionally | Dictionary |

### 39.4 Prediction Retrieval Functions

| Function | Responsibility | Return Value |
|---|---|---|
| `get_all_predictions()` | Retrieve filtered and paginated records | List of dictionaries |
| `get_prediction_by_id()` | Retrieve a specific prediction | Dictionary or `None` |
| `get_prediction_count()` | Count matching prediction records | Integer |

### 39.5 Batch Retrieval Functions

| Function | Responsibility | Return Value |
|---|---|---|
| `get_batch_predictions()` | Retrieve records belonging to a batch | List of dictionaries |
| `get_available_batches()` | Retrieve grouped batch summaries | List of dictionaries |

## 40. Development Challenges and Solutions

### 40.1 Persistent Prediction Storage

**Challenge:** Streamlit session state does not provide permanent prediction storage.

**Solution:** Integrate a cloud-hosted PostgreSQL database for persistent prediction records.

### 40.2 Database Credential Protection

**Challenge:** Hardcoded database credentials could be exposed through the public source code repository.

**Solution:** Retrieve connection settings through Streamlit Secrets and exclude the local secrets file from version control.

### 40.3 Feature Naming Compatibility

**Challenge:** Machine learning feature names differ from database column naming conventions.

**Solution:** Maintain an explicit feature-to-database column mapping.

### 40.4 Individual and Batch Record Organization

**Challenge:** Both prediction types must remain accessible through a unified history interface.

**Solution:** Use a shared predictions table with source and batch metadata fields.

### 40.5 Batch Identification

**Challenge:** Multiple prediction records must remain associated with their original batch.

**Solution:** Assign a common UUID to all records belonging to the same batch.

### 40.6 Original File Row Preservation

**Challenge:** Excluding invalid uploaded records can change the position of accepted records.

**Solution:** Preserve original uploaded file row numbers in the database.

### 40.7 Duplicate Batch Saving

**Challenge:** Repeated save actions may create duplicate prediction records.

**Solution:** Combine application-level row number checks with PostgreSQL conflict handling.

### 40.8 Partial Batch Insertion

**Challenge:** Database errors or partial conflicts may result in incomplete batch storage.

**Solution:** Execute batch insertion within a transaction and roll back partial insertions.

### 40.9 Consistent History Filtering

**Challenge:** Record retrieval and record counting may produce inconsistent results if implemented using different filtering logic.

**Solution:** Reuse the `_build_filters()` function for both operations.

### 40.10 Date Boundary Handling

**Challenge:** Date filtering must correctly include all records created during the selected final date.

**Solution:** Use UTC-based inclusive start boundaries and exclusive next-day end boundaries.

### 40.11 Historical Batch Statistics

**Challenge:** Calculating summaries by loading every stored prediction increases application processing requirements.

**Solution:** Use PostgreSQL grouping, conditional counting, and average calculations.

### 40.12 Database Resource Management

**Challenge:** Database connections and cursors must be released after operations.

**Solution:** Use Python context managers throughout the connection and repository modules.

## 41. Database Integration Testing

The following scenarios define the expected verification coverage for the database integration.

### 41.1 Connection Testing

| Test ID | Scenario | Expected Result |
|---|---|---|
| DB-01 | Connect using valid configuration | Connection established |
| DB-02 | Execute connectivity test | Database identity returned |
| DB-03 | Supply incorrect credentials | Connection rejected |
| DB-04 | Database unavailable | Connection exception |
| DB-05 | Required secrets missing | Configuration error |

### 41.2 Individual Prediction Testing

| Test ID | Scenario | Expected Result |
|---|---|---|
| DB-06 | Save valid individual prediction | Record inserted |
| DB-07 | Retrieve generated prediction ID | Valid identifier returned |
| DB-08 | Submit unsupported classification | Validation error |
| DB-09 | Submit invalid probability | Validation error |
| DB-10 | Submit invalid threshold | Validation error |
| DB-11 | Submit inconsistent classification | Validation error |
| DB-12 | Omit required measurement | Validation error |
| DB-13 | Supply batch metadata for individual source | Validation error |

### 41.3 Batch Storage Testing

| Test ID | Scenario | Expected Result |
|---|---|---|
| DB-14 | Save valid batch | All records inserted |
| DB-15 | Save empty batch | Validation error |
| DB-16 | Supply invalid batch UUID | Validation error |
| DB-17 | Omit batch row number | Validation error |
| DB-18 | Supply fractional row number | Validation error |
| DB-19 | Supply duplicate row numbers | Batch rejected |
| DB-20 | Save the same batch again | Existing records skipped |
| DB-21 | Submit partially overlapping batch | New insertions rolled back |
| DB-22 | Database error during batch insertion | Transaction rolled back |
| DB-23 | Retrieve saved batch identifiers | Correct batch UUID returned |
| DB-24 | Save batch with excluded source rows | Original row references preserved |

### 41.4 Retrieval and Filtering Testing

| Test ID | Scenario | Expected Result |
|---|---|---|
| DB-25 | Retrieve all prediction records | Records returned |
| DB-26 | Retrieve prediction by existing ID | Matching record returned |
| DB-27 | Retrieve nonexistent prediction ID | `None` returned |
| DB-28 | Filter positive predictions | Only positive records returned |
| DB-29 | Filter negative predictions | Only negative records returned |
| DB-30 | Filter individual predictions | Individual records returned |
| DB-31 | Filter batch predictions | Batch records returned |
| DB-32 | Filter using valid date range | Matching UTC dates returned |
| DB-33 | Supply reversed date range | Validation error |
| DB-34 | Filter by batch UUID | Matching batch records returned |
| DB-35 | Combine individual source and batch ID | Validation error |

### 41.5 Pagination and Aggregation Testing

| Test ID | Scenario | Expected Result |
|---|---|---|
| DB-36 | Retrieve first page | Correct initial records returned |
| DB-37 | Retrieve subsequent page | Offset applied |
| DB-38 | Supply invalid limit | Validation error |
| DB-39 | Supply negative offset | Validation error |
| DB-40 | Count filtered records | Matching count returned |
| DB-41 | Retrieve complete saved batch | Records ordered by original row |
| DB-42 | Retrieve available batches | Grouped summaries returned |
| DB-43 | Calculate positive and negative counts | Correct classification totals |
| DB-44 | Calculate average probability | Correct stored probability mean |

### 41.6 Application Integration Testing

| Test ID | Scenario | Expected Result |
|---|---|---|
| DB-45 | Submit individual prediction | Prediction available in history |
| DB-46 | Save completed batch | Batch available in saved batches |
| DB-47 | Restart application | Previously saved records remain available |
| DB-48 | Load saved What-If baseline | Original measurements retrieved |
| DB-49 | Modify What-If measurements | Original stored record remains unchanged |
| DB-50 | Generate historical prediction report | Available stored information included |

These scenarios describe the expected database verification coverage.

They do not represent 50 independently executed automated database tests.

Project-wide automated and manual testing results are maintained in `docs/testing_report.md`.

Live database permissions, schema constraints, transaction behavior, and deployment connectivity require verification against the configured Supabase environment.

## 42. Current Implementation Limitations

### 42.1 No Application-Level Authentication

The application does not currently associate prediction records with authenticated individual users.

User-specific history isolation is not implemented.

### 42.2 No Prediction Editing

The repository does not provide an update function.

Previously stored prediction records cannot be edited through the current repository interface.

### 42.3 No Prediction Deletion Interface

The repository does not provide a prediction deletion function.

Record removal and retention management require separate administrative processes.

### 42.4 Limited Historical Batch Metadata

The database stores processed batch predictions but does not preserve complete original upload metadata.

The repository does not store:

- Original filename.
- Original uploaded file.
- Total excluded records.
- Detailed validation errors.
- Detailed validation warnings.

Consequently, historical batch summaries cannot fully reconstruct the original validation workflow.

### 42.5 No Dedicated Batch Metadata Table

Batch summaries are derived from stored prediction records.

There is no separate batch metadata entity in the current repository implementation.

### 42.6 No Application-Side Connection Pool

The connection module establishes a new connection for each repository operation.

Frequent database operations may introduce additional connection overhead.

### 42.7 No Automatic Retry Mechanism

The repository does not implement automatic retries for transient database connection or query failures.

Batch conflict handling supports retry-safe saving when the same batch identifier is reused, but retries must be initiated by the calling workflow.

### 42.8 Sequential Batch Insertion

Batch records are inserted sequentially within a transaction.

This approach may become less efficient for significantly larger workloads.

### 42.9 Limited Repository-Level Measurement Validation

The repository checks required measurement availability but does not independently enforce all application-level measurement screening rules.

It relies on upstream validation and applicable database constraints.

### 42.10 Rounded Probability Consistency

The general prediction module can return rounded probability values.

If a probability extremely close to the classification threshold is rounded before database insertion, the repository's classification consistency check may reject a classification calculated from the original unrounded probability.

Maintaining raw probability values throughout the persistence workflow would reduce this edge-case risk.

### 42.11 Offset-Based Pagination

Offset-based pagination may become less efficient as the number of stored records grows.

Concurrent insertions may also affect page consistency.

### 42.12 No Formal Migration Framework

The supplied database modules do not implement automated database schema creation or migration management.

Schema changes must be managed separately within the database environment.

### 42.13 No Dedicated Audit Log

The repository does not maintain a separate audit trail of database access, record retrieval, or application actions.

### 42.14 No Persistent Simulation Storage

Hypothetical What-If simulation results are not automatically stored.

### 42.15 Network Dependency

Cloud database functionality depends on network connectivity and database service availability.

The repository does not provide an offline persistence fallback.

## 43. Future Improvements

Potential future database enhancements include:

| Enhancement | Description |
|---|---|
| User Authentication | Associate prediction records with authenticated users |
| User-Specific Authorization | Restrict access to records based on ownership |
| Dedicated Batch Table | Store original filename, upload counts and batch metadata |
| Validation History | Preserve batch validation warnings and excluded-record information |
| Connection Pooling | Reuse database connections efficiently |
| Bulk Insertion | Improve performance for larger batch operations |
| Cursor-Based Pagination | Improve scalability of historical record retrieval |
| Automated Retry Handling | Recover from selected transient database failures |
| Schema Migration Management | Maintain version-controlled database schema changes |
| Database Integration Tests | Expand automated verification using an isolated test database |
| Audit Logging | Record important database and application operations |
| Data Retention Policies | Define controlled storage and deletion periods |
| Backup and Recovery Procedures | Establish documented database recovery processes |
| Monitoring and Logging | Track database availability and operation failures |
| Probability Precision Consistency | Preserve unrounded probabilities throughout prediction storage |
| Simulation Persistence | Store explicitly selected simulation scenarios separately |

These enhancements represent possible future development opportunities rather than features currently implemented in the repository.

## 44. Architectural Design Decisions

The database integration follows several deliberate design principles.

### 44.1 Separation of Concerns

Database operations are separated from Streamlit interface logic and machine learning inference.

### 44.2 Centralized Connection Management

All repository operations use a common connection function.

### 44.3 Shared Prediction Schema

Individual and batch predictions use a unified database structure.

### 44.4 Explicit Batch Identification

UUID-based grouping maintains relationships between batch prediction records.

### 44.5 Transactional Consistency

Batch insertion is performed within a transaction to reduce partial storage failures.

### 44.6 Parameterized SQL

Query values are supplied through parameter binding rather than direct SQL interpolation.

### 44.7 Reusable Query Construction

Retrieval and counting operations share the same filtering implementation.

### 44.8 Persistent and Temporary Data Separation

Saved predictions are maintained in PostgreSQL, while hypothetical simulations and temporary application interactions remain outside persistent prediction storage.

### 44.9 External Configuration

Database credentials are managed through Streamlit Secrets rather than hardcoded source values.

### 44.10 Educational Scope

The database architecture supports an educational machine learning application without introducing the complexity of a complete clinical information management system.

## 45. Conclusion

The database integration of UODA DiaML provides a persistent storage foundation for individual predictions, batch prediction results, historical record retrieval, and saved simulation baselines.

Through the use of Supabase PostgreSQL, Psycopg, external secrets management, and a centralized repository layer, the application separates database operations from machine learning and user interface components.

The implementation incorporates prediction metadata validation, UUID-based batch grouping, original file row tracking, transactional batch insertion, duplicate conflict handling, reusable query filters, UTC-based date filtering, pagination, and database-side aggregation.

These capabilities support the application's Prediction History, Batch Prediction, What-If Prediction Simulator, and personalized reporting features.

The database architecture remains intentionally focused on the requirements of an educational machine learning project. Additional authentication, authorization, privacy controls, schema management, and operational safeguards would be necessary before considering production healthcare use.

---

**Project:** UODA DiaML — Diabetes Prediction & Analytics System

**Group:** Group 6

**Technical Documentation:** Mustabshera Binte Junayed
