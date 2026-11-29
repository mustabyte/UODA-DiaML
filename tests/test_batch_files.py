from io import BytesIO
from pathlib import Path
from zipfile import ZipFile
import re

import pandas as pd
import pytest

from openpyxl import Workbook, load_workbook

from components.validation import FEATURE_COLUMNS

from components.batch_validation import (
    MAX_BATCH_ROWS,
    validate_batch_input,
)

from components.batch_files import (
    MAX_FILE_SIZE_BYTES,
    MAX_BATCH_COLUMNS,
    MAX_EXCEL_ARCHIVE_ENTRIES,
    SAMPLE_RECORDS,
    create_template_dataframe,
    generate_csv_template,
    generate_excel_template,
    read_batch_file,
    format_file_size,
    validate_uploaded_file,
    validate_excel_archive,
    build_dataframe,
)


# Test blank template generation.
def test_blank_template():
    dataframe = create_template_dataframe()

    assert dataframe.empty
    assert list(dataframe.columns) == FEATURE_COLUMNS


# Test sample template generation.
def test_sample_template():
    dataframe = create_template_dataframe(True)

    assert len(dataframe) == len(SAMPLE_RECORDS)
    assert list(dataframe.columns) == FEATURE_COLUMNS


# Test blank CSV template compatibility.
def test_blank_csv_template():
    dataframe = read_batch_file(
        "blank.csv",
        generate_csv_template(),
    )

    assert dataframe.empty
    assert list(dataframe.columns) == FEATURE_COLUMNS


# Test sample CSV template compatibility.
def test_sample_csv_template():
    dataframe = read_batch_file(
        "sample.csv",
        generate_csv_template(True),
    )

    validation = validate_batch_input(dataframe)

    assert validation.is_file_valid
    assert validation.valid_rows == len(SAMPLE_RECORDS)
    assert validation.invalid_rows == 0


# Test blank Excel template compatibility.
def test_blank_excel_template():
    dataframe = read_batch_file(
        "blank.xlsx",
        generate_excel_template(),
    )

    assert dataframe.empty
    assert list(dataframe.columns) == FEATURE_COLUMNS


# Test sample Excel template compatibility.
def test_sample_excel_template():
    dataframe = read_batch_file(
        "sample.xlsx",
        generate_excel_template(True),
    )

    validation = validate_batch_input(dataframe)

    assert validation.is_file_valid
    assert validation.valid_rows == len(SAMPLE_RECORDS)
    assert validation.invalid_rows == 0


# Test unsupported file extensions.
def test_unsupported_file_type():
    with pytest.raises(
        ValueError,
        match="Unsupported file format",
    ):
        read_batch_file(
            "sample.txt",
            b"sample content",
        )


# Test empty uploaded files.
def test_empty_file():
    with pytest.raises(
        ValueError,
        match="empty",
    ):
        read_batch_file(
            "sample.csv",
            b"",
        )


# Test the maximum upload size.
def test_file_size_limit():
    content = b"x" * (MAX_FILE_SIZE_BYTES + 1)

    with pytest.raises(
        ValueError,
        match="size limit",
    ):
        read_batch_file(
            "large.csv",
            content,
        )


# Test preservation of duplicate CSV headers.
def test_duplicate_csv_headers():
    headers = ",".join(
        [*FEATURE_COLUMNS, "Glucose"]
    )

    values = ",".join(
        map(str, [*SAMPLE_RECORDS[0], 150])
    )

    content = (
        f"{headers}\n{values}\n"
    ).encode("utf-8")

    dataframe = read_batch_file(
        "duplicate.csv",
        content,
    )

    validation = validate_batch_input(dataframe)

    assert not validation.is_file_valid
    assert "Glucose" in validation.duplicate_columns


# Test preservation of duplicate Excel headers.
def test_duplicate_excel_headers():
    dataframe = pd.DataFrame(
        [[*SAMPLE_RECORDS[0], 150]],
        columns=[*FEATURE_COLUMNS, "Glucose"],
    )

    buffer = BytesIO()

    dataframe.to_excel(
        buffer,
        index=False,
        engine="openpyxl",
    )

    parsed = read_batch_file(
        "duplicate.xlsx",
        buffer.getvalue(),
    )

    validation = validate_batch_input(parsed)

    assert not validation.is_file_valid
    assert "Glucose" in validation.duplicate_columns


# Test preservation of blank CSV records.
def test_blank_csv_record():
    headers = ",".join(FEATURE_COLUMNS)

    first = ",".join(
        map(str, SAMPLE_RECORDS[0])
    )

    second = ",".join(
        map(str, SAMPLE_RECORDS[1])
    )

    content = (
        f"{headers}\n{first}\n\n{second}\n"
    ).encode("utf-8")

    dataframe = read_batch_file(
        "blank_row.csv",
        content,
    )

    validation = validate_batch_input(dataframe)

    assert validation.total_rows == 3
    assert validation.valid_rows == 2
    assert validation.invalid_rows == 1

    assert validation.valid_data[
        "File Row"
    ].tolist() == [2, 4]


