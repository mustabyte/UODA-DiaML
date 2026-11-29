from dataclasses import dataclass

import numpy as np
import pandas as pd

from components.batch_validation import (
    BatchValidationResult,
    ROW_NUMBER_COLUMN,
    prepare_batch_dataframe,
)

from components.validation import FEATURE_COLUMNS
from ml.predict import load_prediction_model


# Store batch prediction results and metadata.
@dataclass
class BatchPredictionResult:
    results: pd.DataFrame
    total_uploaded: int
    total_processed: int
    total_excluded: int
    total_warnings: int
    positive_count: int
    negative_count: int
    average_probability: float
    threshold: float
    model_name: str

    @property
    def positive_rate(self):
        if self.total_processed == 0:
            return 0.0

        return (
            self.positive_count
            / self.total_processed
            * 100
        )

    @property
    def negative_rate(self):
        if self.total_processed == 0:
            return 0.0

        return (
            self.negative_count
            / self.total_processed
            * 100
        )

    def get_summary(self):
        return {
            "total_uploaded": self.total_uploaded,
            "total_processed": self.total_processed,
            "total_excluded": self.total_excluded,
            "total_warnings": self.total_warnings,
            "positive_count": self.positive_count,
            "negative_count": self.negative_count,
            "positive_rate": self.positive_rate,
            "negative_rate": self.negative_rate,
            "average_probability": (
                self.average_probability
            ),
            "threshold": self.threshold,
            "model_name": self.model_name,
        }


# Validate the original file row numbers.
def validate_file_row_numbers(row_numbers, total_rows):
    try:
        numeric_rows = pd.to_numeric(
            row_numbers,
            errors="raise",
        ).to_numpy(dtype=float)

    except (ValueError, TypeError, OverflowError) as error:
        raise ValueError(
            "Original file row numbers must be numeric."
        ) from error

    if not np.isfinite(numeric_rows).all():
        raise ValueError(
            "Original file row numbers must be finite."
        )

    if (numeric_rows != np.floor(numeric_rows)).any():
        raise ValueError(
            "Original file row numbers must be integers."
        )

    if (
        (numeric_rows < 2).any()
        or (numeric_rows > total_rows + 1).any()
    ):
        raise ValueError(
            "Original file row numbers are outside "
            "the uploaded dataset."
        )

    if len(np.unique(numeric_rows)) != len(numeric_rows):
        raise ValueError(
            "Duplicate file row numbers were detected."
        )

    return numeric_rows.astype(int)


# Validate batch record counts and metadata.
def validate_batch_metadata(validation_result):
    counts = {
        "total_rows": validation_result.total_rows,
        "valid_rows": validation_result.valid_rows,
        "invalid_rows": validation_result.invalid_rows,
        "warning_rows": validation_result.warning_rows,
    }

    for name, count in counts.items():
        if (
            isinstance(count, (bool, np.bool_))
            or not isinstance(count, (int, np.integer))
            or count < 0
        ):
            raise ValueError(
                f"Invalid batch record count: {name}."
            )

    if (
        validation_result.valid_rows
        + validation_result.invalid_rows
        != validation_result.total_rows
    ):
        raise ValueError(
            "The uploaded record counts are inconsistent."
        )

    if (
        validation_result.warning_rows
        > validation_result.valid_rows
    ):
        raise ValueError(
            "The warning record count exceeds "
            "the accepted record count."
        )


# Validate the supplied batch validation result.
def validate_batch_result(validation_result):
    if not isinstance(
        validation_result,
        BatchValidationResult,
    ):
        raise TypeError(
            "A BatchValidationResult object is required."
        )

    if not validation_result.is_file_valid:
        raise ValueError(
            "The uploaded dataset has structural errors."
        )

    if not validation_result.can_predict:
        raise ValueError(
            "No valid records are available for prediction."
        )

    if not isinstance(
        validation_result.valid_data,
        pd.DataFrame,
    ):
        raise ValueError(
            "The accepted dataset must be a DataFrame."
        )

    if validation_result.valid_data.empty:
        raise ValueError(
            "The accepted dataset is empty."
        )

    if validation_result.valid_data.columns.duplicated().any():
        raise ValueError(
            "Duplicate accepted dataset columns were detected."
        )

    if ROW_NUMBER_COLUMN not in (
        validation_result.valid_data.columns
    ):
        raise ValueError(
            "Original file row numbers are missing."
        )

    if (
        len(validation_result.valid_data)
        != validation_result.valid_rows
    ):
        raise ValueError(
            "The accepted record count is inconsistent."
        )

    validate_batch_metadata(validation_result)

    validate_file_row_numbers(
        validation_result.valid_data[ROW_NUMBER_COLUMN],
        validation_result.total_rows,
    )


