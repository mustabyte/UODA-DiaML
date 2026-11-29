import numpy as np
import pandas as pd
import plotly.graph_objects as go
import pytest

from components.charts import (
    EXPLORER_FEATURES,
    AGE_GROUP_LABELS,
    NEGATIVE_COLOR,
    POSITIVE_COLOR,
    style_chart,
    prepare_explorer_data,
    create_outcome_chart,
    create_distribution_chart,
    create_correlation_heatmap,
    create_scatter_chart,
    create_box_plot,
    calculate_age_group_statistics,
    create_age_group_chart,
    create_parallel_coordinates_chart,
)


# Create a controlled dataset for chart testing.
@pytest.fixture
def sample_data():
    return pd.DataFrame({
        "Pregnancies": [0, 1, 2, 3, 4, 5],
        "Glucose": [0, 100, 120, 140, 160, 180],
        "BloodPressure": [70, 0, 75, 80, 85, 90],
        "SkinThickness": [20, 25, 0, 30, 35, 40],
        "Insulin": [80, 100, 120, 0, 160, 200],
        "BMI": [20.0, 25.0, 0.0, 30.0, 35.0, 40.0],
        "DiabetesPedigreeFunction": [
            0.2, 0.3, 0.4, 0.5, 0.6, 0.7
        ],
        "Age": [21, 30, 40, 50, 60, 65],
        "Outcome": [0, 0, 0, 1, 1, 1],
    })


# Test shared chart styling.
def test_chart_styling():
    figure = style_chart(go.Figure(), height=400)

    assert isinstance(figure, go.Figure)
    assert figure.layout.height == 400
    assert figure.layout.paper_bgcolor == "rgba(0,0,0,0)"
    assert figure.layout.plot_bgcolor == "rgba(0,0,0,0)"


# Test measurement cleaning.
def test_prepare_explorer_data(sample_data):
    cleaned = prepare_explorer_data(sample_data)

    assert pd.isna(cleaned.loc[0, "Glucose"])
    assert pd.isna(cleaned.loc[1, "BloodPressure"])
    assert pd.isna(cleaned.loc[2, "SkinThickness"])
    assert pd.isna(cleaned.loc[3, "Insulin"])
    assert pd.isna(cleaned.loc[2, "BMI"])


def test_valid_zero_preserved(sample_data):
    cleaned = prepare_explorer_data(sample_data)

    assert cleaned.loc[0, "Pregnancies"] == 0
    assert cleaned.loc[0, "Outcome"] == 0


def test_cleaning_preserves_original_data(sample_data):
    original = sample_data.copy(deep=True)

    prepare_explorer_data(sample_data)

    pd.testing.assert_frame_equal(sample_data, original)


# Test outcome distribution charts.
def test_outcome_chart(sample_data):
    figure = create_outcome_chart(sample_data)

    assert isinstance(figure, go.Figure)
    assert figure.data[0].type == "pie"
    assert list(figure.data[0].labels) == [
        "Negative", "Positive"
    ]
    assert list(figure.data[0].values) == [3, 3]


def test_outcome_chart_colors(sample_data):
    figure = create_outcome_chart(sample_data)

    assert list(figure.data[0].marker.colors) == [
        NEGATIVE_COLOR,
        POSITIVE_COLOR,
    ]


def test_outcome_chart_single_class(sample_data):
    sample_data["Outcome"] = 0

    figure = create_outcome_chart(sample_data)

    assert list(figure.data[0].values) == [6, 0]


def test_outcome_chart_empty_dataset(sample_data):
    figure = create_outcome_chart(
        sample_data.iloc[0:0]
    )

    assert list(figure.data[0].values) == [0, 0]


# Verify histogram support for all eight measurements.
@pytest.mark.parametrize("feature", EXPLORER_FEATURES)
def test_all_feature_distributions(sample_data, feature):
    figure = create_distribution_chart(
        sample_data,
        feature=feature,
        title=f"{feature} Distribution",
        x_label=feature,
    )

    assert isinstance(figure, go.Figure)
    assert len(figure.data) > 0

    assert all(
        trace.type == "histogram"
        for trace in figure.data
    )

    assert figure.layout.xaxis.title.text == feature


def test_distribution_excludes_invalid_zeros(sample_data):
    figure = create_distribution_chart(
        sample_data,
        feature="Glucose",
        title="Glucose Distribution",
        x_label="Glucose",
    )

    values = [
        value
        for trace in figure.data
        for value in trace.x
    ]

    assert 0 not in values
    assert len(values) == 5