# Test preservation of blank Excel records.
def test_blank_excel_record():
    dataframe = pd.DataFrame(
        [
            SAMPLE_RECORDS[0],
            [None] * len(FEATURE_COLUMNS),
            SAMPLE_RECORDS[1],
        ],
        columns=FEATURE_COLUMNS,
    )

    buffer = BytesIO()

    dataframe.to_excel(
        buffer,
        index=False,
        engine="openpyxl",
    )

    parsed = read_batch_file(
        "blank_row.xlsx",
        buffer.getvalue(),
    )

    validation = validate_batch_input(parsed)

    assert validation.total_rows == 3
    assert validation.invalid_rows == 1

    assert validation.valid_data[
        "File Row"
    ].tolist() == [2, 4]


# Test incomplete CSV records.
def test_incomplete_csv_record():
    headers = ",".join(FEATURE_COLUMNS)

    values = ",".join(
        map(str, SAMPLE_RECORDS[0][:-1])
    )

    content = (
        f"{headers}\n{values}\n"
    ).encode("utf-8")

    dataframe = read_batch_file(
        "incomplete.csv",
        content,
    )

    validation = validate_batch_input(dataframe)

    assert validation.invalid_rows == 1
    assert "Age" in validation.errors["Field"].tolist()


# Test records containing additional CSV values.
def test_extra_csv_values():
    headers = ",".join(FEATURE_COLUMNS)

    values = ",".join(
        map(str, [*SAMPLE_RECORDS[0], 999])
    )

    content = (
        f"{headers}\n{values}\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="more values",
    ):
        read_batch_file(
            "extra_values.csv",
            content,
        )


# Test the CSV record limit.
def test_csv_row_limit():
    headers = ",".join(FEATURE_COLUMNS)

    values = ",".join(
        map(str, SAMPLE_RECORDS[0])
    )

    content = (
        headers
        + "\n"
        + (values + "\n") * (MAX_BATCH_ROWS + 1)
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="maximum",
    ):
        read_batch_file(
            "large_dataset.csv",
            content,
        )


# Test the Excel record limit.
def test_excel_row_limit():
    dataframe = pd.DataFrame(
        [SAMPLE_RECORDS[0]] * (MAX_BATCH_ROWS + 1),
        columns=FEATURE_COLUMNS,
    )

    buffer = BytesIO()

    dataframe.to_excel(
        buffer,
        index=False,
        engine="openpyxl",
    )

    with pytest.raises(
        ValueError,
        match="maximum",
    ):
        read_batch_file(
            "large_dataset.xlsx",
            buffer.getvalue(),
        )


# Test the maximum number of columns.
def test_column_limit():
    headers = ",".join(
        f"Column{i}"
        for i in range(MAX_BATCH_COLUMNS + 1)
    )

    content = (
        headers + "\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="columns",
    ):
        read_batch_file(
            "wide_dataset.csv",
            content,
        )


# Test unnamed CSV columns.
def test_unnamed_column():
    content = (
        "Pregnancies,Glucose,,Age\n"
        "2,145,29.5,35\n"
    ).encode("utf-8")

    with pytest.raises(
        ValueError,
        match="column must have a name",
    ):
        read_batch_file(
            "unnamed_column.csv",
            content,
        )


# Test invalid Excel file content.
def test_invalid_excel_file():
    with pytest.raises(
        ValueError,
        match="Unable to read",
    ):
        read_batch_file(
            "invalid.xlsx",
            b"not an excel file",
        )


# Test unsupported CSV encoding.
def test_invalid_csv_encoding():
    with pytest.raises(
        ValueError,
        match="UTF-8",
    ):
        read_batch_file(
            "invalid_encoding.csv",
            b"\xff\xfe\x80",
        )


# Test selection of the first Excel worksheet.
def test_excel_first_worksheet():
    buffer = BytesIO()

    first = create_template_dataframe(True)
    second = pd.DataFrame({"Unused": [1, 2]})

    with pd.ExcelWriter(
        buffer,
        engine="openpyxl",
    ) as writer:
        first.to_excel(
            writer,
            sheet_name="Measurements",
            index=False,
        )

        second.to_excel(
            writer,
            sheet_name="Other Data",
            index=False,
        )

    dataframe = read_batch_file(
        "multiple_sheets.xlsx",
        buffer.getvalue(),
    )

    assert list(dataframe.columns) == FEATURE_COLUMNS
    assert len(dataframe) == len(SAMPLE_RECORDS)


