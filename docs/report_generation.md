
# Report Generation — UODA DiaML

## 1. Overview

The Personalized Prediction Report Generator is one of the two original features implemented in UODA DiaML.

The feature enables users to generate structured, downloadable PDF reports containing prediction results, submitted measurements, model information, visual analytics, and applicable validation information.

Rather than displaying machine learning results exclusively within the application interface, UODA DiaML provides portable documents that can be downloaded, reviewed, printed, and retained for educational purposes.

The report-generation system is implemented through a centralized PDF generation module that provides reusable document-building components and specialized report-generation functions.

The same reporting infrastructure supports individual predictions, hypothetical simulations, batch prediction results, and previously saved prediction records.

## 2. Objectives

The primary objectives of the report-generation system are:

- Generate personalized prediction reports.
- Present machine learning results in a structured document.
- Provide downloadable PDF files.
- Preserve original submitted measurements.
- Include prediction probabilities and classification thresholds.
- Present model identification and version information.
- Visualize prediction results using PDF-compatible charts.
- Support comparisons between original and simulated predictions.
- Provide analytical reports for batch predictions.
- Support reporting from previously saved prediction records.
- Include applicable validation warnings and errors.
- Maintain consistent project branding.
- Support multi-page documents.
- Generate reports without requiring permanent server-side PDF storage.
- Clearly communicate the educational limitations of the application.

## 3. Original Feature Identification

The Personalized Prediction Report Generator was selected as the second original feature of UODA DiaML.

| Attribute | Description |
|---|---|
| Feature Name | Personalized Prediction Report Generator |
| Feature Category | Original application functionality |
| Primary Output | PDF document |
| Generation Method | Dynamic, server-side document generation |
| Reporting Library | ReportLab |
| Application Framework | Streamlit |
| Data Sources | Current predictions, simulations and saved records |
| Storage Method | In-memory PDF generation |
| Primary Purpose | Portable prediction reporting and educational analysis |

The feature extends the application's functionality beyond basic machine learning classification by converting prediction information into structured analytical documents.

## 4. Technology Stack

| Technology | Responsibility |
|---|---|
| Python | Report-generation logic |
| ReportLab | PDF document creation |
| ReportLab Platypus | Document layout and content flow |
| ReportLab Canvas | Headers, footers and custom chart rendering |
| ReportLab Flowable | Reusable graphical components |
| BytesIO | In-memory PDF generation |
| Streamlit | Report preparation and download interface |
| Pandas | Tabular batch prediction information |
| PostgreSQL | Retrieval of previously saved prediction records |
| Python Datetime | UTC timestamps |
| XML SAX Utilities | Escaping text for PDF paragraphs |

The reporting system uses ReportLab to generate PDF documents directly from Python data structures.

It does not depend on browser screenshots, HTML-to-PDF conversion services, external reporting APIs, or Microsoft Office applications.

## 5. Report Generation Architecture

The reporting system follows a centralized and reusable architecture.

```mermaid
flowchart TD
    A[Individual Prediction] --> F[Report Generation Module]
    B[What-If Simulator] --> F
    C[Batch Prediction] --> F
    D[Saved Prediction] --> F
    E[Saved Batch] --> F

    F --> G[Report-Specific Functions]
    G --> H[PDFReportBuilder]

    H --> I[Metadata and Tables]
    H --> J[Summary Cards]
    H --> K[Visual Components]
    H --> L[Headers and Footers]
    H --> M[Educational Disclaimer]

    I --> N[ReportLab Document]
    J --> N
    K --> N
    L --> N
    M --> N

    N --> O[In-Memory PDF Bytes]
    O --> P[Streamlit Download Interface]
    P --> Q[Downloaded PDF]
```

The application pages supply prediction information to the report-generation module.

The reporting module formats the supplied information, constructs document components, and returns the completed PDF as bytes.

The application interface then makes the generated document available for download.

## 6. File Organization

The report-generation system is distributed across the following project files.

```text
UODA-DiaML/
├── assets/
│   └── logo.png
├── components/
│   ├── report_generator.py
│   ├── batch_actions.py
│   └── batch_exports.py
├── pages/
│   ├── prediction.py
│   ├── what_if.py
│   ├── batch_prediction.py
│   └── history.py
├── database/
│   └── repository.py
├── tests/
│   ├── test_individual_report.py
│   ├── test_report_preview.py
│   └── UODA_DiaML_Report_Preview.pdf
└── requirements.txt
```

### 6.1 File Responsibilities

| File | Responsibility |
|---|---|
| `components/report_generator.py` | Central PDF generation engine |
| `components/batch_actions.py` | Batch report preparation and download controls |
| `components/batch_exports.py` | Complementary CSV and Excel exports |
| `pages/prediction.py` | Current individual prediction reporting |
| `pages/what_if.py` | Hypothetical prediction comparison reporting |
| `pages/batch_prediction.py` | Batch prediction workflow |
| `pages/history.py` | Saved prediction and saved batch reporting |
| `database/repository.py` | Retrieval of persistent prediction information |
| `assets/logo.png` | Shared project branding |
| `tests/test_individual_report.py` | Individual report verification |
| `tests/test_report_preview.py` | Visual template preview generation |

## 7. Supported Report Types

The application supports five report-generation contexts.

| Report Type | Data Source | Orientation |
|---|---|---|
| Individual Prediction Report | Current prediction result | Portrait |
| What-If Simulation Report | Original and simulated predictions | Portrait |
| Batch Prediction Report | Current batch prediction results | Landscape |
| Saved Prediction Report | Historical prediction record | Portrait |
| Saved Batch Report | Historical batch prediction records | Landscape |

The five contexts share the same underlying report-generation infrastructure.

Current and saved individual predictions reuse the individual report generator.

Current and saved batch predictions reuse the batch report-generation infrastructure, with different treatment of available historical information.

The current implementation does not provide a single consolidated PDF containing the entire prediction history across unrelated predictions and batches.

## 8. Central Report Generation Module

The primary reporting implementation is located in:

```text
components/report_generator.py
```

The module contains:

- Project branding constants.
- Report color definitions.
- Document layout configuration.
- Timestamp formatting utilities.
- Filename generation utilities.
- Probability validation functions.
- Classification normalization functions.
- Measurement formatting utilities.
- Text escaping utilities.
- Shared paragraph styles.
- Page numbering functionality.
- Header and footer rendering.
- Custom graphical components.
- Reusable table construction.
- Summary card generation.
- Educational disclaimer construction.
- A reusable PDF document builder.
- Specialized report-generation functions.

Centralizing these components prevents the individual application pages from maintaining separate PDF layout implementations.

## 9. Report Branding

All generated reports use consistent UODA DiaML branding.

### 9.1 Project Identification

```python
PROJECT_NAME = "UODA DiaML"

PROJECT_SUBTITLE = "Diabetes Prediction & Analytics System"
```

The existing application logo is reused in the generated PDF documents.

```python
BASE_DIR = Path(__file__).resolve().parents[1]

LOGO_PATH = BASE_DIR / "assets" / "logo.png"
```

The logo is resolved relative to the project directory rather than depending on the current working directory.

### 9.2 Logo Rendering

The `draw_logo()` function renders the project logo within a defined rectangular area.

The function:

1. Checks whether the logo file exists.
2. Loads the image using ReportLab's `ImageReader`.
3. Retrieves the original image dimensions.
4. Calculates a proportional scaling factor.
5. Draws the image without changing its aspect ratio.
6. Returns a Boolean indicating whether rendering succeeded.

The scaling factor is calculated using:

```python
scale = min(
    width / image_width,
    height / image_height
)
```

This prevents the logo from becoming stretched or distorted.

### 9.3 Logo Fallback

If the logo file is unavailable or cannot be rendered, the report header displays the project name as text.

The missing logo does not automatically prevent the report from being generated.

## 10. Report Color System

The reporting module defines a shared color palette.

| Constant | Hexadecimal Value | Purpose |
|---|---|---|
| `PRIMARY` | `#0F766E` | Primary branding and accents |
| `SECONDARY` | `#134E4A` | Section headings and secondary branding |
| `TEXT` | `#1E293B` | Main document text |
| `MUTED` | `#64748B` | Captions and secondary information |
| `WHITE` | `#FFFFFF` | White backgrounds |
| `BACKGROUND` | `#F8FAFC` | Subtle component backgrounds |
| `BORDER` | `#E2E8F0` | Table and component borders |
| `POSITIVE` | `#B91C1C` | Positive classification emphasis |
| `POSITIVE_BG` | `#FEF2F2` | Positive classification background |
| `NEGATIVE` | `#0D9488` | Negative classification emphasis |
| `NEGATIVE_BG` | `#F0FDFA` | Negative classification background |
| `WARNING` | `#D97706` | Validation warning emphasis |
| `WARNING_BG` | `#FFFBEB` | Warning background |
| `NEUTRAL` | `#475569` | Neutral information |

The report palette is independent of the application's active light or dark theme.

Generated reports use a light document layout suitable for electronic reading and printing.

Classification colors provide visual emphasis but are accompanied by explicit textual labels.

## 11. Document Layout Configuration

The reporting system supports A4 documents in portrait and landscape orientations.

### 11.1 Page Orientation

Portrait orientation is used for reports containing individual prediction measurements and hypothetical comparisons.

Landscape orientation is used for batch reports because their record tables contain a larger number of columns.

### 11.2 Page Margins

The module defines the following shared margins.

```python
LEFT_MARGIN = 36
RIGHT_MARGIN = 36
TOP_MARGIN = 76
BOTTOM_MARGIN = 50
```

All values are expressed in PDF points.

| Margin | Points |
|---|---:|
| Left | 36 |
| Right | 36 |
| Top | 76 |
| Bottom | 50 |

The top and bottom margins reserve space for recurring document headers and footers.

### 11.3 Orientation Validation

The document builder accepts only:

```text
portrait
landscape
```

An unsupported orientation raises a `ValueError`.

## 12. Typography System

The report-generation module defines shared paragraph styles through:

```python
create_report_styles()
```

The resulting styles are stored in:

```python
STYLES = create_report_styles()
```

### 12.1 Typography Configuration

