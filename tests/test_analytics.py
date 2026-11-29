import numpy as np
import pandas as pd
import pytest

from components.analytics import (
    FEATURE_COLUMNS,
    validate_analytics_data,
    calculate_percentage,
    clean_measurements,
    calculate_dashboard_statistics,
    calculate_feature_statistics,
    build_feature_summary,
    calculate_classwise_statistics,
    calculate_outlier_statistics,
    build_outlier_summary,
)


# Create a controlled dataset for analytical testing.
@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Pregnancies": [0, 1, 2, 3],
        "Glucose": [0, 100, 140, 180],
        "BloodPressure": [70, 0, 80, 90],
        "SkinThickness": [20, 25, 0, 35],
        "Insulin": [80, 100, 120, 0],
        "BMI": [20.0, 25.0, 30.0, 35.0],
        "DiabetesPedigreeFunction": [
            0.2, 0.4, 0.6, 0.8
        ],
        "Age": [25, 35, 45, 55],
        "Outcome": [0, 0, 1, 1],
    })


# Test dataset validation.
def test_valid_dataset(sample_data):
    result = validate_analytics_data(sample_data)
    assert result.shape == (4, 9)


def test_invalid_dataset_type():
    with pytest.raises(TypeError):
        validate_analytics_data([1, 2, 3])


def test_missing_column(sample_data):
    data = sample_data.drop(columns=["Glucose"])

    with pytest.raises(ValueError):
        validate_analytics_data(data)


def test_duplicate_columns(sample_data):
    data = pd.concat(
        [sample_data, sample_data[["Glucose"]]],
        axis=1,
    )

    with pytest.raises(ValueError):
        validate_analytics_data(data)


def test_invalid_outcome(sample_data):
    sample_data.loc[0, "Outcome"] = 2

    with pytest.raises(ValueError):
        validate_analytics_data(sample_data)


def test_missing_outcome(sample_data):
    sample_data.loc[0, "Outcome"] = np.nan

    with pytest.raises(ValueError):
        validate_analytics_data(sample_data)


def test_infinite_measurement(sample_data):
    sample_data.loc[0, "BMI"] = np.inf

    with pytest.raises(ValueError):
        validate_analytics_data(sample_data)


def test_non_numeric_measurement(sample_data):
    sample_data["Glucose"] = (
        sample_data["Glucose"].astype(object)
    )

    sample_data.loc[0, "Glucose"] = "invalid"

    with pytest.raises(ValueError):
        validate_analytics_data(sample_data)


# Test percentage calculations.
@pytest.mark.parametrize(
    "count,total,expected",
    [
        (1, 4, 25.0),
        (2, 4, 50.0),
        (4, 4, 100.0),
        (0, 4, 0.0),
        (0, 0, 0.0),
    ],
)
def test_calculate_percentage(count, total, expected):
    assert calculate_percentage(
        count, total
    ) == pytest.approx(expected)


# Test missing-value cleaning.
def test_invalid_zero_replacement(sample_data):
    cleaned = clean_measurements(sample_data)

    assert pd.isna(cleaned.loc[0, "Glucose"])
    assert pd.isna(cleaned.loc[1, "BloodPressure"])
    assert pd.isna(cleaned.loc[2, "SkinThickness"])
    assert pd.isna(cleaned.loc[3, "Insulin"])


def test_valid_zero_preserved(sample_data):
    cleaned = clean_measurements(sample_data)

    assert cleaned.loc[0, "Pregnancies"] == 0
    assert cleaned.loc[0, "Outcome"] == 0


def test_original_data_unchanged(sample_data):
    original = sample_data.copy(deep=True)

    clean_measurements(sample_data)

    pd.testing.assert_frame_equal(
        sample_data,
        original,
    )


# Test dashboard statistics.
def test_dashboard_record_counts(sample_data):
    stats = calculate_dashboard_statistics(sample_data)

    assert stats["total"] == 4
    assert stats["positive"] == 2
    assert stats["negative"] == 2


def test_dashboard_outcome_rates(sample_data):
    stats = calculate_dashboard_statistics(sample_data)

    assert stats["positive_rate"] == 50.0
    assert stats["negative_rate"] == 50.0


def test_dashboard_averages(sample_data):
    stats = calculate_dashboard_statistics(sample_data)

    assert stats["average_glucose"] == pytest.approx(140)
    assert stats["average_bmi"] == pytest.approx(27.5)
    assert stats["average_age"] == pytest.approx(40)


def test_dashboard_missing_values(sample_data):
    stats = calculate_dashboard_statistics(sample_data)

    assert stats["missing_counts"]["Glucose"] == 1
    assert stats["missing_counts"]["BMI"] == 0
    assert stats["total_missing"] == 4


def test_dashboard_record_completeness(sample_data):
    stats = calculate_dashboard_statistics(sample_data)

    assert stats["incomplete_records"] == 4
    assert stats["complete_records"] == 0