# Validate the saved model configuration.
def validate_model_config(config):
    if not isinstance(config, dict):
        raise TypeError(
            "The model configuration must be a dictionary."
        )

    required_keys = {
        "feature_names",
        "threshold",
        "model_name",
    }

    missing_keys = required_keys - set(config)

    if missing_keys:
        raise ValueError(
            "Missing model configuration keys: "
            f"{sorted(missing_keys)}"
        )

    feature_names = config["feature_names"]

    if not isinstance(
        feature_names,
        (list, tuple, np.ndarray, pd.Index),
    ):
        raise ValueError(
            "Model feature names must be a sequence."
        )

    feature_names = list(feature_names)

    if not feature_names:
        raise ValueError(
            "The model feature list is empty."
        )

    if any(
        not isinstance(feature, str)
        or not feature.strip()
        for feature in feature_names
    ):
        raise ValueError(
            "The model contains invalid feature names."
        )

    if len(feature_names) != len(set(feature_names)):
        raise ValueError(
            "Duplicate model feature names were detected."
        )

    missing_features = (
        set(FEATURE_COLUMNS) - set(feature_names)
    )

    extra_features = (
        set(feature_names) - set(FEATURE_COLUMNS)
    )

    if missing_features or extra_features:
        raise ValueError(
            f"Missing features: {sorted(missing_features)}; "
            f"Unexpected features: {sorted(extra_features)}"
        )

    try:
        if isinstance(
            config["threshold"],
            (bool, np.bool_),
        ):
            raise ValueError

        threshold = float(config["threshold"])

    except (ValueError, TypeError, OverflowError) as error:
        raise ValueError(
            "The configured prediction threshold is invalid."
        ) from error

    if (
        not np.isfinite(threshold)
        or not 0 <= threshold <= 1
    ):
        raise ValueError(
            "The configured prediction threshold is invalid."
        )

    model_name = config["model_name"]

    if (
        not isinstance(model_name, str)
        or not model_name.strip()
    ):
        raise ValueError(
            "The configured model name is invalid."
        )

    return feature_names, threshold, model_name


# Verify that the model supports the configured features.
def validate_model_compatibility(model, feature_names):
    if not callable(
        getattr(model, "predict_proba", None)
    ):
        raise ValueError(
            "The trained model does not support "
            "probability predictions."
        )

    if not hasattr(model, "classes_"):
        raise ValueError(
            "The trained model does not contain class labels."
        )

    expected_feature_count = getattr(
        model,
        "n_features_in_",
        None,
    )

    if (
        expected_feature_count is not None
        and expected_feature_count != len(feature_names)
    ):
        raise ValueError(
            "The model feature count does not match "
            "the saved configuration."
        )

    trained_feature_names = getattr(
        model,
        "feature_names_in_",
        None,
    )

    if trained_feature_names is not None:
        if list(trained_feature_names) != feature_names:
            raise ValueError(
                "The model feature order does not match "
                "the saved configuration."
            )


# Prepare accepted measurements for model inference.
def prepare_batch_input(validation_result, feature_names):
    dataframe = prepare_batch_dataframe(
        validation_result
    )

    if not isinstance(dataframe, pd.DataFrame):
        raise ValueError(
            "The prepared batch must be a DataFrame."
        )

    if dataframe.empty:
        raise ValueError(
            "The prepared batch is empty."
        )

    if dataframe.columns.duplicated().any():
        raise ValueError(
            "Duplicate measurement columns were detected."
        )

    if len(dataframe) != validation_result.valid_rows:
        raise ValueError(
            "The prepared record count is inconsistent."
        )

    missing_features = (
        set(feature_names) - set(dataframe.columns)
    )

    extra_features = (
        set(dataframe.columns) - set(feature_names)
    )

    if missing_features or extra_features:
        raise ValueError(
            f"Missing features: {sorted(missing_features)}; "
            f"Unexpected features: {sorted(extra_features)}"
        )

    dataframe = dataframe.loc[
        :, feature_names
    ].copy()

    try:
        dataframe = dataframe.apply(
            pd.to_numeric,
            errors="raise",
        )

        if np.iscomplexobj(dataframe.to_numpy()):
            raise ValueError(
                "Complex measurements are not supported."
            )

        values = dataframe.to_numpy(dtype=float)

    except (ValueError, TypeError, OverflowError) as error:
        raise ValueError(
            "All measurements must be numeric."
        ) from error

    if not np.isfinite(values).all():
        raise ValueError(
            "All measurements must be finite numbers."
        )

    if (values < 0).any():
        raise ValueError(
            "Measurements cannot be negative."
        )

    return dataframe


# Locate the configured positive class.
def get_positive_class_index(model, config):
    positive_class = config.get(
        "positive_class",
        1,
    )

    if not hasattr(model, "classes_"):
        raise ValueError(
            "The trained model does not contain class labels."
        )

    classes = np.asarray(model.classes_)

    if classes.ndim != 1 or len(classes) != 2:
        raise ValueError(
            "The trained model must contain two classes."
        )

    if len(np.unique(classes)) != len(classes):
        raise ValueError(
            "Duplicate model class labels were detected."
        )

    matching_indices = np.flatnonzero(
        classes == positive_class
    )

    if len(matching_indices) != 1:
        raise ValueError(
            "The configured positive class was not "
            "found in the trained model."
        )

    return int(matching_indices[0])