| Style | Font | Size |
|---|---|---:|
| Report Title | Helvetica-Bold | 21 pt |
| Report Subtitle | Helvetica | 9 pt |
| Section Heading | Helvetica-Bold | 12 pt |
| Body Text | Helvetica | 9.5 pt |
| Caption | Helvetica | 8 pt |
| Table Header | Helvetica-Bold | 8 pt |
| Table Cell | Helvetica | 8.5 pt |
| Card Label | Helvetica | 8.5 pt |
| Card Value | Helvetica-Bold | 20 pt |
| Card Description | Helvetica | 8 pt |
| Disclaimer Title | Helvetica-Bold | 9 pt |
| Disclaimer Text | Helvetica | 8 pt |

### 12.2 Typography Principles

The typography system provides:

- Consistent visual hierarchy.
- Compact document spacing.
- Readable table content.
- Clear section identification.
- Emphasized prediction values.
- Distinction between primary and supporting information.

Section heading styles use `keepWithNext=True` to reduce the likelihood of headings becoming separated from their associated content during pagination.

## 13. Reusable PDF Document Builder

The central reporting abstraction is:

```python
class PDFReportBuilder:
```

The builder provides a reusable interface for constructing PDF documents without requiring each report-specific function to manage low-level document layout independently.

### 13.1 Constructor Interface

```python
PDFReportBuilder(
    report_title,
    subtitle=None,
    orientation="portrait"
)
```

### 13.2 Constructor Parameters

| Parameter | Description |
|---|---|
| `report_title` | Main report title |
| `subtitle` | Optional supporting description |
| `orientation` | Portrait or landscape document layout |

### 13.3 Builder Responsibilities

The builder manages:

- Page size.
- Available content width.
- Report generation timestamp.
- Document content collection.
- Shared document styles.
- Page orientation.
- Header and footer callbacks.
- PDF construction.
- In-memory output.

### 13.4 Builder Workflow

```mermaid
flowchart TD
    A[Initialize PDFReportBuilder] --> B[Configure Page Layout]
    B --> C[Initialize Report Content]
    C --> D[Add Metadata]
    D --> E[Add Summary Components]
    E --> F[Add Tables and Charts]
    F --> G[Add Disclaimer]
    G --> H[Build Document]
    H --> I[Render Page Headers and Footers]
    I --> J[Apply Final Page Numbers]
    J --> K[Return PDF Bytes]
```

## 14. Document Builder Methods

The builder exposes methods for constructing different document components.

| Method | Responsibility |
|---|---|
| `add_title()` | Add a document title |
| `add_subtitle()` | Add supporting title information |
| `add_section()` | Add a section heading |
| `add_text()` | Add body text |
| `add_caption()` | Add secondary information |
| `add_space()` | Insert vertical spacing |
| `add_metadata()` | Add structured report metadata |
| `add_cards()` | Add analytical summary cards |
| `add_table()` | Add a formatted data table |
| `add_measurements()` | Add the eight model input measurements |
| `add_probability_bar()` | Add a prediction probability visualization |
| `add_probability_comparison()` | Compare original and simulated probabilities |
| `add_classification_distribution()` | Add classification distribution analytics |
| `add_disclaimer()` | Add the educational-use notice |
| `add_page_break()` | Begin a new document page |
| `add_element()` | Add a custom ReportLab component |
| `draw_page()` | Coordinate recurring page decorations |
| `build()` | Generate and return the completed PDF |

These methods provide a consistent document-building interface for specialized report-generation functions.

## 15. In-Memory PDF Generation

The reporting module uses Python's `BytesIO` class to generate PDF documents in memory.

```python
from io import BytesIO
```

ReportLab writes the generated document into a binary memory buffer.

The completed document is returned as a `bytes` object.

### 15.1 Generation Process

```mermaid
flowchart LR
    A[Prediction Data] --> B[Document Components]
    B --> C[ReportLab]
    C --> D[BytesIO Buffer]
    D --> E[PDF Bytes]
    E --> F[Download Button]
```

### 15.2 Advantages

In-memory generation provides:

- No requirement for permanent report files on the application server.
- Direct compatibility with Streamlit download buttons.
- Reduced dependency on filesystem permissions.
- Simplified deployment.
- Immediate access to generated documents.
- Reduced risk of filename collisions on server storage.

### 15.3 Storage Limitations

In-memory generation does not mean that reports consume no server resources.

Large reports require memory for document components, page states, and generated PDF bytes.

The test preview scripts intentionally write sample PDFs to the filesystem for visual verification.

Normal application reporting does not require this behavior.

## 16. Header and Footer Rendering

The reporting system uses custom canvas-based functions to render recurring page decorations.

### 16.1 Page Header

The header is generated through:

```python
draw_page_header(
    pdf_canvas,
    document,
    report_type
)
```

The header includes:

- UODA DiaML logo or project-name fallback.
- Project subtitle.
- Report category.
- Educational Analytics label.
- Horizontal branding separator.

The report category is displayed in uppercase.

Its font size can be reduced to accommodate longer report titles.

### 16.2 Page Footer

The footer is generated through:

```python
draw_page_footer(
    pdf_canvas,
    document
)
```

The footer provides consistent document identification and educational context across pages.

A horizontal separator distinguishes the footer from the main report content.

### 16.3 Page Decorations

Headers and footers are rendered separately from the main flowing document content.

This allows the same visual identity to be applied to both short individual reports and multi-page batch reports.

## 17. Dynamic Page Numbering

The reporting system implements a custom canvas class.

```python
class NumberedCanvas(canvas.Canvas):
```

The class supports page numbering in the following format:

```text
Page X of Y
```

### 17.1 Page State Preservation

During document generation, the `showPage()` method preserves the current page state.

```python
self._saved_page_states.append(
    dict(self.__dict__)
)
```

The page is temporarily retained until the complete document page count becomes available.

### 17.2 Final Page Rendering

The `save()` method:

1. Calculates the total number of preserved pages.
2. Restores each saved page state.
3. Draws the corresponding page number.
4. Renders the completed page.
5. Finalizes the PDF document.

### 17.3 Page Number Example

A three-page document displays:

```text
Page 1 of 3
Page 2 of 3
Page 3 of 3
```

### 17.4 Advantages and Trade-Offs

This approach provides accurate total-page numbering without requiring the calling application to estimate report length.

However, preserving page states increases memory usage for large documents.

## 18. Timestamp Management

The reporting module uses timezone-aware UTC timestamps.

### 18.1 Current Timestamp

```python
def get_current_timestamp():
    return datetime.now(timezone.utc)
```

### 18.2 Timestamp Formatting

The `format_timestamp()` function converts Python datetime objects into a consistent UTC representation.

```text
30 November 2026, 16:30 UTC
```

If a datetime object does not contain timezone information, it is interpreted as UTC.

Timezone-aware datetime objects are converted to UTC before formatting.

Non-datetime values are converted into strings.

### 18.3 Timestamp Categories

Reports may contain different timestamps depending on their source.

| Timestamp | Meaning |
|---|---|
| Prediction Date | Time associated with the prediction |
| Saved On | Historical batch storage time |
| Generated At | Time the PDF document was generated |

The generation timestamp is not necessarily identical to the original prediction timestamp.

This distinction is particularly important for reports generated from historical records.

## 19. Report Filename Generation

The module provides:

```python
generate_report_filename(report_type)
```

The function generates timestamped PDF filenames.

### 19.1 Filename Format

```text
UODA_DiaML_<Report_Type>_<Timestamp>.pdf
```

The timestamp uses:

```python
"%Y%m%d_%H%M%S"
```

### 19.2 Filename Sanitization

Non-alphanumeric characters in the supplied report type are replaced with underscores.

Leading and trailing underscores are removed.

This produces filenames that are easier to manage across operating systems.

### 19.3 Example Filenames

```text
UODA_DiaML_Prediction_101_20261130_163000.pdf

UODA_DiaML_Prediction_Unsaved_20261130_163000.pdf

UODA_DiaML_Batch_Prediction_20261130_163000.pdf
```

These filenames are illustrative examples.

Actual timestamps and prediction identifiers depend on the report-generation context.

### 19.4 Filename Limitations

Timestamp-based naming improves document organization but does not guarantee global uniqueness.

Two reports of the same type generated within the same second may receive identical filenames.

## 20. Probability Validation

The reporting module independently validates supplied prediction probabilities.

```python
validate_probability(value)
```

### 20.1 Validation Process

The function:

1. Converts the supplied value into a floating-point number.
2. Checks whether the number is finite.
3. Checks whether the number lies between zero and one.
4. Returns the validated probability.

### 20.2 Accepted Probability Range

```text
0 <= probability <= 1
```

### 20.3 Invalid Values

The following values are rejected:

| Value | Reason |
|---|---|
| `-0.20` | Below the accepted range |
| `1.50` | Above the accepted range |
| `NaN` | Non-finite value |
| Positive infinity | Non-finite value |
| Negative infinity | Non-finite value |
| Non-numeric text | Cannot be converted into a float |

### 20.4 Percentage Formatting

The `format_probability()` function converts validated probabilities into percentages.

```python
return f"{validate_probability(value) * 100:.2f}%"
```

Examples:

| Raw Probability | Report Display |
|---:|---:|
| 0.570641360863246 | 57.06% |
| 0.0333451104600568 | 3.33% |
| 0.40 | 40.00% |
| 0.883860078906773 | 88.39% |

Percentage formatting is used for presentation rather than changing the underlying classification threshold calculation.

## 21. Classification Normalization

The reporting module provides:

```python
normalize_classification(classification)
```

The function standardizes classification labels before they are displayed.

### 21.1 Supported Values

| Supplied Value | Normalized Value |
|---|---|
| `Positive` | Positive |
| `positive` | Positive |
| `Predicted Positive` | Positive |
| `1` | Positive |
| `Negative` | Negative |
| `negative` | Negative |
| `Predicted Negative` | Negative |
| `0` | Negative |

The supplied value is converted into a string, stripped of surrounding whitespace, and converted to lowercase before comparison.

Unsupported values raise a `ValueError`.

### 21.2 Classification Color Selection

The module provides:

```python
get_classification_color(classification)
```

and:

```python
get_classification_background(classification)
```

These functions normalize the classification and return the corresponding foreground and background colors.

## 22. Classification Threshold Consistency

The reporting system uses the model's supplied classification threshold.

The default threshold used by the individual report generator is:

```text
0.40
```

The expected classification is determined by:

```python
"Positive" if probability >= threshold else "Negative"
```

### 22.1 Example Classifications

