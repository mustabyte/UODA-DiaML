import numpy as np
import pandas as pd
import pytest

from components.validation import FEATURE_COLUMNS
from components.batch_validation import validate_batch_input

from ml.predict import (
    load_prediction_model,
    predict_diabetes,
)

from ml.batch_predict import (
    BatchPredictionResult,
    predict_batch,
)


# Load the trained model once for the test module.
@pytest.fixture(scope="module")
def trained_model():
    return load_prediction_model()


# Create a positive prediction sample.
@pytest.fixture
def positive_record():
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


# Create a negative prediction sample.
@pytest.fixture
def negative_record():
    return {
        "Pregnancies": 1,
        "Glucose": 95,
        "BloodPressure": 70,
        "SkinThickness": 20,
        "Insulin": 80,
        "BMI": 23.5,
        "DiabetesPedigreeFunction": 0.25,
        "Age": 25,
    }


# Create a validated batch containing two records.
@pytest.fixture
def valid_batch(
    positive_record,
    negative_record,
):
    dataframe = pd.DataFrame([
        positive_record,
        negative_record,
    ])

    return validate_batch_input(dataframe)


# Provide a controlled model for inference testing.
class ControlledBatchModel:
    def __init__(
        self,
        probabilities=None,
        classes=(0, 1),
    ):
        self.classes_ = np.asarray(classes)

        self.probabilities = (
            probabilities
            if probabilities is not None
            else [
                [0.30, 0.70],
                [0.80, 0.20],
            ]
        )

    def predict_proba(self, dataframe):
        return np.asarray(self.probabilities)


# Provide a valid configuration for controlled model tests.
@pytest.fixture
def mock_config():
    return {
        "feature_names": list(FEATURE_COLUMNS),
        "threshold": 0.40,
        "positive_class": 1,
        "model_name": "Test Model",
    }