def test_dashboard_duplicate_records(sample_data):
    data = pd.concat(
        [sample_data, sample_data.iloc[[0]]],
        ignore_index=True,
    )

    stats = calculate_dashboard_statistics(data)

    assert stats["duplicate_records"] == 1


def test_dashboard_empty_dataset(sample_data):
    stats = calculate_dashboard_statistics(
        sample_data.iloc[0:0]
    )

    assert stats["total"] == 0
    assert stats["positive_rate"] == 0
    assert stats["negative_rate"] == 0
    assert stats["class_ratio"] is None


def test_dashboard_single_outcome(sample_data):
    sample_data["Outcome"] = 0

    stats = calculate_dashboard_statistics(sample_data)

    assert stats["negative"] == 4
    assert stats["positive"] == 0
    assert stats["class_ratio"] is None


# Test descriptive statistics.
def test_feature_statistics(sample_data):
    stats = calculate_feature_statistics(
        sample_data,
        "Glucose",
    )

    assert stats["total_records"] == 4
    assert stats["valid_records"] == 3
    assert stats["missing_records"] == 1
    assert stats["missing_rate"] == 25.0
    assert stats["mean"] == pytest.approx(140)
    assert stats["median"] == pytest.approx(140)
    assert stats["minimum"] == 100
    assert stats["maximum"] == 180


def test_feature_quartiles(sample_data):
    stats = calculate_feature_statistics(
        sample_data,
        "Glucose",
    )

    assert stats["q1"] == pytest.approx(120)
    assert stats["q3"] == pytest.approx(160)
    assert stats["iqr"] == pytest.approx(40)


def test_invalid_feature(sample_data):
    with pytest.raises(ValueError):
        calculate_feature_statistics(
            sample_data,
            "Unknown",
        )


def test_all_missing_feature(sample_data):
    sample_data["Glucose"] = 0

    stats = calculate_feature_statistics(
        sample_data,
        "Glucose",
    )

    assert stats["valid_records"] == 0
    assert stats["missing_records"] == 4
    assert stats["missing_rate"] == 100
    assert pd.isna(stats["mean"])


def test_feature_summary(sample_data):
    summary = build_feature_summary(sample_data)

    assert len(summary) == 8
    assert summary["Measurement"].tolist() == (
        FEATURE_COLUMNS
    )
    assert "IQR" in summary.columns
    assert "Missing Rate (%)" in summary.columns


# Test class-wise comparisons.
def test_classwise_statistics(sample_data):
    summary = calculate_classwise_statistics(
        sample_data,
        "Glucose",
    ).set_index("Outcome")

    assert summary.loc["Negative", "Total Records"] == 2
    assert summary.loc["Positive", "Total Records"] == 2
    assert summary.loc["Negative", "Valid Records"] == 1
    assert summary.loc["Negative", "Mean"] == 100
    assert summary.loc["Positive", "Mean"] == 160


def test_classwise_empty_group(sample_data):
    sample_data["Outcome"] = 0

    summary = calculate_classwise_statistics(
        sample_data,
        "BMI",
    ).set_index("Outcome")

    assert summary.loc["Positive", "Total Records"] == 0
    assert pd.isna(summary.loc["Positive", "Mean"])


def test_classwise_invalid_feature(sample_data):
    with pytest.raises(ValueError):
        calculate_classwise_statistics(
            sample_data,
            "Unknown",
        )


# Test IQR-based outlier detection.
def test_outlier_detection(sample_data):
    sample_data["Glucose"] = [100, 110, 120, 500]

    stats = calculate_outlier_statistics(
        sample_data,
        "Glucose",
    )

    assert stats["outlier_count"] == 1
    assert stats["outlier_rate"] == 25.0


def test_no_outliers(sample_data):
    sample_data["Glucose"] = [100, 110, 120, 130]

    stats = calculate_outlier_statistics(
        sample_data,
        "Glucose",
    )

    assert stats["outlier_count"] == 0
    assert stats["outlier_rate"] == 0


def test_constant_measurement(sample_data):
    sample_data["Glucose"] = 100

    stats = calculate_outlier_statistics(
        sample_data,
        "Glucose",
    )

    assert stats["iqr"] == 0
    assert stats["outlier_count"] == 0


def test_empty_outlier_analysis(sample_data):
    sample_data["Glucose"] = 0

    stats = calculate_outlier_statistics(
        sample_data,
        "Glucose",
    )

    assert stats["valid_records"] == 0
    assert stats["outlier_count"] == 0
    assert stats["outlier_rate"] == 0


def test_outlier_summary(sample_data):
    summary = build_outlier_summary(sample_data)

    assert len(summary) == 8
    assert summary["Measurement"].tolist() == (
        FEATURE_COLUMNS
    )
    assert "Outlier Count" in summary.columns
    assert "Outlier Rate (%)" in summary.columns


def test_outlier_invalid_feature(sample_data):
    with pytest.raises(ValueError):
        calculate_outlier_statistics(
            sample_data,
            "Unknown",
        )