import csv
from io import BytesIO, StringIO
from pathlib import Path
from zipfile import BadZipFile, ZipFile

import pandas as pd
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill, Alignment

from components.validation import FEATURE_COLUMNS
from components.batch_validation import MAX_BATCH_ROWS


MAX_FILE_SIZE_MB = 5
MAX_FILE_SIZE_BYTES = MAX_FILE_SIZE_MB * 1024 * 1024
MAX_EXCEL_UNCOMPRESSED_BYTES = 50 * 1024 * 1024
MAX_EXCEL_ARCHIVE_ENTRIES = 1000
MAX_BATCH_COLUMNS = 100

SUPPORTED_EXTENSIONS = [".csv", ".xlsx"]

SAMPLE_RECORDS = [
    [2, 145, 78, 25, 110, 29.5, 0.45, 35],
    [1, 95, 70, 20, 80, 23.5, 0.25, 25],
    [3, 130, 82, 30, 125, 31.2, 0.62, 42],
    [0, 110, 72, 22, 90, 24.8, 0.31, 28],
    [5, 180, 88, 35, 210, 36.4, 0.85, 52],
]


# Create blank or sample measurement templates.
def create_template_dataframe(include_samples=False):
    return pd.DataFrame(
        SAMPLE_RECORDS if include_samples else [],
        columns=FEATURE_COLUMNS,
    )


# Generate a downloadable CSV template.
def generate_csv_template(include_samples=False):
    dataframe = create_template_dataframe(include_samples)

    return dataframe.to_csv(
        index=False
    ).encode("utf-8-sig")


# Generate a formatted Excel template.
def generate_excel_template(include_samples=False):
    dataframe = create_template_dataframe(include_samples)

    buffer = BytesIO()

    with pd.ExcelWriter(
        buffer,
        engine="openpyxl",
    ) as writer:
        dataframe.to_excel(
            writer,
            sheet_name="Measurements",
            index=False,
        )

        worksheet = writer.sheets["Measurements"]

        for cell in worksheet[1]:
            cell.font = Font(
                bold=True,
                color="FFFFFF",
            )

            cell.fill = PatternFill(
                fill_type="solid",
                fgColor="0F766E",
            )

            cell.alignment = Alignment(
                horizontal="center",
                vertical="center",
            )

            worksheet.column_dimensions[
                cell.column_letter
            ].width = max(
                len(str(cell.value)) + 5,
                16,
            )

        worksheet.row_dimensions[1].height = 28
        worksheet.freeze_panes = "A2"

    return buffer.getvalue()


# Format uploaded file sizes.
def format_file_size(size):
    if size < 0:
        raise ValueError(
            "File size cannot be negative."
        )

    if size < 1024:
        return f"{size} B"

    if size < 1024 * 1024:
        return f"{size / 1024:.1f} KB"

    return f"{size / (1024 * 1024):.2f} MB"


# Validate the uploaded binary content.
def validate_file_content(content):
    if not isinstance(
        content,
        (bytes, bytearray),
    ):
        raise ValueError(
            "Uploaded file content must be binary data."
        )

    if not content:
        raise ValueError(
            "The uploaded file is empty."
        )

    if len(content) > MAX_FILE_SIZE_BYTES:
        raise ValueError(
            f"The uploaded file exceeds the "
            f"{MAX_FILE_SIZE_MB} MB size limit."
        )


# Validate file format and size.
def validate_uploaded_file(filename, content):
    if not isinstance(filename, (str, Path)):
        raise ValueError(
            "A valid filename is required."
        )

    if not str(filename).strip():
        raise ValueError(
            "A valid filename is required."
        )

    extension = Path(filename).suffix.lower()

    if extension not in SUPPORTED_EXTENSIONS:
        raise ValueError(
            "Unsupported file format. Upload a CSV "
            "or Excel (.xlsx) file."
        )

    validate_file_content(content)

    return extension


# Validate and preserve the original column headers.
def validate_headers(headers):
    if headers is None or len(headers) == 0:
        raise ValueError(
            "The dataset does not contain column headers."
        )

    if len(headers) > MAX_BATCH_COLUMNS:
        raise ValueError(
            f"A maximum of {MAX_BATCH_COLUMNS} "
            "columns is allowed."
        )

    normalized_headers = [
        str(header) if header is not None else ""
        for header in headers
    ]

    if any(
        not header.strip()
        for header in normalized_headers
    ):
        raise ValueError(
            "Every dataset column must have a name."
        )

    if any(
        "\x00" in header
        for header in normalized_headers
    ):
        raise ValueError(
            "Column headers contain invalid null characters."
        )

    return normalized_headers


# Preserve original headers and submitted values.
def build_dataframe(headers, records):
    headers = validate_headers(headers)

    if len(records) > MAX_BATCH_ROWS:
        raise ValueError(
            f"A maximum of {MAX_BATCH_ROWS:,} "
            "records is allowed."
        )

    return pd.DataFrame(
        records,
        columns=headers,
        dtype=object,
    )


# Decode supported CSV text encodings.
def decode_csv_content(content):
    validate_file_content(content)

    try:
        if content.startswith(
            (b"\xff\xfe", b"\xfe\xff")
        ):
            decoded = content.decode("utf-16")

        else:
            decoded = content.decode("utf-8-sig")

    except UnicodeDecodeError as error:
        raise ValueError(
            "Unable to decode the CSV file. "
            "Save it using UTF-8 encoding."
        ) from error

    if "\x00" in decoded:
        raise ValueError(
            "The CSV file contains invalid null characters."
        )

    if not decoded.strip():
        raise ValueError(
            "The CSV file does not contain column headers."
        )

    return decoded