def test_distribution_preserves_valid_zeros(sample_data):
    figure = create_distribution_chart(
        sample_data,
        feature="Pregnancies",
        title="Pregnancy Distribution",
        x_label="Pregnancies",
    )

    values = [
        value
        for trace in figure.data
        for value in trace.x
    ]

    assert 0 in values
    assert len(values) == 6


def test_distribution_invalid_feature(sample_data):
    with pytest.raises(ValueError):
        create_distribution_chart(
            sample_data,
            feature="Unknown",
            title="Invalid Feature",
            x_label="Unknown",
        )


@pytest.mark.parametrize(
    "bins",
    [0, 4, 101, -10, 12.5, True, "25"],
)
def test_distribution_invalid_bins(sample_data, bins):
    with pytest.raises(ValueError):
        create_distribution_chart(
            sample_data,
            feature="Glucose",
            title="Glucose Distribution",
            x_label="Glucose",
            bins=bins,
        )


@pytest.mark.parametrize("bins", [5, 100])
def test_distribution_valid_bin_boundaries(sample_data, bins):
    figure = create_distribution_chart(
        sample_data,
        feature="Glucose",
        title="Glucose Distribution",
        x_label="Glucose",
        bins=bins,
    )

    assert len(figure.data) > 0


def test_distribution_all_missing_values(sample_data):
    sample_data["Glucose"] = 0

    figure = create_distribution_chart(
        sample_data,
        feature="Glucose",
        title="Glucose Distribution",
        x_label="Glucose",
    )

    assert len(figure.data) == 0
    assert len(figure.layout.annotations) > 0


def test_distribution_invalid_outcome_excluded(sample_data):
    sample_data.loc[0, "Outcome"] = 2

    figure = create_distribution_chart(
        sample_data,
        feature="Age",
        title="Age Distribution",
        x_label="Age",
    )

    values = [
        value
        for trace in figure.data
        for value in trace.x
    ]

    assert len(values) == 5


# Test correlation heatmap generation.
def test_correlation_heatmap(sample_data):
    figure = create_correlation_heatmap(sample_data)

    assert isinstance(figure, go.Figure)
    assert figure.data[0].type == "heatmap"

    matrix = np.asarray(figure.data[0].z)

    assert matrix.shape == (8, 8)
    assert list(figure.data[0].x) == EXPLORER_FEATURES
    assert list(figure.data[0].y) == EXPLORER_FEATURES


def test_correlation_matrix_symmetry(sample_data):
    figure = create_correlation_heatmap(sample_data)

    matrix = np.asarray(figure.data[0].z)

    np.testing.assert_allclose(
        matrix,
        matrix.T,
        equal_nan=True,
    )


def test_correlation_diagonal(sample_data):
    figure = create_correlation_heatmap(sample_data)

    matrix = np.asarray(figure.data[0].z)

    np.testing.assert_allclose(
        np.diag(matrix),
        np.ones(8),
    )


# Test scatter plot generation.
def test_scatter_chart(sample_data):
    figure = create_scatter_chart(
        sample_data,
        x_feature="Glucose",
        y_feature="BMI",
    )

    assert isinstance(figure, go.Figure)
    assert len(figure.data) > 0
    assert figure.layout.xaxis.title.text == "Glucose"
    assert figure.layout.yaxis.title.text == "BMI"


def test_scatter_excludes_missing_measurements(sample_data):
    figure = create_scatter_chart(
        sample_data,
        x_feature="Glucose",
        y_feature="BMI",
    )

    total_points = sum(
        len(trace.x)
        for trace in figure.data
    )

    assert total_points == 4


def test_scatter_invalid_x_feature(sample_data):
    with pytest.raises(ValueError):
        create_scatter_chart(
            sample_data,
            x_feature="Unknown",
            y_feature="BMI",
        )


def test_scatter_invalid_y_feature(sample_data):
    with pytest.raises(ValueError):
        create_scatter_chart(
            sample_data,
            x_feature="Glucose",
            y_feature="Unknown",
        )


def test_scatter_identical_features(sample_data):
    with pytest.raises(ValueError):
        create_scatter_chart(
            sample_data,
            x_feature="Glucose",
            y_feature="Glucose",
        )


# Test boxplots for all measurements.
@pytest.mark.parametrize("feature", EXPLORER_FEATURES)
def test_box_plot_features(sample_data, feature):
    figure = create_box_plot(
        sample_data,
        feature=feature,
    )

    assert isinstance(figure, go.Figure)
    assert len(figure.data) > 0

    assert all(
        trace.type == "box"
        for trace in figure.data
    )


def test_box_plot_invalid_feature(sample_data):
    with pytest.raises(ValueError):
        create_box_plot(
            sample_data,
            feature="Unknown",
        )