| Probability | Threshold | Expected Classification |
|---:|---:|---|
| 0.5706 | 0.40 | Positive |
| 0.0333 | 0.40 | Negative |
| 0.4000 | 0.40 | Positive |
| 0.3999 | 0.40 | Negative |

The individual report generator rejects classification information that conflicts with the supplied probability and threshold.

Saved batch report reconstruction also checks classification consistency.

### 22.2 Importance

This validation helps prevent contradictory reports containing a positive-class probability and an incompatible classification label.

The report generator does not independently retrain the model or verify that every supplied probability was genuinely produced by the model.

It validates the supplied reporting information.

## 23. Measurement Formatting

The reporting module maintains a shared measurement information mapping.

```python
MEASUREMENT_INFORMATION
```

### 23.1 Measurement Reference

| Model Feature | Report Label | Unit |
|---|---|---|
| Pregnancies | Pregnancies | Count |
| Glucose | Glucose | mg/dL |
| BloodPressure | Diastolic Blood Pressure | mmHg |
| SkinThickness | Skin Thickness | mm |
| Insulin | Insulin | µU/mL |
| BMI | Body Mass Index | kg/m² |
| DiabetesPedigreeFunction | Diabetes Pedigree Function | Unitless |
| Age | Age | Years |

### 23.2 Numerical Formatting

The `format_measurement()` function applies feature-specific display precision.

| Measurement | Display Precision |
|---|---|
| BMI | One decimal place |
| Diabetes Pedigree Function | Three decimal places |
| Other model measurements | Integer representation |
| Missing value | Not available |

### 23.3 Example

| Feature | Supplied Value | Formatted Value |
|---|---:|---:|
| Pregnancies | 2 | 2 |
| Glucose | 145 | 145 |
| BMI | 29.5 | 29.5 |
| DiabetesPedigreeFunction | 0.45 | 0.450 |
| Age | 35 | 35 |

Measurement formatting improves document consistency.

It is not a replacement for application-level measurement validation.

## 24. Safe Text Rendering

The report-generation module provides:

```python
safe_text(value)
```

ReportLab paragraphs support markup-like formatting.

Unescaped text containing characters such as angle brackets or ampersands may interfere with paragraph interpretation.

The function uses:

```python
from xml.sax.saxutils import escape
```

to escape supplied text before inserting it into PDF paragraphs.

```python
return escape(str(value)).replace("\n", "<br/>")
```

### 24.1 Supported Behavior

The function:

- Converts supplied values into strings.
- Escapes XML-sensitive characters.
- Preserves line breaks using ReportLab-compatible markup.
- Displays missing values as `Not available`.

### 24.2 Security Scope

Text escaping reduces the risk of unintended paragraph markup interpretation.

It does not independently provide comprehensive protection against every possible malformed input, excessive document size, or PDF-generation resource exhaustion.

## 25. Reusable Data Tables

The reporting system implements:

```python
create_data_table()
```

The function constructs formatted tables for structured report information.

### 25.1 Table Features

Generated tables support:

- Colored header rows.
- Explicit column widths.
- Wrapped paragraph content.
- Alternating row backgrounds.
- Consistent borders.
- Compact cell padding.
- Top-aligned content.
- Repeated header rows on subsequent pages.
- Configurable text sizing.

### 25.2 Repeated Headers

The ReportLab table is configured using:

```python
repeatRows=1
```

When a long table extends across multiple pages, its header row can be repeated on subsequent pages.

This is particularly important for batch prediction reports.

### 25.3 Table Applications

The reusable table system is used for:

- Submitted measurements.
- Original and simulated measurement comparisons.
- Accepted batch prediction records.
- Excluded record summaries.
- Validation errors.
- Validation warnings.

## 26. Metadata Tables

The reporting module provides:

```python
create_metadata_table(
    items,
    available_width
)
```

The function arranges metadata into a compact two-column layout.

Each metadata item consists of a label and its corresponding value.

### 26.1 Example Metadata

| Metadata Field | Example |
|---|---|
| Prediction ID | #101 |
| Model | Random Forest |
| Model Version | v1.0 |
| Decision Threshold | 40.00% |
| Database Status | Saved |
| Generated At | 30 November 2026, 16:30 UTC |

The exact metadata fields depend on the report type.

### 26.2 Layout Behavior

Metadata items are grouped into rows containing two entries.

If the final row contains only one item, the remaining position is left empty.

The metadata table uses subtle backgrounds and borders to distinguish administrative information from the analytical report content.

Batch reports additionally construct a specialized compact metadata table suited to their landscape layout.

## 27. Summary Card Generation

The report-generation system implements:

```python
create_summary_cards(
    cards,
    available_width,
    columns=3
)
```

Summary cards display important analytical values in a visually prominent format.

### 27.1 Card Structure

A summary card can contain:

```python
{
    "label": "Classification",
    "value": "Positive",
    "description": "Model classification",
    "color": POSITIVE,
    "background": POSITIVE_BG
}
```

### 27.2 Card Components

| Field | Purpose |
|---|---|
| `label` | Identifies the metric |
| `value` | Displays the primary result |
| `description` | Provides optional supporting information |
| `color` | Controls value and accent color |
| `background` | Controls card background |

### 27.3 Adaptive Card Width

Card width is calculated using:

```text
Card Width =
    (Available Width - Total Gap Width)
    / Number of Columns
```

### 27.4 Equal Height Alignment

The implementation measures the natural content height of each card.

The maximum required height within the current row is used for all cards in that row.

```python
row_height = max(
    60,
    max(required_heights)
)
```

This maintains consistent visual alignment even when cards contain descriptions of different lengths.

### 27.5 Card Validation

The function rejects column counts below one.

It also rejects layouts where the selected number of columns leaves insufficient content width.

## 28. Measurement Table Generation

The module provides:

```python
create_measurement_table(
    measurements,
    available_width
)
```

The function converts model input measurements into a standardized three-column table.

| Measurement | Value | Unit |
|---|---:|---|
| Pregnancies | 2 | Count |
| Glucose | 145 | mg/dL |
| Diastolic Blood Pressure | 78 | mmHg |
| Skin Thickness | 25 | mm |
| Insulin | 110 | µU/mL |
| Body Mass Index | 29.5 | kg/m² |
| Diabetes Pedigree Function | 0.450 | Unitless |
| Age | 35 | Years |

The table uses the following relative column widths:

| Column | Width |
|---|---:|
| Measurement | 50% |
| Value | 25% |
| Unit | 25% |

The shared measurement mapping maintains consistent feature order, labels, and units across reports.

## 29. Custom PDF Visualizations

The reporting system implements graphical components using ReportLab's `Flowable` abstraction.

Unlike the interactive charts displayed in the Streamlit application, these visualizations are rendered directly into static PDF documents.

### 29.1 Supported Visual Components

| Component | Purpose |
|---|---|
| `ProbabilityBar` | Display an individual prediction probability |
| `ProbabilityComparisonChart` | Compare original and simulated probabilities |
| `ClassificationDistributionChart` | Display positive and negative prediction distribution |
| `BatchProbabilityHistogram` | Display the distribution of batch probabilities |

### 29.2 Advantages

Direct PDF chart rendering provides:

- Consistent report styling.
- Integration with the document layout.
- Scalable vector-based graphical elements.
- No requirement for browser screenshots.
- No dependency on exporting interactive Plotly charts.
- Portable analytical visualizations.

The PDF visualizations are static and do not support interactive filtering, hovering, or zooming through the application.

## 30. Probability Bar Visualization

The `ProbabilityBar` component displays the positive-class probability of an individual prediction.

It also communicates the classification threshold.

### 30.1 Example

```text
Positive-Class Probability: 57.06%
Decision Threshold:         40.00%
Classification:             Positive
```

The graphical bar represents the probability on a zero-to-one scale.

The threshold marker identifies the decision boundary used to determine the classification.

### 30.2 Builder Integration

```python
report.add_probability_bar(
    probability=0.5706,
    threshold=0.40,
    classification="Positive"
)
```

### 30.3 Interpretation

The visualization represents the model's estimated positive-class probability.

It must not be interpreted as a clinically established probability of developing diabetes.

## 31. Probability Comparison Visualization

The `ProbabilityComparisonChart` component supports the What-If Prediction Simulator.

The chart compares the original baseline probability with the simulated probability.

### 31.1 Example

| Scenario | Probability |
|---|---:|
| Original | 57.06% |
| Simulated | 28.40% |
| Decision Threshold | 40.00% |

### 31.2 Probability Change

The difference between the two probabilities can be expressed in percentage points.

```text
Probability Change =
    (Simulated Probability - Original Probability) × 100
```

For the illustrative values:

```text
(0.2840 - 0.5706) × 100 = -28.66 percentage points
```

### 31.3 Builder Integration

```python
report.add_probability_comparison(
    original_probability=0.5706,
    simulated_probability=0.2840,
    threshold=0.40
)
```

The comparison illustrates changes in model output under modified input measurements.

It does not establish a causal medical relationship between the modified measurements and diabetes outcomes.

## 32. Classification Distribution Visualization

The `ClassificationDistributionChart` component displays the distribution of positive and negative predictions.

The component is particularly useful for batch prediction reports.

### 32.1 Example

| Classification | Count | Percentage |
|---|---:|---:|
| Positive | 3 | 60% |
| Negative | 2 | 40% |
| Total | 5 | 100% |

### 32.2 Percentage Calculation

```text
Classification Percentage =
    Classification Count / Total Predictions × 100
```

### 32.3 Builder Integration

```python
report.add_classification_distribution(
    positive_count=3,
    negative_count=2
)
```

The visualization summarizes predicted classifications rather than confirmed medical outcomes.

## 33. Batch Probability Histogram

The `BatchProbabilityHistogram` component displays the distribution of positive-class probabilities across processed batch records.

### 33.1 Histogram Intervals

The histogram groups probabilities into ten-percentage-point intervals.

| Interval | Probability Range |
|---|---|
| 1 | 0%–10% |
| 2 | 10%–20% |
| 3 | 20%–30% |
| 4 | 30%–40% |
| 5 | 40%–50% |
| 6 | 50%–60% |
| 7 | 60%–70% |
| 8 | 70%–80% |
| 9 | 80%–90% |
| 10 | 90%–100% |

The final interval includes probabilities equal to 100%.

### 33.2 Threshold Visualization

A dashed vertical line represents the classification threshold.