# Validate model prediction probabilities.
def validate_probabilities(
    probabilities,
    expected_count,
):
    try:
        if np.iscomplexobj(probabilities):
            raise ValueError

        probabilities = np.asarray(
            probabilities,
            dtype=float,
        )

    except (ValueError, TypeError, OverflowError) as error:
        raise ValueError(
            "The model returned non-numeric probabilities."
        ) from error

    if probabilities.ndim != 1:
        raise ValueError(
            "The model returned an invalid probability shape."
        )

    if len(probabilities) != expected_count:
        raise ValueError(
            "The number of probabilities does not "
            "match the accepted record count."
        )

    if not np.isfinite(probabilities).all():
        raise ValueError(
            "The model returned non-finite probabilities."
        )

    if (
        (probabilities < 0).any()
        or (probabilities > 1).any()
    ):
        raise ValueError(
            "Prediction probabilities must be "
            "between zero and one."
        )

    return probabilities


# Validate the complete model probability matrix.
def validate_probability_matrix(
    probability_matrix,
    expected_count,
    expected_classes,
):
    try:
        if np.iscomplexobj(probability_matrix):
            raise ValueError

        probability_matrix = np.asarray(
            probability_matrix,
            dtype=float,
        )

    except (ValueError, TypeError, OverflowError) as error:
        raise ValueError(
            "The model returned a non-numeric "
            "probability matrix."
        ) from error

    if (
        probability_matrix.ndim != 2
        or probability_matrix.shape[0] != expected_count
        or probability_matrix.shape[1] != expected_classes
    ):
        raise ValueError(
            "The model returned an invalid "
            "probability matrix."
        )

    if not np.isfinite(probability_matrix).all():
        raise ValueError(
            "The model returned non-finite probabilities."
        )

    if (
        (probability_matrix < 0).any()
        or (probability_matrix > 1).any()
    ):
        raise ValueError(
            "Prediction probabilities must be "
            "between zero and one."
        )

    row_sums = probability_matrix.sum(axis=1)

    if not np.allclose(
        row_sums,
        1.0,
        rtol=0,
        atol=1e-6,
    ):
        raise ValueError(
            "Class probabilities must sum to one "
            "for every record."
        )

    return probability_matrix


# Resolve the trained model and matching configuration.
def resolve_prediction_model(model, config):
    if model is None and config is None:
        return load_prediction_model()

    if model is None or config is None:
        raise ValueError(
            "The model and configuration must "
            "be supplied together."
        )

    return model, config


# Run model inference with consistent error handling.
def generate_batch_probabilities(
    model,
    input_df,
    config,
):
    positive_index = get_positive_class_index(
        model,
        config,
    )

    try:
        probability_matrix = model.predict_proba(
            input_df
        )

    except Exception as error:
        raise ValueError(
            "The trained model was unable to "
            "generate batch predictions."
        ) from error

    probability_matrix = validate_probability_matrix(
        probability_matrix,
        expected_count=len(input_df),
        expected_classes=len(model.classes_),
    )

    probabilities = probability_matrix[
        :, positive_index
    ]

    return validate_probabilities(
        probabilities,
        len(input_df),
    )


# Build prediction records while preserving file row numbers.
def build_prediction_results(
    input_df,
    row_numbers,
    probabilities,
    threshold,
    model_name,
):
    predictions = (
        probabilities >= threshold
    ).astype(int)

    classifications = np.where(
        predictions == 1,
        "Positive",
        "Negative",
    )

    results = input_df.reset_index(
        drop=True
    ).copy()

    results.insert(
        0,
        ROW_NUMBER_COLUMN,
        row_numbers,
    )

    results["Prediction"] = predictions

    results["Classification"] = classifications

    results["Probability"] = probabilities

    results["Probability (%)"] = np.round(
        probabilities * 100,
        2,
    )

    results["Threshold"] = threshold

    results["Model"] = model_name

    return results


# Generate predictions for all accepted records.
def predict_batch(
    validation_result,
    model=None,
    config=None,
):
    validate_batch_result(validation_result)

    model, config = resolve_prediction_model(
        model,
        config,
    )

    feature_names, threshold, model_name = (
        validate_model_config(config)
    )

    validate_model_compatibility(
        model,
        feature_names,
    )

    input_df = prepare_batch_input(
        validation_result,
        feature_names,
    )

    probabilities = generate_batch_probabilities(
        model,
        input_df,
        config,
    )

    row_numbers = validate_file_row_numbers(
        validation_result.valid_data[ROW_NUMBER_COLUMN],
        validation_result.total_rows,
    )

    results = build_prediction_results(
        input_df=input_df,
        row_numbers=row_numbers,
        probabilities=probabilities,
        threshold=threshold,
        model_name=model_name,
    )

    positive_count = int(
        (results["Prediction"] == 1).sum()
    )

    negative_count = int(
        (results["Prediction"] == 0).sum()
    )

    return BatchPredictionResult(
        results=results,
        total_uploaded=validation_result.total_rows,
        total_processed=len(results),
        total_excluded=validation_result.invalid_rows,
        total_warnings=validation_result.warning_rows,
        positive_count=positive_count,
        negative_count=negative_count,
        average_probability=float(
            probabilities.mean()
        ),
        threshold=threshold,
        model_name=model_name,
    )