# Test the batch prediction result type.
def test_batch_result_type(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    assert isinstance(
        result,
        BatchPredictionResult,
    )


# Test the number of processed predictions.
def test_batch_prediction_count(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    assert result.total_processed == 2
    assert len(result.results) == 2


# Test the complete prediction result structure.
def test_batch_prediction_columns(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    expected_columns = [
        "File Row",
        *FEATURE_COLUMNS,
        "Prediction",
        "Classification",
        "Probability",
        "Probability (%)",
        "Threshold",
        "Model",
    ]

    assert (
        list(result.results.columns)
        == expected_columns
    )


# Test the valid probability range.
def test_probability_range(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    assert result.results[
        "Probability"
    ].between(0, 1).all()


# Test classification using the configured threshold.
def test_classification_threshold(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    expected = (
        result.results["Probability"]
        >= config["threshold"]
    ).astype(int)

    assert (
        result.results["Prediction"] == expected
    ).all()


# Test the generated classification labels.
def test_classification_labels(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    expected = np.where(
        result.results["Prediction"] == 1,
        "Positive",
        "Negative",
    )

    assert np.array_equal(
        result.results["Classification"],
        expected,
    )


# Test positive and negative prediction counts.
def test_positive_negative_counts(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    assert (
        result.positive_count
        + result.negative_count
        == result.total_processed
    )


# Test classification percentage consistency.
def test_classification_rates(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    assert (
        result.positive_rate
        + result.negative_rate
    ) == pytest.approx(100)


# Test the average prediction probability.
def test_average_probability(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    assert (
        result.average_probability
        == pytest.approx(
            result.results["Probability"].mean()
        )
    )


# Test the returned model metadata.
def test_model_metadata(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    assert (
        result.model_name
        == config["model_name"]
    )

    assert (
        result.threshold
        == config["threshold"]
    )


# Test consistency between individual and batch predictions.
def test_individual_batch_consistency(
    positive_record,
    negative_record,
    trained_model,
):
    model, config = trained_model

    records = [
        positive_record,
        negative_record,
    ]

    validation = validate_batch_input(
        pd.DataFrame(records)
    )

    batch_result = predict_batch(
        validation,
        model,
        config,
    )

    for index, record in enumerate(records):
        individual = predict_diabetes(
            record,
            model,
            config,
        )

        batch_row = batch_result.results.iloc[
            index
        ]

        assert (
            batch_row["Prediction"]
            == individual["prediction"]
        )

        assert round(
            float(batch_row["Probability"]),
            4,
        ) == individual["probability"]


# Test exclusion of invalid records.
def test_invalid_records_excluded(
    positive_record,
    negative_record,
    trained_model,
):
    model, config = trained_model

    invalid_record = {
        **positive_record,
        "Glucose": None,
    }

    dataframe = pd.DataFrame([
        positive_record,
        invalid_record,
        negative_record,
    ])

    validation = validate_batch_input(dataframe)

    result = predict_batch(
        validation,
        model,
        config,
    )

    assert result.total_uploaded == 3
    assert result.total_processed == 2
    assert result.total_excluded == 1


# Test preservation of original file row numbers.
def test_original_file_rows_preserved(
    positive_record,
    negative_record,
    trained_model,
):
    model, config = trained_model

    invalid_record = {
        **positive_record,
        "BMI": -20,
    }

    validation = validate_batch_input(
        pd.DataFrame([
            positive_record,
            invalid_record,
            negative_record,
        ])
    )

    result = predict_batch(
        validation,
        model,
        config,
    )

    assert result.results[
        "File Row"
    ].tolist() == [2, 4]


# Test processing of accepted warning records.
def test_warning_records_processed(
    positive_record,
    trained_model,
):
    model, config = trained_model

    warning_record = {
        **positive_record,
        "Glucose": 280,
    }

    validation = validate_batch_input(
        pd.DataFrame([warning_record])
    )

    result = predict_batch(
        validation,
        model,
        config,
    )

    assert result.total_processed == 1
    assert result.total_warnings == 1
    assert result.total_excluded == 0


# Test processing of duplicate accepted records.
def test_duplicate_records_processed(
    positive_record,
    trained_model,
):
    model, config = trained_model

    validation = validate_batch_input(
        pd.DataFrame([
            positive_record,
            positive_record,
        ])
    )

    result = predict_batch(
        validation,
        model,
        config,
    )

    assert result.total_processed == 2
    assert result.total_warnings == 1

    assert result.results[
        "File Row"
    ].tolist() == [2, 3]

    assert (
        result.results.iloc[0]["Probability"]
        == pytest.approx(
            result.results.iloc[1]["Probability"]
        )
    )


# Test prediction for a single accepted record.
def test_single_record_batch(
    positive_record,
    trained_model,
):
    model, config = trained_model

    validation = validate_batch_input(
        pd.DataFrame([positive_record])
    )

    result = predict_batch(
        validation,
        model,
        config,
    )

    assert result.total_processed == 1


# Test rejection when no valid records are available.
def test_no_valid_records(
    positive_record,
    trained_model,
):
    model, config = trained_model

    invalid_record = {
        **positive_record,
        "Glucose": None,
    }

    validation = validate_batch_input(
        pd.DataFrame([invalid_record])
    )

    with pytest.raises(
        ValueError,
        match="No valid records",
    ):
        predict_batch(
            validation,
            model,
            config,
        )


# Test rejection of structurally invalid datasets.
def test_invalid_file_structure(
    positive_record,
    trained_model,
):
    model, config = trained_model

    dataframe = pd.DataFrame([
        positive_record
    ]).drop(columns=["Age"])

    validation = validate_batch_input(dataframe)

    with pytest.raises(
        ValueError,
        match="structural errors",
    ):
        predict_batch(
            validation,
            model,
            config,
        )


# Test rejection of an invalid validation object.
def test_invalid_validation_object():
    with pytest.raises(TypeError):
        predict_batch({})


# Test rejection of an invalid prediction threshold.
def test_invalid_threshold(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    invalid_config = {
        **config,
        "threshold": 1.5,
    }

    with pytest.raises(
        ValueError,
        match="threshold is invalid",
    ):
        predict_batch(
            valid_batch,
            model,
            invalid_config,
        )


# Test the generated batch prediction summary.
def test_batch_summary(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    result = predict_batch(
        valid_batch,
        model,
        config,
    )

    summary = result.get_summary()

    assert summary["total_processed"] == 2
    assert summary["total_uploaded"] == 2
    assert summary["total_excluded"] == 0
    assert summary["threshold"] == config["threshold"]


# Test classification around the prediction threshold.
def test_threshold_boundary(
    positive_record,
):
    class MockModel:
        classes_ = np.array([0, 1])

        def predict_proba(self, dataframe):
            return np.array([
                [0.60001, 0.39999],
                [0.60, 0.40],
                [0.59999, 0.40001],
            ])

    config = {
        "feature_names": FEATURE_COLUMNS,
        "threshold": 0.40,
        "positive_class": 1,
        "model_name": "Test Model",
    }

    validation = validate_batch_input(
        pd.DataFrame([
            positive_record,
            positive_record,
            positive_record,
        ])
    )

    result = predict_batch(
        validation,
        MockModel(),
        config,
    )

    assert result.results[
        "Prediction"
    ].tolist() == [0, 1, 1]


# Test positive class detection with reversed class order.
def test_positive_class_index(
    valid_batch,
):
    class MockModel:
        classes_ = np.array([1, 0])

        def predict_proba(self, dataframe):
            return np.array([
                [0.70, 0.30],
                [0.20, 0.80],
            ])

    config = {
        "feature_names": FEATURE_COLUMNS,
        "threshold": 0.40,
        "positive_class": 1,
        "model_name": "Test Model",
    }

    result = predict_batch(
        valid_batch,
        MockModel(),
        config,
    )

    assert result.results[
        "Prediction"
    ].tolist() == [1, 0]


# Test rejection of non-finite model probabilities.
def test_invalid_model_probabilities(
    valid_batch,
):
    class MockModel:
        classes_ = np.array([0, 1])

        def predict_proba(self, dataframe):
            return np.array([
                [0.30, 0.70],
                [np.nan, np.nan],
            ])

    config = {
        "feature_names": FEATURE_COLUMNS,
        "threshold": 0.40,
        "positive_class": 1,
        "model_name": "Test Model",
    }

    with pytest.raises(
        ValueError,
        match="non-finite probabilities",
    ):
        predict_batch(
            valid_batch,
            MockModel(),
            config,
        )


# Test automatic loading of the saved prediction model.
def test_automatic_model_loading(
    valid_batch,
):
    result = predict_batch(valid_batch)

    assert result.total_processed == 2
    assert result.model_name == "Random Forest"


# Test that prediction does not modify validated records.
def test_batch_does_not_modify_validation(
    valid_batch,
    trained_model,
):
    model, config = trained_model

    original_data = (
        valid_batch.valid_data.copy(deep=True)
    )

    predict_batch(
        valid_batch,
        model,
        config,
    )

    pd.testing.assert_frame_equal(
        valid_batch.valid_data,
        original_data,
    )


# Additional model configuration and reliability tests.


# Test rejection of invalid configuration types.
@pytest.mark.parametrize(
    "invalid_config",
    [
        [],
        "invalid",
        123,
    ],
)
def test_invalid_model_config_type(
    valid_batch,
    invalid_config,
):
    with pytest.raises(
        TypeError,
        match="configuration must be a dictionary",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            invalid_config,
        )


# Test missing required configuration keys.
@pytest.mark.parametrize(
    "missing_key",
    [
        "feature_names",
        "threshold",
        "model_name",
    ],
)
def test_missing_model_config_keys(
    valid_batch,
    mock_config,
    missing_key,
):
    mock_config.pop(missing_key)

    with pytest.raises(
        ValueError,
        match="Missing model configuration keys",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test invalid threshold values.
@pytest.mark.parametrize(
    "threshold",
    [
        -0.01,
        1.01,
        np.nan,
        np.inf,
        -np.inf,
        "invalid",
        None,
        True,
        False,
    ],
)
def test_invalid_threshold_values(
    valid_batch,
    mock_config,
    threshold,
):
    mock_config["threshold"] = threshold

    with pytest.raises(
        ValueError,
        match="threshold is invalid",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test valid threshold boundaries.
@pytest.mark.parametrize(
    "threshold,expected_predictions",
    [
        (0.0, [1, 1]),
        (1.0, [0, 0]),
    ],
)
def test_valid_threshold_boundaries(
    valid_batch,
    mock_config,
    threshold,
    expected_predictions,
):
    mock_config["threshold"] = threshold

    result = predict_batch(
        valid_batch,
        ControlledBatchModel(),
        mock_config,
    )

    assert result.results[
        "Prediction"
    ].tolist() == expected_predictions


# Test rejection of invalid model names.
@pytest.mark.parametrize(
    "model_name",
    [
        "",
        "   ",
        None,
        123,
    ],
)
def test_invalid_model_name(
    valid_batch,
    mock_config,
    model_name,
):
    mock_config["model_name"] = model_name

    with pytest.raises(
        ValueError,
        match="model name is invalid",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test invalid model feature containers.
@pytest.mark.parametrize(
    "feature_names",
    [
        "Glucose",
        None,
        123,
        {"Glucose": 1},
    ],
)
def test_invalid_feature_sequence(
    valid_batch,
    mock_config,
    feature_names,
):
    mock_config["feature_names"] = feature_names

    with pytest.raises(
        ValueError,
        match="feature names must be a sequence",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test an empty model feature list.
def test_empty_model_feature_list(
    valid_batch,
    mock_config,
):
    mock_config["feature_names"] = []

    with pytest.raises(
        ValueError,
        match="feature list is empty",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test invalid individual feature names.
@pytest.mark.parametrize(
    "feature_name",
    [
        "",
        "   ",
        None,
        123,
    ],
)
def test_invalid_model_feature_name(
    valid_batch,
    mock_config,
    feature_name,
):
    mock_config["feature_names"][0] = feature_name

    with pytest.raises(
        ValueError,
        match="invalid feature names",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test duplicate configured features.
def test_duplicate_model_features(
    valid_batch,
    mock_config,
):
    mock_config["feature_names"].append(
        "Glucose"
    )

    with pytest.raises(
        ValueError,
        match="Duplicate model feature names",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test missing configured features.
def test_missing_model_features(
    valid_batch,
    mock_config,
):
    mock_config["feature_names"].remove(
        "Glucose"
    )

    with pytest.raises(
        ValueError,
        match="Missing features",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test unexpected configured features.
def test_unexpected_model_features(
    valid_batch,
    mock_config,
):
    mock_config["feature_names"].append(
        "UnknownFeature"
    )

    with pytest.raises(
        ValueError,
        match="Unexpected features",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test a model supplied without its configuration.
def test_model_without_configuration(valid_batch):
    with pytest.raises(
        ValueError,
        match="must be supplied together",
    ):
        predict_batch(
            valid_batch,
            model=ControlledBatchModel(),
        )


# Test a configuration supplied without its model.
def test_configuration_without_model(
    valid_batch,
    mock_config,
):
    with pytest.raises(
        ValueError,
        match="must be supplied together",
    ):
        predict_batch(
            valid_batch,
            config=mock_config,
        )


# Test a model without probability prediction support.
def test_model_without_predict_proba(
    valid_batch,
    mock_config,
):
    class InvalidModel:
        classes_ = np.array([0, 1])

    with pytest.raises(
        ValueError,
        match="does not support probability predictions",
    ):
        predict_batch(
            valid_batch,
            InvalidModel(),
            mock_config,
        )


# Test a model without trained class labels.
def test_model_without_classes(
    valid_batch,
    mock_config,
):
    model = ControlledBatchModel()

    del model.classes_

    with pytest.raises(
        ValueError,
        match="does not contain class labels",
    ):
        predict_batch(
            valid_batch,
            model,
            mock_config,
        )


# Test a mismatched trained feature count.
def test_model_feature_count_mismatch(
    valid_batch,
    mock_config,
):
    model = ControlledBatchModel()

    model.n_features_in_ = 7

    with pytest.raises(
        ValueError,
        match="feature count does not match",
    ):
        predict_batch(
            valid_batch,
            model,
            mock_config,
        )


# Test a mismatched trained feature order.
def test_model_feature_order_mismatch(
    valid_batch,
    mock_config,
):
    model = ControlledBatchModel()

    model.feature_names_in_ = np.asarray(
        list(reversed(FEATURE_COLUMNS))
    )

    with pytest.raises(
        ValueError,
        match="feature order does not match",
    ):
        predict_batch(
            valid_batch,
            model,
            mock_config,
        )


# Test invalid model class dimensions.
@pytest.mark.parametrize(
    "classes",
    [
        [],
        [0],
        [0, 1, 2],
        [[0, 1]],
    ],
)
def test_invalid_model_class_dimensions(
    valid_batch,
    mock_config,
    classes,
):
    model = ControlledBatchModel(
        classes=classes
    )

    with pytest.raises(
        ValueError,
        match="must contain two classes",
    ):
        predict_batch(
            valid_batch,
            model,
            mock_config,
        )


# Test duplicate trained class labels.
def test_duplicate_model_classes(
    valid_batch,
    mock_config,
):
    model = ControlledBatchModel(
        classes=[1, 1]
    )

    with pytest.raises(
        ValueError,
        match="Duplicate model class labels",
    ):
        predict_batch(
            valid_batch,
            model,
            mock_config,
        )


# Test an unavailable configured positive class.
def test_missing_positive_class(
    valid_batch,
    mock_config,
):
    mock_config["positive_class"] = 5

    with pytest.raises(
        ValueError,
        match="positive class was not found",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test default positive class handling.
def test_default_positive_class(
    valid_batch,
    mock_config,
):
    mock_config.pop("positive_class")

    result = predict_batch(
        valid_batch,
        ControlledBatchModel(),
        mock_config,
    )

    assert result.results[
        "Prediction"
    ].tolist() == [1, 0]


# Test invalid probability matrix dimensions.
@pytest.mark.parametrize(
    "probabilities",
    [
        [0.70, 0.20],
        [[0.30, 0.70]],
        [
            [0.30, 0.70],
            [0.80, 0.20],
            [0.50, 0.50],
        ],
        [
            [0.70],
            [0.20],
        ],
        [
            [0.20, 0.30, 0.50],
            [0.20, 0.30, 0.50],
        ],
        [
            [[0.30, 0.70]],
            [[0.80, 0.20]],
        ],
    ],
)
def test_invalid_probability_matrix_dimensions(
    valid_batch,
    mock_config,
    probabilities,
):
    model = ControlledBatchModel(
        probabilities=probabilities
    )

    with pytest.raises(
        ValueError,
        match="invalid probability matrix",
    ):
        predict_batch(
            valid_batch,
            model,
            mock_config,
        )


# Test invalid probability matrix values.
@pytest.mark.parametrize(
    "probabilities,error_message",
    [
        (
            [
                [np.nan, 0.70],
                [0.80, 0.20],
            ],
            "non-finite probabilities",
        ),
        (
            [
                [0.30, np.inf],
                [0.80, 0.20],
            ],
            "non-finite probabilities",
        ),
        (
            [
                [-0.10, 0.70],
                [0.80, 0.20],
            ],
            "between zero and one",
        ),
        (
            [
                [1.10, 0.70],
                [0.80, 0.20],
            ],
            "between zero and one",
        ),
        (
            [
                [0.20, 0.70],
                [0.80, 0.20],
            ],
            "probabilities must sum to one",
        ),
        (
            [
                ["invalid", 0.70],
                [0.80, 0.20],
            ],
            "non-numeric probability matrix",
        ),
        (
            [
                [0.30 + 1j, 0.70],
                [0.80, 0.20],
            ],
            "non-numeric probability matrix",
        ),
    ],
)
def test_invalid_probability_matrix_values(
    valid_batch,
    mock_config,
    probabilities,
    error_message,
):
    model = ControlledBatchModel(
        probabilities=probabilities
    )

    with pytest.raises(
        ValueError,
        match=error_message,
    ):
        predict_batch(
            valid_batch,
            model,
            mock_config,
        )


# Test valid floating-point probability differences.
def test_probability_sum_tolerance(
    valid_batch,
    mock_config,
):
    model = ControlledBatchModel(
        probabilities=[
            [0.3000001, 0.70],
            [0.80, 0.2000001],
        ]
    )

    result = predict_batch(
        valid_batch,
        model,
        mock_config,
    )

    assert result.total_processed == 2

    assert result.results[
        "Prediction"
    ].tolist() == [1, 0]


# Test probability values at zero and one.
def test_probability_boundaries(
    valid_batch,
    mock_config,
):
    model = ControlledBatchModel(
        probabilities=[
            [1.0, 0.0],
            [0.0, 1.0],
        ]
    )

    result = predict_batch(
        valid_batch,
        model,
        mock_config,
    )

    assert result.results[
        "Probability"
    ].tolist() == [0.0, 1.0]

    assert result.results[
        "Probability (%)"
    ].tolist() == [0.0, 100.0]

    assert result.results[
        "Prediction"
    ].tolist() == [0, 1]


# Test invalid batch metadata values.
@pytest.mark.parametrize(
    "field,value",
    [
        ("total_rows", -1),
        ("invalid_rows", -1),
        ("warning_rows", -1),
        ("total_rows", 2.5),
        ("invalid_rows", True),
        ("warning_rows", False),
    ],
)
def test_invalid_batch_metadata(
    valid_batch,
    mock_config,
    field,
    value,
):
    setattr(valid_batch, field, value)

    with pytest.raises(
        ValueError,
        match="Invalid batch record count",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test inconsistent uploaded record counts.
def test_inconsistent_uploaded_record_count(
    valid_batch,
    mock_config,
):
    valid_batch.total_rows = 10

    with pytest.raises(
        ValueError,
        match="uploaded record counts are inconsistent",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test inconsistent accepted record counts.
def test_inconsistent_accepted_record_count(
    valid_batch,
    mock_config,
):
    valid_batch.valid_rows = 3

    with pytest.raises(
        ValueError,
        match="accepted record count is inconsistent",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test inconsistent warning record counts.
def test_inconsistent_warning_record_count(
    valid_batch,
    mock_config,
):
    valid_batch.warning_rows = 3

    with pytest.raises(
        ValueError,
        match="warning record count exceeds",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test missing original file row numbers.
def test_missing_original_file_rows(
    valid_batch,
    mock_config,
):
    valid_batch.valid_data = (
        valid_batch.valid_data.drop(
            columns=["File Row"]
        )
    )

    with pytest.raises(
        ValueError,
        match="Original file row numbers are missing",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test invalid original file row numbers.
@pytest.mark.parametrize(
    "row_numbers,error_message",
    [
        (
            ["invalid", 3],
            "must be numeric",
        ),
        (
            [np.nan, 3],
            "must be finite",
        ),
        (
            [np.inf, 3],
            "must be finite",
        ),
        (
            [2.5, 3],
            "must be integers",
        ),
        (
            [1, 3],
            "outside the uploaded dataset",
        ),
        (
            [2, 100],
            "outside the uploaded dataset",
        ),
        (
            [2, 2],
            "Duplicate file row numbers",
        ),
        (
            ["2", 2],
            "Duplicate file row numbers",
        ),
    ],
)
def test_invalid_original_file_rows(
    valid_batch,
    mock_config,
    row_numbers,
    error_message,
):
    valid_batch.valid_data["File Row"] = (
        row_numbers
    )

    with pytest.raises(
        ValueError,
        match=error_message,
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test normalization of numeric file row strings.
def test_numeric_string_file_rows(
    valid_batch,
    mock_config,
):
    valid_batch.valid_data["File Row"] = [
        "2",
        "3",
    ]

    result = predict_batch(
        valid_batch,
        ControlledBatchModel(),
        mock_config,
    )

    assert result.results[
        "File Row"
    ].tolist() == [2, 3]

    assert pd.api.types.is_integer_dtype(
        result.results["File Row"]
    )


# Test duplicate accepted measurement columns.
def test_duplicate_accepted_columns(
    valid_batch,
    mock_config,
):
    valid_batch.valid_data = pd.concat(
        [
            valid_batch.valid_data,
            valid_batch.valid_data[["Glucose"]],
        ],
        axis=1,
    )

    with pytest.raises(
        ValueError,
        match="Duplicate accepted dataset columns",
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test invalid prepared measurements.
@pytest.mark.parametrize(
    "measurement,error_message",
    [
        (
            "invalid",
            "Validated batch data contains nonnumeric measurements",
        ),
        (
            np.nan,
            "Validated batch data contains missing or infinite values",
        ),
        (
            np.inf,
            "Validated batch data contains missing or infinite values",
        ),
        (
            -10,
            "Validated batch data contains negative measurements",
        ),
        (
            20 + 1j,
            "Validated batch data contains complex measurements",
        ),
    ],
)
def test_invalid_prepared_measurements(
    valid_batch,
    mock_config,
    measurement,
    error_message,
):
    valid_batch.valid_data["Glucose"] = (
        valid_batch.valid_data["Glucose"]
        .astype(object)
    )

    valid_batch.valid_data.loc[
        valid_batch.valid_data.index[0],
        "Glucose",
    ] = measurement

    with pytest.raises(
        ValueError,
        match=error_message,
    ):
        predict_batch(
            valid_batch,
            ControlledBatchModel(),
            mock_config,
        )


# Test model inference failure handling.
def test_model_inference_failure(
    valid_batch,
    mock_config,
):
    class FailingModel:
        classes_ = np.array([0, 1])

        def predict_proba(self, dataframe):
            raise RuntimeError(
                "Simulated inference failure"
            )

    with pytest.raises(
        ValueError,
        match="unable to generate batch predictions",
    ) as error:
        predict_batch(
            valid_batch,
            FailingModel(),
            mock_config,
        )

    assert isinstance(
        error.value.__cause__,
        RuntimeError,
    )


# Test that raw probabilities retain their precision.
def test_raw_probability_precision(
    valid_batch,
    mock_config,
):
    probabilities = [
        0.399999,
        0.400001,
    ]

    model = ControlledBatchModel(
        probabilities=[
            [
                1 - probability,
                probability,
            ]
            for probability in probabilities
        ]
    )

    result = predict_batch(
        valid_batch,
        model,
        mock_config,
    )

    assert result.results[
        "Probability"
    ].tolist() == pytest.approx(
        probabilities
    )

    assert result.results[
        "Probability (%)"
    ].tolist() == [40.0, 40.0]

    assert result.results[
        "Prediction"
    ].tolist() == [0, 1]


# Test complete prediction summary consistency.
def test_complete_batch_summary_consistency(
    valid_batch,
    mock_config,
):
    result = predict_batch(
        valid_batch,
        ControlledBatchModel(),
        mock_config,
    )

    summary = result.get_summary()

    assert summary["total_uploaded"] == 2
    assert summary["total_processed"] == 2
    assert summary["total_excluded"] == 0
    assert summary["total_warnings"] == 0

    assert summary["positive_count"] == 1
    assert summary["negative_count"] == 1

    assert summary["positive_rate"] == 50.0
    assert summary["negative_rate"] == 50.0

    assert summary[
        "average_probability"
    ] == pytest.approx(0.45)

    assert summary["threshold"] == 0.40
    assert summary["model_name"] == "Test Model"


# Test independence of prediction result measurements.
def test_prediction_result_independence(
    valid_batch,
    mock_config,
):
    original = valid_batch.valid_data.copy(
        deep=True
    )

    result = predict_batch(
        valid_batch,
        ControlledBatchModel(),
        mock_config,
    )

    result.results.loc[
        0,
        "Glucose",
    ] = 250

    pd.testing.assert_frame_equal(
        valid_batch.valid_data,
        original,
    )