This allows readers to examine the distribution of model probabilities relative to the decision boundary.

### 33.3 Analytical Purpose

The histogram helps users understand:

- Concentration of predicted probabilities.
- Variation across processed records.
- Distribution around the classification threshold.
- Relative frequency of different probability ranges.

The histogram does not measure model accuracy because it represents prediction outputs rather than comparisons against known ground-truth labels.

## 34. Individual Prediction Report

The individual report is generated through:

```python
generate_individual_report()
```

### 34.1 Function Interface

```python
generate_individual_report(
    measurements,
    probability,
    classification,
    threshold=0.40,
    prediction_id=None,
    prediction_date=None,
    model_name="Random Forest",
    model_version="v1.0",
    warnings=None,
    source="individual"
)
```

### 34.2 Function Parameters

| Parameter | Description |
|---|---|
| `measurements` | Original submitted model inputs |
| `probability` | Positive-class probability |
| `classification` | Positive or Negative result |
| `threshold` | Classification decision threshold |
| `prediction_id` | Optional database record identifier |
| `prediction_date` | Original prediction timestamp |
| `model_name` | Name of the prediction model |
| `model_version` | Model version identifier |
| `warnings` | Applicable validation warnings |
| `source` | Prediction source |

### 34.3 Report Content

The individual prediction report includes:

- Project branding.
- Report title.
- Prediction metadata.
- Database storage status.
- Model name and version.
- Prediction classification.
- Positive-class probability.
- Classification threshold.
- Probability visualization.
- Prediction interpretation.
- Eight submitted measurements.
- Applicable validation warnings.
- Educational-use disclaimer.
- Page numbering.

### 34.4 Report Validation

Before generating the document, the function validates:

- Probability range.
- Threshold range.
- Classification label.
- Classification consistency.
- Required measurement availability.
- Prediction source.

Invalid report information is rejected rather than silently converted into a contradictory document.

### 34.5 Report Orientation

Individual prediction reports use A4 portrait orientation.

The compact layout is intended to keep ordinary prediction reports concise while allowing additional pages when required.

## 35. Individual Prediction Report Example

The following example illustrates report generation using representative demonstration data.

```python
measurements = {
    "Pregnancies": 2,
    "Glucose": 145,
    "BloodPressure": 78,
    "SkinThickness": 25,
    "Insulin": 110,
    "BMI": 29.5,
    "DiabetesPedigreeFunction": 0.45,
    "Age": 35
}

pdf_bytes = generate_individual_report(
    measurements=measurements,
    probability=0.570641360863246,
    classification="Positive",
    threshold=0.40,
    prediction_id=1,
    model_name="Random Forest",
    model_version="v1.0"
)
```

### 35.1 Expected Report Summary

| Attribute | Value |
|---|---|
| Classification | Positive |
| Positive-Class Probability | 57.06% |
| Decision Threshold | 40.00% |
| Model | Random Forest |
| Model Version | v1.0 |
| Prediction ID | #1 |

The supplied prediction values are representative test data.

The example generates a report from existing prediction information rather than executing model inference.

## 36. Individual Prediction Page Integration

The current individual prediction reporting workflow is implemented in:

```text
pages/prediction.py
```

The page imports:

```python
from components.report_generator import (
    generate_individual_report,
    generate_report_filename,
)
```

### 36.1 Report Preparation

The page implements:

```python
prepare_prediction_report()
```

The function retrieves the latest successful prediction and its original submitted measurements from Streamlit session state.

It also retrieves:

- Prediction identifier.
- Prediction timestamp.
- Validation warnings.
- Model name.
- Model version.
- Classification threshold.

The information is passed to `generate_individual_report()`.

### 36.2 Automatic Report Preparation

The page implements:

```python
render_prediction_report()
```

When a successful prediction is displayed, the report is automatically prepared if:

- A PDF has not already been generated.
- No previous report-generation error is currently recorded.

A spinner communicates that the document is being prepared.

### 36.3 Individual Report Workflow

```mermaid
sequenceDiagram
    participant U as User
    participant P as Prediction Page
    participant M as ML Pipeline
    participant D as Database
    participant S as Session State
    participant R as Report Generator

    U->>P: Submit measurements
    P->>M: Generate prediction
    M-->>P: Probability and classification
    P->>D: Attempt prediction storage
    D-->>P: Record ID or save error
    P->>S: Store prediction information
    P->>R: Prepare PDF report
    R-->>P: PDF bytes
    P->>S: Store prepared PDF
    P-->>U: Display Download PDF Report
```

The report-generation process is separate from model inference and database insertion.

Downloading the prepared report does not require repeating the prediction operation.

## 37. Individual Report Session Management

The individual prediction page maintains dedicated report-related session state.

### 37.1 Session State Variables

| Session State Key | Responsibility |
|---|---|
| `diaml_prediction_result` | Latest successful prediction result |
| `diaml_prediction_inputs` | Original submitted measurements |
| `diaml_prediction_warnings` | Applicable validation warnings |
| `diaml_prediction_id` | Saved prediction identifier |
| `diaml_prediction_save_error` | Database saving error |
| `diaml_prediction_timestamp` | Prediction timestamp |
| `diaml_prediction_model_name` | Model identification |
| `diaml_prediction_model_version` | Model version |
| `diaml_prediction_pdf` | Prepared PDF bytes |
| `diaml_prediction_pdf_filename` | Prepared report filename |
| `diaml_prediction_pdf_error` | Report-generation error |

### 37.2 Session Initialization

The page initializes these variables through:

```python
initialize_prediction_state()
```

Existing session state values are preserved when the initialization function is called again.

### 37.3 Report Reuse

If a PDF has already been generated for the current prediction, `prepare_prediction_report()` returns successfully without regenerating the document.

This reduces repeated PDF-generation work during Streamlit reruns.

### 37.4 Report Invalidation

The page provides:

```python
clear_prediction_state()
```

This function clears the previous prediction and its associated report information.

A new prediction submission therefore does not continue displaying the previous prediction's PDF.

### 37.5 Original Input Preservation

The report uses the measurements stored when the prediction was submitted.

It does not simply read the current values of the visible input widgets.

This prevents subsequently edited but unsubmitted measurements from being incorrectly associated with an earlier prediction result.

## 38. Saved and Unsaved Individual Reports

The individual report generator supports predictions that have not been successfully stored in the database.

### 38.1 Saved Prediction

When a prediction identifier is available, the report can include the saved record ID.

The application generates a filename category using:

```python
f"Prediction_{prediction_id}"
```

### 38.2 Unsaved Prediction

When no prediction identifier is available, the report can still be generated.

The application uses:

```python
"Prediction_Unsaved"
```

as the report filename category.

### 38.3 Comparison

| Attribute | Saved Prediction | Unsaved Prediction |
|---|---|---|
| Prediction result available | Yes | Yes |
| Database identifier available | Yes | No |
| PDF generation supported | Yes | Yes |
| Measurement table included | Yes | Yes |
| Probability visualization included | Yes | Yes |
| Database persistence confirmed | Yes | No |

Separating report generation from database storage allows users to download a valid prediction result even when a database-saving operation has failed.

An unsaved report does not imply that the prediction is available in Prediction History.

## 39. Individual Report Download and Retry

The prediction page uses Streamlit's download interface.

```python
st.download_button(
    label="Download PDF Report",
    data=pdf_bytes,
    file_name=filename,
    mime="application/pdf",
    on_click="ignore"
)
```

The PDF bytes and filename are obtained from the current session state.

### 39.1 Download Behavior

The `on_click="ignore"` configuration prevents the download action itself from triggering another application rerun.

This helps avoid unnecessary report regeneration and repeated prediction operations.

### 39.2 Report Generation Failure

If PDF generation fails:

- Existing PDF bytes are cleared.
- The report filename is cleared.
- A report-specific error message is stored.
- The application displays a warning.

The prediction result remains separate from the report error.

### 39.3 Retry Functionality

The page provides a:

```text
Retry Report Generation
```

button when report preparation fails.

The retry action attempts to generate the PDF using the existing prediction information.

It does not require the user to submit the measurements again.

## 40. What-If Simulation Report

The What-If Simulation Report supports the application's first original feature.

The report is generated through:

```python
generate_what_if_report()
```

### 40.1 Purpose

The report provides a portable comparison between an original prediction baseline and a hypothetical prediction scenario.

### 40.2 Report Information

The simulation report presents information such as:

- Original baseline measurements.
- Simulated measurements.
- Original positive-class probability.
- Simulated positive-class probability.
- Original classification.
- Simulated classification.
- Classification threshold.
- Probability difference.
- Modified measurements.
- Model information.
- Comparative visualizations.
- Educational limitations.

### 40.3 Baseline Sources

The What-If Simulator supports:

- Manually entered baseline measurements.
- Previously saved prediction measurements.

The report represents the active baseline and hypothetical scenario supplied by the simulator.

### 40.4 Report Workflow

```mermaid
flowchart TD
    A[Select Original Baseline] --> B[Calculate Baseline Prediction]
    B --> C[Modify Measurements]
    C --> D[Calculate Simulated Prediction]
    D --> E[Compare Prediction Results]
    E --> F[Prepare Simulation Report]
    F --> G[Generate Comparison Tables]
    F --> H[Generate Probability Comparison]
    G --> I[Build PDF]
    H --> I
    I --> J[Download Report]
```

### 40.5 Simulation Persistence

Generating a What-If report does not automatically save the hypothetical prediction into the database.

The original saved prediction remains unchanged.

The report provides a portable representation of the hypothetical comparison.

Detailed simulator functionality is maintained in `docs/what_if_simulator.md`.

## 41. What-If Probability Difference

A central analytical component of the simulation report is the difference between the original and simulated positive-class probabilities.

### 41.1 Calculation

```text
Difference in Percentage Points =
    (Simulated Probability - Original Probability) × 100
```

### 41.2 Illustrative Scenario

| Attribute | Original | Simulated |
|---|---:|---:|
| Glucose | 180 | 120 |
| Insulin | 210 | 110 |
| BMI | 35.6 | 28.4 |
| Positive-Class Probability | 87.41% | 49.38% |
| Classification | Positive | Positive |

The probability difference is:

```text
49.38% - 87.41% = -38.03 percentage points
```

Although the simulated probability is lower, both results remain above the 40% classification threshold.

Consequently, both scenarios retain a Positive classification.

### 41.3 Interpretation