# Test readable file size formatting.
def test_file_size_formatting():
    assert format_file_size(500) == "500 B"
    assert format_file_size(1024) == "1.0 KB"

    assert format_file_size(
        1024 * 1024
    ) == "1.00 MB"


# Additional file processing and reliability tests.


# Create Excel content from supplied worksheet rows.
def create_excel_content(rows):
    workbook = Workbook()
    worksheet = workbook.active

    for row in rows:
        worksheet.append(row)

    buffer = BytesIO()

    workbook.save(buffer)
    workbook.close()

    return buffer.getvalue()


# Test uppercase CSV file extensions.
def test_uppercase_csv_extension():
    dataframe = read_batch_file(
        "measurements.CSV",
        generate_csv_template(True),
    )

    assert len(dataframe) == len(SAMPLE_RECORDS)
    assert list(dataframe.columns) == FEATURE_COLUMNS


# Test uppercase Excel file extensions.
def test_uppercase_excel_extension():
    dataframe = read_batch_file(
        "measurements.XLSX",
        generate_excel_template(True),
    )

    assert len(dataframe) == len(SAMPLE_RECORDS)
    assert list(dataframe.columns) == FEATURE_COLUMNS


# Test support for Path filename objects.
def test_path_filename():
    dataframe = read_batch_file(
        Path("measurements.csv"),
        generate_csv_template(True),
    )

    assert len(dataframe) == len(SAMPLE_RECORDS)


# Test invalid filename values.
@pytest.mark.parametrize(
    "filename",
    [None, "", "   ", 123],
)
def test_invalid_filename(filename):
    with pytest.raises(
        ValueError,
        match="valid filename",
    ):
        read_batch_file(
            filename,
            generate_csv_template(),
        )


# Test rejection of nonbinary uploaded content.
def test_nonbinary_file_content():
    with pytest.raises(
        ValueError,
        match="binary data",
    ):
        read_batch_file(
            "measurements.csv",
            "Pregnancies,Glucose",
        )


# Test acceptance of bytearray content.
def test_bytearray_file_content():
    content = bytearray(
        generate_csv_template(True)
    )

    dataframe = read_batch_file(
        "measurements.csv",
        content,
    )

    assert len(dataframe) == len(SAMPLE_RECORDS)


# Test CSV files encoded with UTF-16 byte order marks.
@pytest.mark.parametrize(
    "encoding,bom",
    [
        ("utf-16-le", b"\xff\xfe"),
        ("utf-16-be", b"\xfe\xff"),
    ],
)
def test_utf16_csv_encoding(encoding, bom):
    text = create_template_dataframe(
        True
    ).to_csv(index=False)

    content = bom + text.encode(encoding)

    dataframe = read_batch_file(
        "utf16.csv",
        content,
    )

    validation = validate_batch_input(dataframe)

    assert list(dataframe.columns) == FEATURE_COLUMNS
    assert validation.valid_rows == len(SAMPLE_RECORDS)
    assert validation.invalid_rows == 0


# Test rejection of whitespace-only CSV files.
def test_whitespace_only_csv():
    with pytest.raises(
        ValueError,
        match="column headers",
    ):
        read_batch_file(
            "whitespace.csv",
            b"   \n\t\n",
        )


# Test rejection of invalid null characters.
def test_csv_null_characters():
    content = b"Glucose,Age\n145,\x0035\n"

    with pytest.raises(
        ValueError,
        match="null characters",
    ):
        read_batch_file(
            "null_character.csv",
            content,
        )


# Test rejection of malformed CSV quoting.
def test_malformed_csv_quotes():
    content = b'Glucose,Age\n"145,35\n'

    with pytest.raises(
        ValueError,
        match="Invalid CSV structure",
    ):
        read_batch_file(
            "malformed.csv",
            content,
        )


# Test preservation of quoted values containing commas.
def test_csv_quoted_values():
    content = (
        b'Glucose,Notes\n'
        b'145,"Follow-up, required"\n'
    )

    dataframe = read_batch_file(
        "quoted.csv",
        content,
    )

    assert dataframe.iloc[0]["Glucose"] == "145"

    assert dataframe.iloc[0]["Notes"] == (
        "Follow-up, required"
    )


# Test the exact maximum CSV record count.
def test_exact_csv_row_limit():
    headers = ",".join(FEATURE_COLUMNS)

    values = ",".join(
        map(str, SAMPLE_RECORDS[0])
    )

    content = (
        headers
        + "\n"
        + (values + "\n") * MAX_BATCH_ROWS
    ).encode("utf-8")

    dataframe = read_batch_file(
        "maximum_rows.csv",
        content,
    )

    assert len(dataframe) == MAX_BATCH_ROWS


