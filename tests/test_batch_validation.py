import numpy as np
import pandas as pd
import pytest

from components.batch_validation import (
    MAX_BATCH_ROWS,
    validate_batch_input,
    prepare_batch_dataframe,
)

from components.validation import FEATURE_COLUMNS


# Create a valid measurement record for testing.
@pytest.fixture
def valid_record():
    return {
        "Pregnancies": 2,
        "Glucose": 145,
        "BloodPressure": 78,
        "SkinThickness": 25,
        "Insulin": 110,
        "BMI": 29.5,
        "DiabetesPedigreeFunction": 0.45,
        "Age": 35,
    }


# Test a completely valid batch.
def test_valid_batch(valid_record):
    dataframe = pd.DataFrame([valid_record])

    result = validate_batch_input(dataframe)

    assert result.is_file_valid
    assert result.can_predict
    assert result.total_rows == 1
    assert result.valid_rows == 1
    assert result.invalid_rows == 0
    assert result.clean_rows == 1
    assert result.success_rate == 100


# Test a missing required column.
def test_missing_column(valid_record):
    record = valid_record.copy()
    record.pop("Glucose")

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert not result.is_file_valid
    assert not result.can_predict
    assert "Glucose" in result.missing_columns


# Test an empty dataset.
def test_empty_dataset():
    dataframe = pd.DataFrame(
        columns=FEATURE_COLUMNS
    )

    result = validate_batch_input(dataframe)

    assert not result.is_file_valid
    assert not result.can_predict