A change in predicted probability does not necessarily produce a change in classification.

The report communicates both values to avoid oversimplifying hypothetical prediction outcomes.

These illustrative results represent model behavior and must not be interpreted as evidence that changing particular measurements will produce a specific clinical outcome.

## 42. Batch Prediction Report

The batch report is generated through:

```python
generate_batch_report()
```

The function supports current batch prediction results and the reconstruction of reports from saved batch records.

### 42.1 Input Information

| Input | Responsibility |
|---|---|
| `result` | Processed batch prediction information |
| `validation` | Original batch validation information, when available |
| `batch_id` | Optional saved batch identifier |
| `filename` | Optional original uploaded filename |
| `saved_at` | Historical batch timestamp, when applicable |
| `model_version` | Model version information |

### 42.2 Report Orientation

Batch reports use A4 landscape orientation.

The wider document layout accommodates measurement columns, prediction information, and validation details.

### 42.3 Report Structure

The current batch report contains:

1. Report identification and metadata.
2. Processing summary.
3. Classification distribution visualization.
4. Probability distribution histogram.
5. Educational disclaimer.
6. Accepted prediction records.
7. Excluded record information, when applicable.
8. Validation errors, when applicable.
9. Validation warnings, when applicable.

The report uses a page break after the analytical summary to separate the overview from detailed prediction records.

## 43. Batch Processing Summary

The current batch report displays six summary cards.

| Summary Card | Description |
|---|---|
| Uploaded | Total uploaded records |
| Processed | Accepted records processed by the model |
| Excluded | Records excluded from prediction |
| Positive | Records classified as Positive |
| Negative | Records classified as Negative |
| Warning Records | Accepted records containing validation warnings |

Additional supporting information includes:

- Acceptance percentage.
- Average positive-class probability.
- Clean record count.

### 43.1 Acceptance Rate

```text
Acceptance Rate =
    Processed Records / Uploaded Records × 100
```

### 43.2 Average Probability

```text
Average Probability =
    Sum of Processed Probabilities
    / Number of Processed Records
```

### 43.3 Example Summary

| Metric | Value |
|---|---:|
| Uploaded Records | 7 |
| Processed Records | 4 |
| Excluded Records | 3 |
| Positive Predictions | 3 |
| Negative Predictions | 1 |
| Warning Records | 2 |
| Clean Records | 2 |
| Acceptance Rate | 57.14% |

The example illustrates the distinction between accepted records, excluded records, and accepted records containing warnings.

Warning records are included within the processed record count.

## 44. Batch Visual Analytics

The batch report presents two visualizations side by side.

### 44.1 Classification Distribution

The classification distribution chart summarizes the number of positive and negative predictions.

### 44.2 Probability Distribution

The histogram summarizes the distribution of positive-class probabilities across processed records.

### 44.3 Layout Configuration

The landscape chart layout allocates approximately:

| Visualization | Relative Width |
|---|---:|
| Classification Distribution | 43% |
| Probability Distribution | 57% |

The classification chart is compacted to fit the analytical summary page.

The histogram includes a dashed threshold marker.

### 44.4 Analytical Purpose

The combined charts provide complementary information.

The classification distribution communicates the final predicted categories.

The probability histogram communicates the underlying variation in model-estimated probabilities.

## 45. Accepted Prediction Records

The batch report includes a detailed table of accepted prediction records.

### 45.1 Table Columns

| Column | Description |
|---|---|
| File Row | Original uploaded file row |
| Pregnancies | Number of pregnancies |
| Glucose | Glucose measurement |
| BP | Diastolic blood pressure |
| Skin | Skin thickness |
| Insulin | Serum insulin |
| BMI | Body Mass Index |
| DPF | Diabetes Pedigree Function |
| Age | Age in years |
| Class | Predicted classification |
| Probability | Positive-class probability |
| Validation | Clean, Warning or unavailable status |

The table contains all accepted prediction records supplied to the report generator.

It is not limited to the currently visible rows of the application's interactive results table.

### 45.2 Original File Row Preservation

Original uploaded file row numbers are retained.

If invalid rows were excluded before prediction, the accepted records are not renumbered sequentially.

For example:

```text
2, 3, 6, 8
```

These row numbers continue to refer to the original uploaded file.

### 45.3 Validation Status

For current batch results, the validation column distinguishes:

```text
Clean
Warning
```

For reconstructed saved batch reports, original validation status is unavailable and is displayed as:

```text
N/A
```

## 46. Batch Validation Reporting

Current batch reports can include detailed validation information.

### 46.1 Excluded Records

The excluded record section contains:

| Column | Description |
|---|---|
| File Row | Original uploaded row |
| Error Count | Number of detected errors |
| Errors | Summary of validation problems |

### 46.2 Validation Errors

The validation error section contains:

| Column | Description |
|---|---|
| File Row | Original uploaded row |
| Field | Measurement containing the error |
| Entered Value | Original supplied value |
| Issue | Validation error description |

### 46.3 Validation Warnings

The validation warning section contains:

| Column | Description |
|---|---|
| File Row | Original uploaded row |
| Field | Measurement associated with the warning |
| Entered Value | Original supplied value |
| Warning | Warning description |

### 46.4 Conditional Sections

When the batch contains no excluded records, validation errors, or warnings, the report can finish after the accepted prediction records.

When validation details exist, the corresponding sections are included.

An empty section within that validation group displays an explanatory message rather than inventing records.

### 46.5 Long Text Handling

The report generator limits the printable representation of long uploaded values to 500 characters.

Longer values are shortened and marked with:

```text
[truncated; see Excel]
```

This reduces the likelihood of excessively long uploaded text disrupting the document layout.

The report directs users to the Excel export for the complete excluded measurements and validation details.

## 47. Batch Report Application Integration

The batch report download interface is implemented in:

```text
components/batch_actions.py
```

The module imports:

```python
from components.report_generator import (
    generate_batch_report,
    generate_report_filename,
)
```

### 47.1 Export Interface

The `render_batch_exports()` function presents three export formats.

| Export Format | Purpose |
|---|---|
| CSV | Accepted prediction records |
| Excel | Structured workbook with prediction and validation information |
| PDF | Analytical report with charts and detailed records |

### 47.2 PDF Preparation

The PDF is generated using:

```python
pdf_data = generate_batch_report(
    result=result,
    validation=validation,
    batch_id=batch_id,
    filename=filename,
)
```

The batch identifier and uploaded filename are obtained from the current application state.

### 47.3 PDF Download

The generated document is made available through:

```python
st.download_button(
    "Download PDF",
    data=pdf_data,
    file_name=generate_report_filename(
        "Batch_Prediction"
    ),
    mime="application/pdf",
    on_click="ignore"
)
```

### 47.4 Independent PDF Error Handling

PDF generation is performed within a separate exception-handling block.

If PDF generation fails after the CSV and Excel exports have been successfully prepared, those previously prepared export options remain available.

However, if the initial CSV and Excel preparation fails, the export-rendering function returns before reaching the PDF preparation section.

The PDF error handling therefore provides partial isolation rather than complete independence between every export format.

## 48. Batch Saving and Reporting Independence

Batch prediction reports can be generated before or after the batch is saved to Prediction History.

### 48.1 Unsaved Batch

An unsaved batch report can contain:

- Uploaded filename.
- Processing statistics.
- Prediction results.
- Classification distribution.
- Probability distribution.
- Validation information.

The batch identifier and database status indicate that the batch has not been saved.

### 48.2 Saved Batch

After successful database storage, the report can include the saved batch UUID.

### 48.3 Workflow

```mermaid
flowchart TD
    A[Completed Batch Prediction] --> B[Review Results]
    B --> C[Save Batch]
    B --> D[Generate Report]

    C --> E[Database Storage]
    E --> F[Saved Batch UUID]
    F --> D

    D --> G[Download PDF]
```

The user is not required to save a batch before downloading its report.

PDF generation itself does not insert prediction records into PostgreSQL.

## 49. Saved Prediction Reporting

The Prediction History page supports PDF reporting for previously stored prediction records.

The integration is implemented in:

```text
pages/history.py
```

The page imports:

```python
from components.report_generator import (
    generate_individual_report,
    generate_saved_batch_report,
    generate_report_filename,
)
```

### 49.1 Historical Data Source

A saved prediction report uses information retrieved from the database repository.

Available information includes:

- Prediction identifier.
- Original creation timestamp.
- Stored measurements.
- Stored probability.
- Stored classification.
- Decision threshold.
- Model name.
- Model version.
- Prediction source.

### 49.2 Report Reuse

Saved prediction reports reuse:

```python
generate_individual_report()
```

This avoids maintaining a separate individual report layout for historical records.

### 49.3 Historical Prediction Integrity

The historical report represents the stored prediction information.

It does not need to execute the current machine learning model again.

This allows the report to preserve the original stored model result and metadata.

### 49.4 Historical Warning Limitations

The current database schema does not preserve the original detailed validation warnings associated with individual prediction submissions.

A report generated from a saved record therefore cannot necessarily reproduce all information contained in the original live prediction report.

Unavailable historical warning information must not be treated as evidence that no warnings originally existed.

## 50. On-Demand Historical Report Preparation

The history page provides a reusable report preparation function.

```python
render_saved_report(
    key,
    label,
    signature,
    generator
)
```

### 50.1 Function Parameters

| Parameter | Responsibility |
|---|---|
| `key` | Unique Streamlit widget identifier |
| `label` | Report filename category |
| `signature` | Identifier for the currently selected report context |
| `generator` | Callable that generates the PDF |

### 50.2 User Interaction

Historical reports are prepared when the user selects:

```text
Prepare PDF Report
```

The function displays a spinner while the document is generated.

After successful preparation, a download button becomes available.

### 50.3 Session-Local Storage

The prepared historical report is stored using:

```python
cache_key = "history_prepared_pdf"
```

The stored information consists of:

```python
(
    signature,
    data,
    generate_report_filename(label)
)
```

### 50.4 Signature Matching

The download button is displayed only when the stored report signature matches the current report context.

```python
if cached is not None and cached[0] == signature:
```

This prevents a prepared report associated with a different selected record or batch from being presented as the current report.

### 50.5 Report Replacement

When a new report preparation action is initiated, the previously prepared historical report is removed from the session cache.

The history page retains one prepared report entry through this mechanism rather than maintaining an unlimited collection of generated historical PDFs.