# Test the exact maximum number of columns.
def test_exact_column_limit():
    headers = [
        f"Column{i}"
        for i in range(MAX_BATCH_COLUMNS)
    ]

    content = (
        ",".join(headers) + "\n"
    ).encode("utf-8")

    dataframe = read_batch_file(
        "maximum_columns.csv",
        content,
    )

    assert len(dataframe.columns) == MAX_BATCH_COLUMNS
    assert list(dataframe.columns) == headers


# Test acceptance at the exact file size limit.
def test_exact_file_size_limit():
    content = b"x" * MAX_FILE_SIZE_BYTES

    extension = validate_uploaded_file(
        "maximum_size.csv",
        content,
    )

    assert extension == ".csv"


# Test rejection of negative file sizes.
def test_negative_file_size():
    with pytest.raises(
        ValueError,
        match="cannot be negative",
    ):
        format_file_size(-1)


# Test rejection of empty Excel archives.
def test_empty_excel_archive():
    buffer = BytesIO()

    with ZipFile(buffer, "w"):
        pass

    with pytest.raises(
        ValueError,
        match="archive is empty",
    ):
        validate_excel_archive(
            buffer.getvalue()
        )


# Test rejection of ZIP files without workbook metadata.
def test_excel_missing_archive_entries():
    buffer = BytesIO()

    with ZipFile(buffer, "w") as archive:
        archive.writestr(
            "example.txt",
            "Not an Excel workbook",
        )

    with pytest.raises(
        ValueError,
        match="Unable to read",
    ):
        validate_excel_archive(
            buffer.getvalue()
        )


# Test detection of duplicate archive entries.
def test_excel_duplicate_archive_entries():
    buffer = BytesIO()

    with ZipFile(buffer, "w") as archive:
        archive.writestr(
            "example.xml",
            "<first/>",
        )

        with pytest.warns(
            UserWarning,
            match="Duplicate name",
        ):
            archive.writestr(
                "example.xml",
                "<second/>",
            )

    with pytest.raises(
        ValueError,
        match="duplicate files",
    ):
        validate_excel_archive(
            buffer.getvalue()
        )


# Test the maximum number of Excel archive entries.
def test_excel_archive_entry_limit():
    buffer = BytesIO()

    with ZipFile(buffer, "w") as archive:
        for index in range(
            MAX_EXCEL_ARCHIVE_ENTRIES + 1
        ):
            archive.writestr(
                f"entry_{index}.xml",
                "",
            )

    with pytest.raises(
        ValueError,
        match="too many files",
    ):
        validate_excel_archive(
            buffer.getvalue()
        )


# Test Excel values outside the defined header columns.
def test_excel_extra_record_values():
    content = create_excel_content([
        FEATURE_COLUMNS,
        [*SAMPLE_RECORDS[0], 999],
    ])

    with pytest.raises(
        ValueError,
        match="outside the defined header columns",
    ):
        read_batch_file(
            "extra_values.xlsx",
            content,
        )


# Test understated Excel worksheet dimensions.
def test_incorrect_excel_dimensions():
    original = generate_excel_template(True)

    buffer = BytesIO()

    with ZipFile(
        BytesIO(original),
        "r",
    ) as source:
        with ZipFile(buffer, "w") as target:
            for entry in source.infolist():
                content = source.read(entry.filename)

                if entry.filename == (
                    "xl/worksheets/sheet1.xml"
                ):
                    content = re.sub(
                        rb'<dimension ref="[^"]+"',
                        b'<dimension ref="A1:A1"',
                        content,
                        count=1,
                    )

                target.writestr(
                    entry,
                    content,
                )

    dataframe = read_batch_file(
        "incorrect_dimensions.xlsx",
        buffer.getvalue(),
    )

    assert len(dataframe) == len(SAMPLE_RECORDS)
    assert list(dataframe.columns) == FEATURE_COLUMNS

    validation = validate_batch_input(dataframe)

    assert validation.valid_rows == len(SAMPLE_RECORDS)


# Test Excel template formatting and worksheet settings.
def test_excel_template_formatting():
    workbook = load_workbook(
        BytesIO(generate_excel_template(True))
    )

    try:
        worksheet = workbook["Measurements"]

        assert worksheet.freeze_panes == "A2"
        assert worksheet.row_dimensions[1].height == 28

        for cell in worksheet[1]:
            assert cell.font.bold
            assert cell.fill.fill_type == "solid"

            assert cell.fill.fgColor.rgb.endswith(
                "0F766E"
            )

            assert cell.alignment.horizontal == "center"

            assert worksheet.column_dimensions[
                cell.column_letter
            ].width >= 16

    finally:
        workbook.close()


# Test direct DataFrame construction beyond the row limit.
def test_build_dataframe_row_limit():
    records = [
        SAMPLE_RECORDS[0]
    ] * (MAX_BATCH_ROWS + 1)

    with pytest.raises(
        ValueError,
        match="maximum",
    ):
        build_dataframe(
            FEATURE_COLUMNS,
            records,
        )