# Read CSV files without renaming duplicate headers.
def read_csv_file(content):
    decoded = decode_csv_content(content)

    reader = csv.reader(
        StringIO(decoded, newline=""),
        strict=True,
    )

    try:
        headers = next(reader, None)

        if not headers:
            raise ValueError(
                "The CSV file does not contain column headers."
            )

        headers = validate_headers(headers)
        column_count = len(headers)

        records = []

        for row_number, row in enumerate(
            reader,
            start=2,
        ):
            if len(records) >= MAX_BATCH_ROWS:
                raise ValueError(
                    f"A maximum of {MAX_BATCH_ROWS:,} "
                    "records is allowed."
                )

            if len(row) > column_count:
                raise ValueError(
                    f"File row {row_number} contains more "
                    "values than the header defines."
                )

            # Preserve incomplete rows for validation.
            if len(row) < column_count:
                row.extend(
                    [None] * (column_count - len(row))
                )

            records.append(row)

    except csv.Error as error:
        raise ValueError(
            f"Invalid CSV structure: {error}"
        ) from error

    return build_dataframe(headers, records)


# Validate Excel archive structure and expanded size.
def validate_excel_archive(content):
    validate_file_content(content)

    try:
        with ZipFile(BytesIO(content)) as archive:
            entries = archive.infolist()

            if not entries:
                raise ValueError(
                    "The Excel archive is empty."
                )

            if len(entries) > MAX_EXCEL_ARCHIVE_ENTRIES:
                raise ValueError(
                    "The Excel archive contains too many files."
                )

            filenames = [
                entry.filename
                for entry in entries
            ]

            if len(filenames) != len(set(filenames)):
                raise ValueError(
                    "The Excel archive contains duplicate files."
                )

            if any(
                entry.flag_bits & 0x1
                for entry in entries
            ):
                raise ValueError(
                    "Encrypted Excel files are not supported."
                )

            total_size = sum(
                entry.file_size
                for entry in entries
            )

            if total_size > MAX_EXCEL_UNCOMPRESSED_BYTES:
                raise ValueError(
                    "The expanded Excel file is too large "
                    "to process safely."
                )

            required_entries = {
                "[Content_Types].xml",
                "_rels/.rels",
            }

            if not required_entries.issubset(
                set(filenames)
            ):
                raise ValueError(
                    "Unable to read the Excel file. "
                    "Make sure it is a valid, "
                    "unencrypted .xlsx workbook."
                )

    except BadZipFile as error:
        raise ValueError(
            "Unable to read the Excel file. Make sure "
            "it is a valid, unencrypted .xlsx workbook."
        ) from error


# Check declared worksheet dimensions.
def validate_worksheet_dimensions(worksheet):
    if (
        worksheet.max_column is not None
        and worksheet.max_column > MAX_BATCH_COLUMNS
    ):
        raise ValueError(
            f"A maximum of {MAX_BATCH_COLUMNS} "
            "columns is allowed."
        )

    if (
        worksheet.max_row is not None
        and worksheet.max_row > MAX_BATCH_ROWS + 1
    ):
        raise ValueError(
            f"A maximum of {MAX_BATCH_ROWS:,} "
            "records is allowed."
        )


# Read and validate Excel worksheet headers.
def extract_excel_headers(rows):
    headers = next(rows, None)

    if not headers:
        raise ValueError(
            "The Excel worksheet contains no headers."
        )

    headers = list(headers)

    while headers and headers[-1] is None:
        headers.pop()

    if not headers:
        raise ValueError(
            "The Excel worksheet contains no headers."
        )

    return validate_headers(headers)


# Read Excel records while preserving their positions.
def extract_excel_records(rows, column_count):
    records = []

    for row_number, row in enumerate(
        rows,
        start=2,
    ):
        if len(records) >= MAX_BATCH_ROWS:
            raise ValueError(
                f"A maximum of {MAX_BATCH_ROWS:,} "
                "records is allowed."
            )

        row = list(row)

        if any(
            value is not None
            for value in row[MAX_BATCH_COLUMNS:]
        ):
            raise ValueError(
                f"A maximum of {MAX_BATCH_COLUMNS} "
                "columns is allowed."
            )

        extra_values = row[column_count:]

        if any(
            value is not None
            for value in extra_values
        ):
            raise ValueError(
                f"File row {row_number} contains values "
                "outside the defined header columns."
            )

        row = row[:column_count]

        if len(row) < column_count:
            row.extend(
                [None] * (column_count - len(row))
            )

        records.append(row)

    return records


# Read the first Excel worksheet.
def read_excel_file(content):
    workbook = None

    try:
        validate_excel_archive(content)

        workbook = load_workbook(
            BytesIO(content),
            read_only=True,
            data_only=True,
            keep_links=False,
        )

        if not workbook.worksheets:
            raise ValueError(
                "The Excel file contains no worksheets."
            )

        worksheet = workbook.worksheets[0]

        validate_worksheet_dimensions(worksheet)

        # Avoid relying on incorrectly declared worksheet dimensions.
        worksheet.reset_dimensions()

        rows = worksheet.iter_rows(
            values_only=True,
        )

        headers = extract_excel_headers(rows)

        records = extract_excel_records(
            rows,
            len(headers),
        )

        return build_dataframe(
            headers,
            records,
        )

    except ValueError:
        raise

    except Exception as error:
        raise ValueError(
            "Unable to read the Excel file. Make sure "
            "it is a valid, unencrypted .xlsx workbook."
        ) from error

    finally:
        if workbook is not None:
            workbook.close()


# Select the appropriate file parser.
def read_batch_file(filename, content):
    extension = validate_uploaded_file(
        filename,
        content,
    )

    if extension == ".csv":
        return read_csv_file(content)

    return read_excel_file(content)