# Test age-group statistical calculations.
def test_age_group_statistics(sample_data):
    statistics = calculate_age_group_statistics(
        sample_data
    )

    assert len(statistics) == 5

    assert statistics["Age Group"].astype(str).tolist() == (
        AGE_GROUP_LABELS
    )

    assert statistics["Total"].sum() == 6
    assert statistics["Positive"].sum() == 3


def test_age_group_boundaries(sample_data):
    statistics = calculate_age_group_statistics(
        sample_data
    ).set_index("Age Group")

    assert statistics.loc["21–30", "Total"] == 2
    assert statistics.loc["31–40", "Total"] == 1
    assert statistics.loc["41–50", "Total"] == 1
    assert statistics.loc["51–60", "Total"] == 1
    assert statistics.loc["61+", "Total"] == 1


def test_age_group_positive_rates(sample_data):
    statistics = calculate_age_group_statistics(
        sample_data
    ).set_index("Age Group")

    assert statistics.loc["21–30", "Positive Rate"] == 0
    assert statistics.loc["31–40", "Positive Rate"] == 0
    assert statistics.loc["41–50", "Positive Rate"] == 100
    assert statistics.loc["51–60", "Positive Rate"] == 100
    assert statistics.loc["61+", "Positive Rate"] == 100


def test_age_group_empty_categories(sample_data):
    sample_data["Age"] = 25

    statistics = calculate_age_group_statistics(
        sample_data
    ).set_index("Age Group")

    assert statistics.loc["21–30", "Total"] == 6
    assert statistics.loc["31–40", "Total"] == 0

    assert pd.isna(
        statistics.loc["31–40", "Positive Rate"]
    )


def test_age_group_invalid_records_excluded(sample_data):
    sample_data.loc[0, "Age"] = 18
    sample_data.loc[1, "Outcome"] = 2

    statistics = calculate_age_group_statistics(
        sample_data
    )

    assert statistics["Total"].sum() == 4


def test_age_group_missing_columns(sample_data):
    data = sample_data.drop(columns=["Age"])

    with pytest.raises(ValueError):
        calculate_age_group_statistics(data)


def test_age_group_chart(sample_data):
    figure = create_age_group_chart(sample_data)

    assert isinstance(figure, go.Figure)
    assert figure.data[0].type == "bar"
    assert len(figure.data[0].x) == 5


# Test parallel coordinates charts.
def test_parallel_coordinates_chart(sample_data):
    features = ["Glucose", "BMI", "Age"]

    figure = create_parallel_coordinates_chart(
        sample_data,
        features,
    )

    assert isinstance(figure, go.Figure)
    assert figure.data[0].type == "parcoords"
    assert len(figure.data[0].dimensions) == 3

    labels = [
        dimension.label
        for dimension in figure.data[0].dimensions
    ]

    assert labels == features


def test_parallel_coordinates_complete_cases(sample_data):
    figure = create_parallel_coordinates_chart(
        sample_data,
        ["Glucose", "BMI", "Age"],
    )

    assert len(
        figure.data[0].dimensions[0].values
    ) == 4


def test_parallel_coordinates_too_few_features(sample_data):
    with pytest.raises(ValueError):
        create_parallel_coordinates_chart(
            sample_data,
            ["Glucose", "BMI"],
        )


def test_parallel_coordinates_too_many_features(sample_data):
    with pytest.raises(ValueError):
        create_parallel_coordinates_chart(
            sample_data,
            EXPLORER_FEATURES,
        )


def test_parallel_coordinates_duplicate_features(sample_data):
    with pytest.raises(ValueError):
        create_parallel_coordinates_chart(
            sample_data,
            ["Glucose", "Glucose", "Age"],
        )


def test_parallel_coordinates_invalid_feature(sample_data):
    with pytest.raises(ValueError):
        create_parallel_coordinates_chart(
            sample_data,
            ["Glucose", "BMI", "Unknown"],
        )


def test_parallel_coordinates_constant_feature(sample_data):
    sample_data["Age"] = 35

    figure = create_parallel_coordinates_chart(
        sample_data,
        ["Glucose", "BMI", "Age"],
    )

    age_dimension = figure.data[0].dimensions[2]

    assert list(age_dimension.range) == [34.5, 35.5]


def test_parallel_coordinates_empty_data(sample_data):
    sample_data["Glucose"] = 0

    figure = create_parallel_coordinates_chart(
        sample_data,
        ["Glucose", "BMI", "Age"],
    )

    assert len(figure.data) == 0
    assert len(figure.layout.annotations) > 0