## 51. Saved Batch Report Reconstruction

The report-generation module provides:

```python
generate_saved_batch_report(
    records,
    batch_id
)
```

The function reconstructs a batch report using previously stored prediction records.

### 51.1 Reconstruction Workflow

```mermaid
flowchart TD
    A[Select Saved Batch] --> B[Retrieve Batch Records]
    B --> C[Validate Batch Membership]
    C --> D[Validate Model Metadata]
    D --> E[Validate Probabilities and Classifications]
    E --> F[Map Database Measurement Names]
    F --> G[Build Prediction DataFrame]
    G --> H[Sort by Original File Row]
    H --> I[Calculate Stored Batch Statistics]
    I --> J[Generate Saved Batch Report]
    J --> K[Download PDF]
```

### 51.2 Empty Record Validation

The function rejects an empty collection of saved batch records.

```python
if not records:
    raise ValueError(
        "No saved batch records available."
    )
```

### 51.3 Batch Membership Validation

Every supplied record must:

- Have the source value `batch`.
- Belong to the selected batch identifier.

Records belonging to a different batch are rejected.

### 51.4 Model Metadata Consistency

The function checks that the saved records share consistent:

- Model name.
- Model version.
- Classification threshold.

The first record supplies the reference metadata.

Inconsistent records cause report reconstruction to fail.

### 51.5 Classification Validation

Every saved probability is validated.

The saved classification is normalized and checked against the stored classification threshold.

Inconsistent saved classifications are rejected.

## 52. Historical Batch Data Transformation

The database stores measurement names using snake_case.

The reporting system uses the original model feature names.

### 52.1 Feature Mapping

| Database Column | Report Feature |
|---|---|
| `pregnancies` | Pregnancies |
| `glucose` | Glucose |
| `blood_pressure` | BloodPressure |
| `skin_thickness` | SkinThickness |
| `insulin` | Insulin |
| `bmi` | BMI |
| `diabetes_pedigree_function` | DiabetesPedigreeFunction |
| `age` | Age |

### 52.2 DataFrame Reconstruction

The function constructs a Pandas DataFrame containing:

- Original file row number.
- Eight model measurements.
- Stored probability.
- Stored classification.

The DataFrame is sorted using:

```python
frame = pd.DataFrame(rows).sort_values(
    "File Row"
)
```

This restores the original accepted-record ordering.

### 52.3 Summary Reconstruction

The function calculates:

- Total stored prediction records.
- Positive prediction count.
- Negative prediction count.
- Average positive-class probability.

These statistics are derived from the actual stored records.

### 52.4 Result Adapter

The implementation uses Python's `SimpleNamespace` to construct an object containing the attributes required by the shared batch report generator.

This allows saved records to reuse the existing batch reporting layout without recreating a complete live batch-validation result.

### 52.5 Shared Generator Invocation

The reconstructed information is passed to:

```python
generate_batch_report(
    result,
    None,
    batch_id=batch_id,
    saved_at=min(
        record["created_at"]
        for record in records
    ),
    model_version=first["model_version"]
)
```

The `None` validation argument identifies the absence of the original batch validation information.

## 53. Current Batch and Saved Batch Report Differences

The current batch report has access to the original uploaded data-processing context.

The saved batch report has access only to information retained in the database.

| Information | Current Batch | Saved Batch |
|---|---|---|
| Original uploaded filename | Available when supplied | Not retained |
| Original uploaded record count | Available | N/A |
| Processed record count | Available | Available |
| Excluded record count | Available | N/A |
| Positive prediction count | Available | Available |
| Negative prediction count | Available | Available |
| Warning record count | Available | N/A |
| Average probability | Available | Available |
| Accepted prediction records | Available | Available |
| Original file row numbers | Available | Available |
| Original validation status | Available | N/A |
| Excluded record details | Available when applicable | Not retained |
| Validation error details | Available when applicable | Not retained |
| Validation warning details | Available when applicable | Not retained |
| Saved batch identifier | Optional | Available |
| Classification distribution | Available | Available |
| Probability histogram | Available | Available |

### 53.1 Unavailable Information Handling

The saved batch report explicitly identifies unavailable information.

For example:

```text
Uploaded: N/A
Excluded: N/A
Warning Records: N/A
```

The report does not substitute zero for unavailable historical validation counts.

### 53.2 Importance

An unavailable excluded record count is not equivalent to zero excluded records.

Preserving this distinction prevents historical reports from presenting unsupported processing statistics.

## 54. Report Output Validation

Application integrations perform basic checks on generated PDF data.

### 54.1 Binary Type Validation

The generated report must be a Python `bytes` object.

```python
isinstance(pdf_data, bytes)
```

### 54.2 PDF Header Validation

The generated document must begin with:

```python
b"%PDF-"
```

This identifies the expected PDF file signature.

### 54.3 End-of-File Verification

The individual report tests additionally check the PDF end-of-file marker in representative positive and negative report scenarios.

```python
pdf_bytes.rstrip().endswith(b"%%EOF")
```

### 54.4 Validation Scope

These checks provide basic verification that the returned data resembles a PDF document.

They do not independently verify:

- Every PDF object.
- Complete PDF structural integrity.
- Accurate rendering in every PDF reader.
- Correct placement of every document component.
- Absence of visual clipping.
- Correct text extraction.

Visual inspection and more comprehensive PDF parsing tests are complementary verification methods.

## 55. Report Error Handling

The reporting system uses validation exceptions and application-level error handling.

### 55.1 Error Scenarios

| Error Scenario | Expected Behavior |
|---|---|
| Invalid probability | Reject report generation |
| Non-finite probability | Reject report generation |
| Invalid classification | Reject report generation |
| Inconsistent classification | Reject report generation |
| Missing required measurement | Reject individual report |
| Unsupported page orientation | Raise validation error |
| Invalid card column configuration | Raise validation error |
| Missing logo | Display text-based branding |
| Empty saved batch | Reject reconstruction |
| Incorrect saved batch membership | Reject reconstruction |
| Inconsistent saved model metadata | Reject reconstruction |
| Invalid generated PDF data | Prevent download |
| Report-generation exception | Display application error |

### 55.2 Individual Report Errors

The individual prediction page stores a report-specific error message in session state.

The user can retry report preparation without repeating model inference.

### 55.3 Batch Report Errors

The batch export interface displays an error if PDF generation fails.

Previously prepared CSV and Excel download options remain available when the failure occurs specifically within the PDF-generation section.

### 55.4 Historical Report Errors

The history page displays an error when a saved report cannot be prepared.

The user can initiate report preparation again.

### 55.5 Error Message Design

The application generally displays concise user-facing messages instead of exposing complete internal exception traces.

This improves usability and reduces unnecessary disclosure of implementation details.

## 56. Caching and Performance

Different report contexts use different preparation strategies.

### 56.1 Individual Report Reuse

Individual report bytes are stored in Streamlit session state.

The same prepared PDF can be reused during subsequent application reruns.

A new prediction clears the previous report.

### 56.2 Historical Report Preparation

Historical reports are generated only after an explicit preparation action.

The generated bytes are stored locally within the current session and associated with a report signature.

### 56.3 Batch Export Caching

The batch actions module provides:

```python
@st.cache_data(
    show_spinner=False,
    max_entries=8,
    ttl=600
)
def prepare_export_files(
    result,
    validation,
    batch_id,
    filename
):
```

This function caches CSV and Excel export information.

The cache configuration specifies:

| Setting | Value |
|---|---:|
| Maximum Entries | 8 |
| Time to Live | 600 seconds |
| Spinner | Disabled |

### 56.4 PDF Caching Distinction

The current batch PDF is generated separately from `prepare_export_files()`.

The CSV and Excel caching configuration does not automatically cache the batch PDF.

Consequently, the batch PDF may be regenerated when its export interface is rendered during a Streamlit rerun.

### 56.5 Performance Trade-Offs

Large batch reports may require additional processing time because they contain:

- Complete accepted prediction tables.
- Validation information.
- Multiple charts.
- Repeated page headers.
- Dynamic page numbering.
- Preserved page states.

The implementation prioritizes comprehensive reporting over limiting the PDF to a small preview of the prediction records.

## 57. Report Generation and Database Separation

The report-generation module receives prediction information from the calling application component.

It does not independently establish a database connection.

### 57.1 Responsibility Separation

| Component | Responsibility |
|---|---|
| Machine Learning Pipeline | Generate prediction probabilities |
| Validation Components | Screen and normalize measurements |
| Database Repository | Save and retrieve prediction records |
| Application Pages | Coordinate user interaction and reporting |
| Report Generator | Format supplied information into PDF |
| Streamlit Download Interface | Deliver generated document bytes |

### 57.2 Advantages

This separation provides:

- Reusable reporting functions.
- Reduced database coupling.
- Easier testing with demonstration data.
- Support for unsaved predictions.
- Support for hypothetical simulations.
- Consistent reporting across multiple application pages.

The reporting module can generate a document from supplied valid data without requiring a live database connection.

Historical reporting still depends on the application successfully retrieving the relevant records.

## 58. Educational Disclaimer

The reporting module defines a shared disclaimer.

```python
DISCLAIMER = (
    "UODA DiaML is an educational machine learning project. "
    "Predictions and simulated results are not medical diagnoses "
    "and must not be used for clinical decisions or treatment."
)
```

### 58.1 Disclaimer Component

The reusable disclaimer is constructed through:

```python
create_disclaimer(available_width)
```

The component includes:

- Educational Use Only heading.
- Explanatory disclaimer text.
- Subtle background.
- Border.
- Primary-color accent.

### 58.2 Purpose

The disclaimer communicates that:

- UODA DiaML is an educational project.
- Predictions are generated by a machine learning model.
- Simulation results are hypothetical.
- Prediction reports are not medical diagnoses.
- Results must not be used for clinical decisions or treatment.

### 58.3 Interpretation of Probability

The reported probability is the model's estimated positive-class probability.

It should not be treated as a clinically calibrated individual risk estimate.

The presence of a professionally formatted report does not establish clinical validity.

## 59. Data Privacy Considerations

Generated reports contain health-related measurements and prediction information.

### 59.1 Information Included

Depending on the report type, a PDF may contain:

- Health-related model input measurements.
- Predicted classifications.
- Positive-class probabilities.
- Prediction timestamps.
- Prediction identifiers.
- Batch identifiers.
- Uploaded filenames.
- Validation errors and warnings.
- Original uploaded values appearing in validation details.

