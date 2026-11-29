import numpy as np
import pandas as pd


FEATURE_COLUMNS = [
    "Pregnancies",
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
    "DiabetesPedigreeFunction",
    "Age",
]

REQUIRED_COLUMNS = FEATURE_COLUMNS + ["Outcome"]

MISSING_ZERO_FEATURES = [
    "Glucose",
    "BloodPressure",
    "SkinThickness",
    "Insulin",
    "BMI",
]


# Validate the structure of an analytical dataset.
def validate_analytics_data(dataframe):
    if not isinstance(dataframe, pd.DataFrame):
        raise TypeError("Expected a pandas DataFrame.")

    if dataframe.columns.duplicated().any():
        raise ValueError("Duplicate column names are not allowed.")

    missing = [
        column
        for column in REQUIRED_COLUMNS
        if column not in dataframe.columns
    ]

    if missing:
        raise ValueError(
            f"Missing required columns: {', '.join(missing)}"
        )

    validated = dataframe[REQUIRED_COLUMNS].copy()

    for column in REQUIRED_COLUMNS:
        validated[column] = pd.to_numeric(
            validated[column],
            errors="raise",
        )

    if np.isinf(
        validated.to_numpy(dtype=float, na_value=np.nan)
    ).any():
        raise ValueError("Infinite values are not allowed.")

    if not validated["Outcome"].isin([0, 1]).all():
        raise ValueError("Outcome must contain only 0 and 1.")

    return validated


# Calculate percentages without division-by-zero errors.
def calculate_percentage(count, total):
    return float(count / total * 100) if total else 0.0


# Replace invalid zero placeholders without modifying the source.
def clean_measurements(dataframe):
    cleaned = dataframe.copy()

    for feature in MISSING_ZERO_FEATURES:
        if feature in cleaned.columns:
            cleaned[feature] = cleaned[feature].replace(
                0,
                np.nan,
            )

    return cleaned


# Calculate dataset-level statistics and record completeness.
def calculate_dashboard_statistics(dataframe):
    validated = validate_analytics_data(dataframe)
    cleaned = clean_measurements(validated)

    total = len(validated)

    positive = int(
        (validated["Outcome"] == 1).sum()
    )

    negative = int(
        (validated["Outcome"] == 0).sum()
    )

    missing_counts = {
        feature: int(cleaned[feature].isna().sum())
        for feature in MISSING_ZERO_FEATURES
    }

    incomplete_records = int(
        cleaned[MISSING_ZERO_FEATURES]
        .isna()
        .any(axis=1)
        .sum()
    )

    return {
        "total": total,
        "positive": positive,
        "negative": negative,
        "positive_rate": calculate_percentage(
            positive, total
        ),
        "negative_rate": calculate_percentage(
            negative, total
        ),
        "average_glucose": cleaned["Glucose"].mean(),
        "average_bmi": cleaned["BMI"].mean(),
        "average_age": cleaned["Age"].mean(),
        "missing_counts": missing_counts,
        "total_missing": sum(missing_counts.values()),
        "incomplete_records": incomplete_records,
        "complete_records": total - incomplete_records,
        "class_ratio": (
            negative / positive
            if positive > 0
            else None
        ),
        "duplicate_records": int(
            validated.duplicated().sum()
        ),
    }


# Calculate descriptive statistics for one measurement.
def calculate_feature_statistics(dataframe, feature):
    if feature not in FEATURE_COLUMNS:
        raise ValueError(
            f"Unsupported measurement: {feature}"
        )

    validated = validate_analytics_data(dataframe)
    cleaned = clean_measurements(validated)

    values = cleaned[feature].dropna()

    total = len(cleaned)
    valid_count = len(values)
    missing_count = total - valid_count

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    return {
        "feature": feature,
        "total_records": total,
        "valid_records": valid_count,
        "missing_records": missing_count,
        "missing_rate": calculate_percentage(
            missing_count, total
        ),
        "mean": values.mean(),
        "median": values.median(),
        "std": values.std(),
        "minimum": values.min(),
        "maximum": values.max(),
        "q1": q1,
        "q3": q3,
        "iqr": iqr,
    }


# Build a descriptive summary of all input measurements.
def build_feature_summary(dataframe):
    records = []

    for feature in FEATURE_COLUMNS:
        statistics = calculate_feature_statistics(
            dataframe,
            feature,
        )

        records.append({
            "Measurement": feature,
            "Valid Records": statistics["valid_records"],
            "Missing Records": statistics["missing_records"],
            "Missing Rate (%)": statistics["missing_rate"],
            "Mean": statistics["mean"],
            "Median": statistics["median"],
            "Std. Deviation": statistics["std"],
            "Minimum": statistics["minimum"],
            "Q1": statistics["q1"],
            "Q3": statistics["q3"],
            "Maximum": statistics["maximum"],
            "IQR": statistics["iqr"],
        })

    return pd.DataFrame(records)


# Compare measurement statistics across outcome classes.
def calculate_classwise_statistics(dataframe, feature):
    if feature not in FEATURE_COLUMNS:
        raise ValueError(
            f"Unsupported measurement: {feature}"
        )

    validated = validate_analytics_data(dataframe)
    cleaned = clean_measurements(validated)

    records = []

    for outcome, label in [
        (0, "Negative"),
        (1, "Positive"),
    ]:
        group = cleaned.loc[
            cleaned["Outcome"] == outcome,
            feature,
        ]

        values = group.dropna()

        records.append({
            "Outcome": label,
            "Total Records": len(group),
            "Valid Records": len(values),
            "Missing Records": int(group.isna().sum()),
            "Mean": values.mean(),
            "Median": values.median(),
            "Std. Deviation": values.std(),
            "Minimum": values.min(),
            "Maximum": values.max(),
        })

    return pd.DataFrame(records)


# Identify potential outliers using the IQR method.
def calculate_outlier_statistics(dataframe, feature):
    if feature not in FEATURE_COLUMNS:
        raise ValueError(
            f"Unsupported measurement: {feature}"
        )

    validated = validate_analytics_data(dataframe)
    cleaned = clean_measurements(validated)

    values = cleaned[feature].dropna()

    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1

    lower_bound = q1 - 1.5 * iqr
    upper_bound = q3 + 1.5 * iqr

    outliers = values[
        (values < lower_bound)
        | (values > upper_bound)
    ]

    return {
        "feature": feature,
        "valid_records": len(values),
        "q1": q1,
        "q3": q3,
        "iqr": iqr,
        "lower_bound": lower_bound,
        "upper_bound": upper_bound,
        "outlier_count": len(outliers),
        "outlier_rate": calculate_percentage(
            len(outliers),
            len(values),
        ),
    }


# Build an outlier summary for all input measurements.
def build_outlier_summary(dataframe):
    records = []

    for feature in FEATURE_COLUMNS:
        statistics = calculate_outlier_statistics(
            dataframe,
            feature,
        )

        records.append({
            "Measurement": feature,
            "Valid Records": statistics["valid_records"],
            "Q1": statistics["q1"],
            "Q3": statistics["q3"],
            "IQR": statistics["iqr"],
            "Lower Bound": statistics["lower_bound"],
            "Upper Bound": statistics["upper_bound"],
            "Outlier Count": statistics["outlier_count"],
            "Outlier Rate (%)": statistics["outlier_rate"],
        })

    return pd.DataFrame(records)