# Test a missing measurement.
def test_missing_measurement(valid_record):
    record = {
        **valid_record,
        "Glucose": None,
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.invalid_rows == 1
    assert result.valid_rows == 0
    assert result.errors.iloc[0]["Field"] == "Glucose"
    assert result.errors.iloc[0]["File Row"] == 2


# Test an invalid numeric measurement.
def test_invalid_numeric_value(valid_record):
    record = {
        **valid_record,
        "Glucose": "abc",
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.invalid_rows == 1
    assert result.errors.iloc[0]["Field"] == "Glucose"


# Test a negative measurement.
def test_negative_measurement(valid_record):
    record = {
        **valid_record,
        "BMI": -25,
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.invalid_rows == 1
    assert result.errors.iloc[0]["Field"] == "BMI"


# Test a fractional integer measurement.
def test_invalid_integer(valid_record):
    record = {
        **valid_record,
        "Age": 25.5,
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.invalid_rows == 1
    assert result.errors.iloc[0]["Field"] == "Age"


# Test multiple errors in a single record.
def test_multiple_errors_in_one_row(valid_record):
    record = {
        **valid_record,
        "Glucose": None,
        "BMI": -20,
        "Age": "abc",
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.invalid_rows == 1
    assert len(result.errors) == 3

    assert set(result.errors["Field"]) == {
        "Glucose",
        "BMI",
        "Age",
    }


# Test an accepted record containing a warning.
def test_warning_record(valid_record):
    record = {
        **valid_record,
        "Glucose": 280,
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.valid_rows == 1
    assert result.invalid_rows == 0
    assert result.warning_rows == 1
    assert result.clean_rows == 0
    assert result.has_warnings
    assert result.can_predict


# Test a mixture of valid and invalid records.
def test_mixed_valid_and_invalid_rows(valid_record):
    dataframe = pd.DataFrame([
        valid_record,
        {**valid_record, "Glucose": None},
        {**valid_record, "Glucose": 280},
    ])

    result = validate_batch_input(dataframe)

    assert result.total_rows == 3
    assert result.valid_rows == 2
    assert result.invalid_rows == 1
    assert result.warning_rows == 1
    assert result.clean_rows == 1
    assert result.can_predict

    assert result.status == "partially_valid"


# Test preservation of original file row numbers.
def test_original_row_numbers(valid_record):
    dataframe = pd.DataFrame([
        valid_record,
        {**valid_record, "BMI": -10},
        {**valid_record, "Glucose": 100},
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_data["File Row"].tolist() == [2, 4]

    assert result.invalid_data[
        "File Row"
    ].tolist() == [3]


# Test handling of additional dataset columns.
def test_extra_columns(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Outcome": 1}
    ])

    result = validate_batch_input(dataframe)

    assert result.is_file_valid
    assert result.valid_rows == 1
    assert "Outcome" in result.extra_columns
    assert "Outcome" not in result.valid_data.columns


# Test normalization of measurement column names.
def test_column_normalization(valid_record):
    dataframe = pd.DataFrame([valid_record])

    dataframe.columns = [
        f" {column.lower()} "
        for column in dataframe.columns
    ]

    result = validate_batch_input(dataframe)

    assert result.is_file_valid
    assert result.valid_rows == 1

    assert list(result.valid_data.columns) == [
        "File Row",
        *FEATURE_COLUMNS,
    ]


# Test duplicate normalized column names.
def test_duplicate_columns(valid_record):
    dataframe = pd.DataFrame([valid_record])

    dataframe[" glucose "] = 150

    result = validate_batch_input(dataframe)

    assert not result.is_file_valid
    assert "Glucose" in result.duplicate_columns


# Test duplicate record warnings.
def test_duplicate_records(valid_record):
    dataframe = pd.DataFrame([
        valid_record,
        valid_record,
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 2
    assert result.invalid_rows == 0
    assert result.warning_rows == 1

    assert "Entire Record" in result.warnings[
        "Field"
    ].tolist()


# Test conversion of numeric strings.
def test_numeric_strings(valid_record):
    record = {
        feature: str(value)
        for feature, value in valid_record.items()
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.valid_rows == 1
    assert result.invalid_rows == 0


# Test infinite measurement rejection.
def test_infinite_measurement(valid_record):
    record = {
        **valid_record,
        "BMI": float("inf"),
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.invalid_rows == 1


# Test whitespace-only measurements.
def test_whitespace_measurement(valid_record):
    record = {
        **valid_record,
        "Glucose": "   ",
    }

    result = validate_batch_input(
        pd.DataFrame([record])
    )

    assert result.invalid_rows == 1

    assert result.errors.iloc[0][
        "Entered Value"
    ] == "(Empty)"


# Test the maximum permitted batch size.
def test_maximum_batch_size(valid_record):
    dataframe = pd.DataFrame(
        [valid_record] * (MAX_BATCH_ROWS + 1)
    )

    result = validate_batch_input(dataframe)

    assert not result.is_file_valid
    assert not result.can_predict


# Test preparation of accepted model inputs.
def test_prepare_batch_dataframe(valid_record):
    dataframe = pd.DataFrame([
        valid_record,
        {**valid_record, "Glucose": None},
    ])

    result = validate_batch_input(dataframe)

    prepared = prepare_batch_dataframe(result)

    assert len(prepared) == 1
    assert list(prepared.columns) == FEATURE_COLUMNS
    assert "File Row" not in prepared.columns


# Test preparation without accepted records.
def test_prepare_batch_without_valid_rows(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Glucose": None}
    ])

    result = validate_batch_input(dataframe)

    with pytest.raises(ValueError):
        prepare_batch_dataframe(result)


# Test automatic restoration of feature order.
def test_incorrect_column_order(valid_record):
    dataframe = pd.DataFrame([valid_record])

    dataframe = dataframe[
        list(reversed(FEATURE_COLUMNS))
    ]

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 1

    prepared = prepare_batch_dataframe(result)

    assert list(prepared.columns) == FEATURE_COLUMNS


# Additional validation and data quality tests.


# Test that validation does not modify the uploaded dataset.
def test_original_dataframe_unchanged(valid_record):
    dataframe = pd.DataFrame([
        valid_record,
        {**valid_record, "Glucose": None},
    ])

    original = dataframe.copy(deep=True)

    validate_batch_input(dataframe)

    pd.testing.assert_frame_equal(
        dataframe,
        original,
    )


# Test a dataset without any required columns.
def test_all_required_columns_missing():
    dataframe = pd.DataFrame({
        "Unknown": [100],
    })

    result = validate_batch_input(dataframe)

    assert not result.is_file_valid
    assert not result.can_predict

    assert set(result.missing_columns) == set(
        FEATURE_COLUMNS
    )


# Test exact duplicate column names.
def test_exact_duplicate_columns(valid_record):
    dataframe = pd.DataFrame([valid_record])

    dataframe = pd.concat(
        [dataframe, dataframe[["Glucose"]]],
        axis=1,
    )

    result = validate_batch_input(dataframe)

    assert not result.is_file_valid
    assert not result.can_predict
    assert "Glucose" in result.duplicate_columns


# Test a completely invalid batch.
def test_all_records_invalid(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Glucose": None},
        {**valid_record, "BMI": -10},
        {**valid_record, "Age": "invalid"},
    ])

    result = validate_batch_input(dataframe)

    assert result.total_rows == 3
    assert result.valid_rows == 0
    assert result.invalid_rows == 3
    assert result.success_rate == 0
    assert not result.can_predict


# Test NumPy missing values.
def test_nan_measurement(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "BMI": np.nan}
    ])

    result = validate_batch_input(dataframe)

    assert result.invalid_rows == 1
    assert result.valid_rows == 0
    assert "BMI" in result.errors["Field"].tolist()


# Test negative infinity rejection.
def test_negative_infinite_measurement(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Glucose": -np.inf}
    ])

    result = validate_batch_input(dataframe)

    assert result.invalid_rows == 1
    assert result.valid_rows == 0


# Test invalid zero placeholders in medical measurements.
@pytest.mark.parametrize(
    "feature",
    [
        "Glucose",
        "BloodPressure",
        "SkinThickness",
        "Insulin",
        "BMI",
    ],
)
def test_invalid_zero_measurements(valid_record, feature):
    dataframe = pd.DataFrame([
        {**valid_record, feature: 0}
    ])

    result = validate_batch_input(dataframe)

    assert result.invalid_rows == 1
    assert result.valid_rows == 0
    assert feature in result.errors["Field"].tolist()


# Test valid zero pregnancy counts.
def test_zero_pregnancies_accepted(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Pregnancies": 0}
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 1
    assert result.invalid_rows == 0

    assert result.valid_data.iloc[0][
        "Pregnancies"
    ] == 0


# Test the minimum supported age.
def test_minimum_age_boundary(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Age": 21}
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 1
    assert result.invalid_rows == 0


# Test rejection below the minimum supported age.
def test_age_below_minimum(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Age": 20}
    ])

    result = validate_batch_input(dataframe)

    assert result.invalid_rows == 1
    assert "Age" in result.errors["Field"].tolist()


# Test the maximum supported age.
def test_maximum_age_boundary(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Age": 120}
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 1
    assert result.invalid_rows == 0
    assert result.warning_rows == 1


# Test rejection above the maximum supported age.
def test_age_above_maximum(valid_record):
    dataframe = pd.DataFrame([
        {**valid_record, "Age": 121}
    ])

    result = validate_batch_input(dataframe)

    assert result.invalid_rows == 1
    assert "Age" in result.errors["Field"].tolist()


# Test decimal measurement preservation.
def test_decimal_measurement_preservation(valid_record):
    dataframe = pd.DataFrame([
        {
            **valid_record,
            "BMI": 28.75,
            "DiabetesPedigreeFunction": 0.625,
        }
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 1

    prepared = prepare_batch_dataframe(result)

    assert prepared.iloc[0]["BMI"] == pytest.approx(
        28.75
    )

    assert prepared.iloc[0][
        "DiabetesPedigreeFunction"
    ] == pytest.approx(0.625)


# Test multiple warnings within one accepted record.
def test_multiple_warnings_single_record(valid_record):
    dataframe = pd.DataFrame([
        {
            **valid_record,
            "Glucose": 280,
            "BMI": 55,
            "Age": 90,
        }
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 1
    assert result.invalid_rows == 0
    assert result.warning_rows == 1
    assert result.clean_rows == 0

    assert {
        "Glucose",
        "BMI",
        "Age",
    }.issubset(
        set(result.warnings["Field"])
    )


# Test duplicate detection after numeric conversion.
def test_duplicate_numeric_string_records(valid_record):
    string_record = {
        feature: str(value)
        for feature, value in valid_record.items()
    }

    dataframe = pd.DataFrame([
        valid_record,
        string_record,
    ])

    result = validate_batch_input(dataframe)

    assert result.valid_rows == 2
    assert result.invalid_rows == 0
    assert result.warning_rows == 1

    assert "Entire Record" in result.warnings[
        "Field"
    ].tolist()


# Test file row numbering with a custom dataframe index.
def test_custom_dataframe_index(valid_record):
    dataframe = pd.DataFrame(
        [
            valid_record,
            {**valid_record, "BMI": -10},
            {**valid_record, "Glucose": 120},
        ],
        index=[100, 200, 300],
    )

    result = validate_batch_input(dataframe)

    assert result.valid_data[
        "File Row"
    ].tolist() == [2, 4]

    assert result.invalid_data[
        "File Row"
    ].tolist() == [3]


# Test the consistency of validation summary counts.
def test_validation_summary_consistency(valid_record):
    dataframe = pd.DataFrame([
        valid_record,
        {**valid_record, "Glucose": 280},
        {**valid_record, "BMI": -10},
        {**valid_record, "Age": 45},
    ])

    result = validate_batch_input(dataframe)

    assert result.total_rows == (
        result.valid_rows + result.invalid_rows
    )

    assert result.valid_rows == (
        result.clean_rows + result.warning_rows
    )

    assert len(result.valid_data) == result.valid_rows
    assert len(result.invalid_data) == result.invalid_rows

    assert result.success_rate == pytest.approx(75)


# Test that prepared measurements are independent copies.
def test_prepared_dataframe_independence(valid_record):
    dataframe = pd.DataFrame([valid_record])

    result = validate_batch_input(dataframe)

    prepared = prepare_batch_dataframe(result)

    prepared.loc[
        prepared.index[0],
        "Glucose",
    ] = 200

    assert result.valid_data.iloc[0][
        "Glucose"
    ] == 145

    assert dataframe.iloc[0]["Glucose"] == 145