### 59.2 In-Memory Report Handling

Normal application reports are generated in memory rather than being permanently written to the server filesystem.

Individual and historical report bytes are retained in session state for download.

### 59.3 Shared Application Limitations

UODA DiaML does not currently implement application-level user authentication or user-specific prediction ownership.

Saved prediction history is not isolated between authenticated users.

### 59.4 Responsible Usage

Users should use synthetic, demonstration, or appropriately authorized educational information.

Real identifiable patient information should not be uploaded to a publicly accessible deployment.

### 59.5 Downloaded Document Responsibility

Once a report is downloaded, its subsequent storage, sharing, printing, and deletion are controlled by the recipient.

The application does not provide password protection, document encryption, or access revocation for downloaded PDF files.

### 59.6 Export Cache Considerations

Streamlit's data cache is not equivalent to session-local storage.

The CSV and Excel export cache should therefore not be considered a user-specific security boundary.

Additional privacy controls would be necessary for handling confidential medical information.

## 60. Automated Individual Report Testing

The project contains dedicated report tests in:

```text
tests/test_individual_report.py
```

The file defines six automated test functions.

### 60.1 Test Coverage

| Test Function | Verification |
|---|---|
| `test_positive_report()` | Positive prediction generates PDF bytes |
| `test_negative_report()` | Negative prediction generates PDF bytes |
| `test_report_with_warnings()` | Valid measurements containing warnings support report generation |
| `test_unsaved_report()` | Report generation does not require a database identifier |
| `test_inconsistent_classification()` | Incompatible probability and classification are rejected |
| `test_missing_measurement()` | Incomplete measurement information is rejected |

### 60.2 Test Data Preparation

The test module defines representative positive, negative, and warning measurement dictionaries.

The helper function:

```python
create_sample_report()
```

validates the supplied measurements using the application's measurement validation rules.

It then invokes the individual report generator with representative prediction information.

### 60.3 Test Execution

The individual report tests can be executed from the project root using:

```bash
python -m pytest tests/test_individual_report.py -v
```

The supplied file establishes the six test scenarios and their assertions.

Actual execution results depend on the project environment and installed dependencies.

## 61. Representative Report Test Scenarios

### 61.1 Positive Prediction

The positive prediction test uses:

| Attribute | Value |
|---|---|
| Probability | 0.570641360863246 |
| Display Probability | 57.06% |
| Classification | Positive |
| Threshold | 40% |
| Prediction ID | 1 |

The test verifies:

- Returned value is bytes.
- PDF header exists.
- PDF end-of-file marker exists.

### 61.2 Negative Prediction

The negative prediction test uses:

| Attribute | Value |
|---|---|
| Probability | 0.0333451104600568 |
| Display Probability | 3.33% |
| Classification | Negative |
| Threshold | 40% |
| Prediction ID | 2 |

The same basic PDF output checks are applied.

### 61.3 Prediction with Warnings

The warning test uses a glucose measurement of 280 mg/dL.

The measurement validation result must:

- Remain valid.
- Contain at least one warning.

The test then generates a positive prediction report using a representative probability of approximately 88.39%.

### 61.4 Unsaved Prediction

The unsaved report test supplies:

```python
prediction_id=None
```

The expected behavior is successful PDF generation without requiring a database identifier.

### 61.5 Inconsistent Classification

The inconsistent classification test supplies:

```text
Probability: 57.06%
Threshold: 40.00%
Classification: Negative
```

The report generator is expected to raise a `ValueError`.

The test verifies that the error message contains the word `Classification`.

### 61.6 Missing Measurement

The missing measurement test removes the Glucose feature from an otherwise complete measurement dictionary.

The report generator is expected to reject the incomplete measurement information.

The test verifies that the error message identifies Glucose.

## 62. Individual Report Preview Generation

The individual report test module also provides:

```python
generate_report_previews()
```

This function generates sample PDF files for visual inspection.

### 62.1 Preview Output Directory

```text
tests/report_previews/
```

### 62.2 Generated Preview Files

| Filename | Scenario |
|---|---|
| `Individual_Positive.pdf` | Positive prediction |
| `Individual_Negative.pdf` | Negative prediction |
| `Individual_With_Warnings.pdf` | Prediction containing validation warnings |
| `Individual_Unsaved.pdf` | Prediction without a database identifier |

### 62.3 Preview Generation Command

From the project root:

```bash
python -m tests.test_individual_report
```

The preview-generation function creates the output directory when necessary and writes the generated PDF bytes to individual files.

### 62.4 Purpose

These preview files allow developers to inspect:

- Report layout.
- Branding.
- Measurement table formatting.
- Classification colors.
- Probability visualizations.
- Warning presentation.
- Unsaved prediction identification.
- Page numbering.
- Educational disclaimer placement.

Preview generation is a development verification activity rather than part of the normal application download workflow.

## 63. Shared Report Template Verification

The project includes:

```text
tests/test_report_preview.py
```

This script verifies the reusable PDF document-building components through a representative preview document.

### 63.1 Components Included

The preview contains:

- Individual prediction metadata.
- Positive classification summary card.
- Probability summary card.
- Probability bar.
- Submitted measurement table.
- Educational disclaimer.
- Explicit page break.
- What-If probability comparison.
- Classification distribution chart.
- Batch summary cards.

### 63.2 Preview Values

The template preview uses illustrative prediction information.

| Attribute | Value |
|---|---|
| Prediction ID | #001 |
| Model | Random Forest |
| Model Version | v1.0 |
| Original Probability | 57.06% |
| Simulated Probability | 28.40% |
| Threshold | 40.00% |
| Processed Records | 5 |
| Positive Records | 3 |
| Negative Records | 2 |

The comparison values are explicitly identified as illustrative probabilities for layout testing.

### 63.3 Preview Output

```text
tests/UODA_DiaML_Report_Preview.pdf
```

### 63.4 Preview Execution

```bash
python -m tests.test_report_preview
```

### 63.5 Testing Classification

Despite its filename, `test_report_preview.py` is primarily a manually executable preview-generation script.

It defines a `main()` function rather than dedicated automated pytest assertions.

Its generated document supports visual verification of the shared reporting components.

It should not be counted as an additional automated report test solely because its filename begins with `test_`.

## 64. Report Verification Strategy

The report-generation feature can be evaluated through automated tests, preview generation, and manual application testing.

### 64.1 Automated Verification

Automated tests verify:

- PDF binary output.
- Basic PDF file markers.
- Positive prediction reporting.
- Negative prediction reporting.
- Warning-compatible reporting.
- Unsaved prediction reporting.
- Classification consistency.
- Required measurement availability.

### 64.2 Visual Verification

Visual inspection should examine:

- Logo positioning.
- Header alignment.
- Footer alignment.
- Page numbering.
- Text readability.
- Table column alignment.
- Summary card consistency.
- Chart readability.
- Warning presentation.
- Page breaks.
- Long table pagination.
- Disclaimer visibility.

### 64.3 Application Integration Verification

| Scenario | Expected Result |
|---|---|
| Complete individual prediction | PDF becomes available |
| Individual database save failure | Unsaved report remains supported |
| Retry failed individual report | Existing prediction reused |
| Submit new individual prediction | Previous PDF invalidated |
| Modify What-If scenario | Report represents the active comparison |
| Generate unsaved batch report | PDF available without database saving |
| Generate saved batch report | Saved batch identifier included |
| Generate report containing excluded rows | Validation details included |
| Prepare historical prediction report | Stored prediction information used |
| Select another historical record | Unrelated cached report not displayed |
| Prepare historical batch report | Stored batch information reconstructed |
| Download prepared report | Download does not itself repeat prediction |

These scenarios define the intended verification coverage.

They do not represent additional independently executed automated tests.

## 65. Development Challenges and Solutions

### 65.1 Repeated Report Layout Implementation

**Challenge:** Implementing separate PDF layouts for every application page would duplicate styling and document-generation logic.

**Solution:** Introduce a centralized reporting module and reusable `PDFReportBuilder` class.

### 65.2 Professional Document Formatting

**Challenge:** Raw prediction values are difficult to interpret when presented without visual hierarchy.

**Solution:** Implement consistent typography, summary cards, metadata tables, classification colors, and structured report sections.

### 65.3 PDF-Compatible Charts

**Challenge:** Interactive application charts cannot be directly embedded as interactive elements within ordinary PDF documents.

**Solution:** Implement custom ReportLab graphical components for static PDF visualizations.

### 65.4 Accurate Total Page Numbering

**Challenge:** The total number of document pages may not be known until layout generation is complete.

**Solution:** Preserve page states using `NumberedCanvas` and apply final page numbers during document finalization.

### 65.5 Unequal Summary Card Heights

**Challenge:** Different card descriptions can produce inconsistent component heights.

**Solution:** Measure the natural card heights and apply the maximum height within each row.

### 65.6 Wide Batch Record Tables

**Challenge:** Batch prediction records contain numerous measurement and prediction columns.

**Solution:** Use landscape A4 documents, compact table typography, and repeated header rows.

### 65.7 Missing Logo Assets

**Challenge:** A missing or unreadable logo could interrupt document generation.

**Solution:** Implement text-based branding as a fallback.

### 65.8 Repeated Streamlit Reruns

**Challenge:** Streamlit reruns can cause unnecessary report generation.

**Solution:** Reuse prepared individual PDF bytes through session state and generate historical reports on demand.

### 65.9 Stale Individual Reports

**Challenge:** A previously generated report could remain associated with a newer prediction.

**Solution:** Clear report-related session state when the prediction state is reset.

### 65.10 Unsubmitted Measurement Changes

**Challenge:** Users may edit visible input fields after generating a prediction.

**Solution:** Generate the report using the original submitted measurements retained in session state.

### 65.11 Database Saving Failures

**Challenge:** Database connectivity problems should not necessarily prevent users from obtaining an existing prediction report.

**Solution:** Support report generation without a saved prediction identifier.

### 65.12 Historical Batch Reconstruction

**Challenge:** Saved batch records do not retain the complete original validation result.

**Solution:** Reconstruct available prediction statistics and explicitly identify unavailable historical information.

### 65.13 Inconsistent Historical Metadata

**Challenge:** A reconstructed batch report could contain records generated using inconsistent model settings.

**Solution:** Validate batch membership, model name, model version, threshold, and classification consistency.

### 65.14 Unsafe Paragraph Text

**Challenge:** Uploaded text may contain characters interpreted as paragraph markup.

**Solution:** Escape supplied text before inserting it into ReportLab paragraphs.

### 65.15 Excessively Long Validation Values

**Challenge:** Long uploaded text can interfere with printable report layout.

**Solution:** Limit the printable representation of validation values and direct users to the Excel export for complete information.

### 65.16 Medical Interpretation Risks

**Challenge:** A professionally formatted prediction report may be mistaken for a medical document.

**Solution:** Include explicit educational-use disclaimers and distinguish model probabilities from medical diagnoses.

## 66. Architectural Design Decisions

### 66.1 Centralized Reporting Infrastructure

All supported reporting contexts share common document-generation components.

### 66.2 Separation from Model Inference

The report generator formats existing prediction information rather than performing model training or inference.

### 66.3 In-Memory Document Generation

Normal application reports are generated as binary data without requiring permanent server-side PDF files.

### 66.4 Reusable Visual Components

Probability and classification visualizations are implemented as reusable ReportLab components.

### 66.5 Context-Appropriate Page Orientation

Portrait documents are used for individual and simulation reports.

Landscape documents are used for wide batch prediction tables.

### 66.6 Consistent Branding

All reports reuse the project identity, color palette, typography, and educational messaging.

### 66.7 Session-Local Individual Reports

Prepared individual reports are associated with the current prediction session.

### 66.8 On-Demand Historical Reports

Historical report preparation occurs through an explicit user action.

### 66.9 Database-Independent Report Generation

Current prediction reports remain supported even when the prediction has not been stored.

### 66.10 Accurate Historical Information

Saved batch reports explicitly distinguish available stored information from unavailable original processing details.

### 66.11 Complementary Export Formats

PDF reports provide structured analytical presentation.

CSV and Excel exports provide complementary machine-readable and detailed tabular information.

### 66.12 Educational Scope

The reporting system is designed for educational machine learning analysis rather than clinical documentation.

## 67. Current Implementation Limitations

### 67.1 Static PDF Visualizations

PDF charts do not provide the interactive controls available in the Streamlit application.

### 67.2 Fixed Report Templates

Report layouts and included sections are determined by the report-generation functions.

The application does not currently provide a complete custom report designer or user-controlled section selection interface.

### 67.3 Historical Validation Information

Previously saved prediction records do not retain all original validation warnings and errors.

Historical reports cannot fully reproduce every detail of the original live report.

### 67.4 Missing Historical Upload Metadata

Saved batch reports cannot reconstruct original filenames, total uploaded record counts, or excluded record counts when those values were not stored.

### 67.5 No Consolidated History Report

The current history integration supports selected prediction reports and selected saved batch reports.

It does not implement a single report covering every unrelated prediction record in the complete history.

### 67.6 Batch PDF Regeneration

The current batch PDF is not included in the CSV and Excel export cache.

Repeated application reruns may regenerate the document.

### 67.7 Large Report Resource Usage

Comprehensive batch reports may consume substantial processing time and memory.

The current report-generation architecture constructs document content in memory.

### 67.8 Page State Memory Usage

Dynamic total-page numbering requires preserving page states until document finalization.

This increases memory usage for long reports.

### 67.9 Truncated Validation Text

Uploaded validation values longer than the configured printable limit are shortened in the PDF.

The Excel export is required to review the complete corresponding information.

### 67.10 Limited PDF Structural Verification

The application primarily checks the returned binary type and PDF header.

More comprehensive PDF parsing and content verification are not established by the supplied report tests.

### 67.11 Limited Automated Report Coverage

The dedicated automated report tests primarily cover individual prediction reports.

The shared template preview provides visual verification of additional components but does not replace automated tests for every report type.

### 67.12 No PDF Password Protection

Generated documents are not protected through report-specific passwords or encryption.

### 67.13 No Digital Signatures

The application does not digitally sign generated prediction reports.

### 67.14 No Report Audit Trail

The reporting module does not maintain a separate persistent audit log of generated or downloaded reports.

### 67.15 No User-Specific Report Authorization

The application does not implement authenticated user ownership of prediction records or report downloads.

### 67.16 Font and Language Limitations

The reporting templates primarily use Helvetica and Helvetica-Bold.

Comprehensive multilingual text rendering is not explicitly implemented.

### 67.17 No Clinical Validation

Generated reports are not clinically validated medical documents.

Their professional appearance does not establish diagnostic reliability.

## 68. Future Improvements

Potential future reporting enhancements include:

| Enhancement | Description |
|---|---|
| Custom Report Sections | Allow users to select optional report content |
| Consolidated History Report | Export multiple unrelated historical predictions |
| Report Preview Interface | Display the generated document before download |
| Historical Validation Persistence | Preserve original validation details |
| Historical Upload Metadata | Retain complete batch-processing information |
| On-Demand Batch PDF Generation | Avoid unnecessary report regeneration |
| Session-Local Batch PDF Reuse | Reuse prepared batch PDF bytes safely |
| Large Report Optimization | Reduce memory and processing requirements |
| Advanced PDF Verification | Validate document structure and extracted content |
| Expanded Automated Testing | Test simulation, batch and historical reports |
| Multilingual Reporting | Support additional languages and fonts |
| Accessible PDF Documents | Improve document accessibility and reading structure |
| PDF Password Protection | Provide optional document-level protection |
| Digital Signatures | Support document authenticity verification |
| Report Audit Logging | Record report preparation and download events |
| User-Specific Authorization | Restrict access to saved prediction reports |
| Configurable Report Branding | Support controlled branding customization |

These enhancements represent potential future development opportunities rather than features currently implemented.

## 69. Report Generation Function Reference

### 69.1 Utility Functions

| Function | Responsibility |
|---|---|
| `get_current_timestamp()` | Return the current UTC timestamp |
| `format_timestamp()` | Format report timestamps |
| `generate_report_filename()` | Generate timestamped PDF filenames |
| `validate_probability()` | Validate probability values |
| `format_probability()` | Format probabilities as percentages |
| `normalize_classification()` | Standardize classification labels |
| `get_classification_color()` | Retrieve classification foreground color |
| `get_classification_background()` | Retrieve classification background color |
| `format_measurement()` | Apply measurement-specific formatting |
| `safe_text()` | Escape text for PDF paragraph rendering |
| `create_report_styles()` | Construct shared paragraph styles |

### 69.2 Layout Functions

| Function | Responsibility |
|---|---|
| `draw_logo()` | Render project logo |
| `draw_page_header()` | Render recurring page header |
| `draw_page_footer()` | Render recurring page footer |
| `create_data_table()` | Construct formatted data tables |
| `create_metadata_table()` | Construct report metadata tables |
| `create_summary_cards()` | Construct analytical summary cards |
| `create_measurement_table()` | Construct measurement tables |
| `create_disclaimer()` | Construct educational disclaimer |

### 69.3 Reporting Classes

| Class | Responsibility |
|---|---|
| `NumberedCanvas` | Apply final page numbering |
| `PDFReportBuilder` | Coordinate reusable PDF document construction |
| `ProbabilityBar` | Render individual probability visualization |
| `ProbabilityComparisonChart` | Render probability comparison |
| `ClassificationDistributionChart` | Render classification distribution |
| `BatchProbabilityHistogram` | Render batch probability histogram |

### 69.4 Specialized Report Functions

| Function | Responsibility |
|---|---|
| `generate_individual_report()` | Generate current or saved individual prediction report |
| `generate_what_if_report()` | Generate hypothetical simulation comparison report |
| `generate_batch_report()` | Generate current or reconstructed batch report |
| `generate_saved_batch_report()` | Reconstruct reporting information from saved batch records |

### 69.5 Application Integration Functions

| Function | Location | Responsibility |
|---|---|---|
| `prepare_prediction_report()` | `pages/prediction.py` | Prepare individual PDF bytes |
| `render_prediction_report()` | `pages/prediction.py` | Display individual report controls |
| `render_batch_exports()` | `components/batch_actions.py` | Prepare and display batch export options |
| `prepare_export_files()` | `components/batch_actions.py` | Cache CSV and Excel exports |
| `render_saved_report()` | `pages/history.py` | Prepare and download historical reports |

## 70. Related Documentation

Additional implementation details are maintained in the following technical documents.

| Document | Related Information |
|---|---|
| [System Architecture](system_architecture.md) | Overall application architecture |
| [Application Development](application_development.md) | Streamlit interface and application integration |
| [Machine Learning Pipeline](ml_pipeline.md) | Model training, evaluation and prediction |
| [Data Analytics](data_analytics.md) | Statistical analysis and visualizations |
| [What-If Simulator](what_if_simulator.md) | Hypothetical prediction comparison |
| [Batch Prediction](batch_prediction.md) | Batch processing and validation |
| [Database Integration](database_integration.md) | Persistent prediction storage and retrieval |
| [Testing Report](testing_report.md) | Project verification and testing |
| [User Guide](user_guide.md) | End-user reporting instructions |
| [Deployment Guide](deployment_guide.md) | Application environment and deployment |

## 71. Conclusion

The Personalized Prediction Report Generator extends UODA DiaML beyond conventional machine learning prediction interfaces by providing structured, portable analytical documents.

The reporting system integrates ReportLab, reusable document-building components, custom PDF visualizations, standardized measurement formatting, prediction validation, dynamic page numbering, and consistent project branding.

Its centralized architecture supports current individual predictions, hypothetical simulations, batch prediction results, saved individual predictions, and reconstructed saved batch reports.

The application integrates report generation with Streamlit session management, downloadable binary files, database retrieval, validation information, and report-specific error handling.

By separating report construction from model inference and database operations, the implementation improves modularity, maintainability, and reuse across the application.

The reporting system also distinguishes available prediction information from unavailable historical validation details, preserving the accuracy of reconstructed reports.

As an original feature of UODA DiaML, the Personalized Prediction Report Generator demonstrates the integration of machine learning, data analytics, software engineering, document generation, and user-oriented application development.

All generated reports remain strictly within the educational scope of the project and must not be used as medical diagnoses or clinical decision-making documents.

---

**Project:** UODA DiaML — Diabetes Prediction & Analytics System

**Group:** Group 6

**Original Feature:** Personalized Prediction Report Generator

**Technical Documentation:** Mustabshera Binte Junayed
