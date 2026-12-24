import altair as alt
import pandas as pd
import streamlit as st

from components.ui import (
    hero_banner,
    section_header,
    metric_cards,
    heading_with_icon,
    disclaimer,
)
from src.app_data import (
    load_global_shap,
    load_model_metadata,
    load_qa_results,
)


# =========================================================
# LOAD DATA
# =========================================================

metadata = load_model_metadata()
qa_df = load_qa_results()
shap_df = load_global_shap()


# =========================================================
# MODEL COMPARISON DATA
# =========================================================

model_comparison = pd.DataFrame([
    {
        "Model": "Linear Regression",
        "RMSE": 134816.18, "MAE": 53659.83, "MAPE": 32.95,
        "R2": 0.6772, "Log_RMSE": 0.3996, "Log_MAE": 0.3086, "Log_R2": 0.7576,
    },
    {
        "Model": "Random Forest",
        "RMSE": 106100.19, "MAE": 44822.06, "MAPE": 26.97,
        "R2": 0.8001, "Log_RMSE": 0.3488, "Log_MAE": 0.2578, "Log_R2": 0.8154,
    },
    {
        "Model": "XGBoost",
        "RMSE": 107444.12, "MAE": 43293.55, "MAPE": 27.67,
        "R2": 0.7950, "Log_RMSE": 0.3479, "Log_MAE": 0.2589, "Log_R2": 0.8163,
    },
])


# =========================================================
# HEADER
# =========================================================

hero_banner(
    title="Model Performance",
    description=(
        "See how the machine-learning models were compared "
        "and how the final PP PropertyLens model performed "
        "on unseen property listings."
    ),
)


# =========================================================
# SELECTED MODEL
# =========================================================

section_header("Selected model")

with st.container(border=True):

    metric_cards([
        {"label": "Final Model", "value": "XGBoost", "icon": "circle-check"},
        {"label": "Final Training Rows", "value": f"{metadata['training_rows']:,}", "icon": "clipboard-list"},
        {"label": "Prediction Target", "value": "Asking Price", "icon": "banknote"},
    ], columns=st.columns(3))


st.info(
    "XGBoost was selected because it achieved the lowest validation Log RMSE "
    "and the highest validation Log R\u00b2 among the three models, while also "
    "showing a smaller train\u2013validation gap than Random Forest."
)


# =========================================================
# MODEL COMPARISON
# =========================================================

section_header(
    "Model comparison",
    subtitle="All three models were trained using the same training data and compared on the same validation set.",
)


comparison_display = model_comparison[
    ["Model", "RMSE", "MAE", "MAPE", "Log_RMSE", "Log_R2"]
].copy()

comparison_display = comparison_display.rename(columns={
    "RMSE": "RMSE",
    "MAE": "MAE",
    "MAPE": "MAPE (%)",
    "Log_RMSE": "Log RMSE",
    "Log_R2": "Log R\u00b2",
})

st.dataframe(
    comparison_display,
    hide_index=True,
    column_config={
        "RMSE": st.column_config.NumberColumn(format="$%,.0f"),
        "MAE": st.column_config.NumberColumn(format="$%,.0f"),
        "MAPE (%)": st.column_config.NumberColumn(format="%.2f%%"),
        "Log RMSE": st.column_config.NumberColumn(format="%.4f"),
        "Log R\u00b2": st.column_config.NumberColumn(format="%.4f"),
    },
)


chart_col1, chart_col2 = st.columns(2, gap="large")

with chart_col1:
    st.markdown("#### Validation Log RMSE")
    st.caption("Lower is better.")

    log_rmse_chart = (
        alt.Chart(model_comparison)
        .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
        .encode(
            x=alt.X(
                "Model:N",
                title=None,
                axis=alt.Axis(labelAngle=0),
            ),
            y=alt.Y("Log_RMSE:Q", title="Log RMSE", scale=alt.Scale(zero=False)),
            tooltip=[
                alt.Tooltip("Model:N", title="Model"),
                alt.Tooltip("Log_RMSE:Q", title="Log RMSE", format=".4f"),
            ],
        )
        .properties(height=350)
    )

    st.altair_chart(log_rmse_chart, width="stretch")

with chart_col2:
    st.markdown("#### Validation MAPE")
    st.caption("Lower is better.")

    mape_chart = (
        alt.Chart(model_comparison)
        .mark_bar(cornerRadiusTopLeft=5, cornerRadiusTopRight=5)
        .encode(
            x=alt.X(
                "Model:N",
                title=None,
                axis=alt.Axis(labelAngle=0),
            ),
            y=alt.Y("MAPE:Q", title="MAPE (%)", scale=alt.Scale(zero=False)),
            tooltip=[
                alt.Tooltip("Model:N", title="Model"),
                alt.Tooltip("MAPE:Q", title="MAPE", format=".2f"),
            ],
        )
        .properties(height=350)
    )

    st.altair_chart(mape_chart, width="stretch")


st.caption(
    "Random Forest achieved slightly better validation MAPE and raw RMSE, while "
    "XGBoost achieved the best Log RMSE and Log R\u00b2. Because the model was trained "
    "to predict log-transformed asking price, the log-space metrics were important "
    "in the final model selection."
)


# =========================================================
# FINAL TEST PERFORMANCE
# =========================================================

section_header(
    "Final test performance",
    subtitle="After model selection, the final XGBoost model was evaluated on a separate test set.",
)

final_metrics = metadata["final_test_metrics"]

metric_cards([
    {"label": "MAPE", "value": f"{final_metrics['mape_percent']:.2f}%", "icon": "percent"},
    {"label": "MAE", "value": f"${final_metrics['mae_usd']:,.0f}", "icon": "banknote"},
    {"label": "Log RMSE", "value": f"{final_metrics['log_rmse']:.3f}", "icon": "chart-line"},
    {"label": "Log R\u00b2", "value": f"{final_metrics['log_r2']:.3f}", "icon": "microscope"},
], columns=st.columns(4))


with st.expander("See additional technical metrics"):
    tech_col1, tech_col2, tech_col3 = st.columns(3)

    with tech_col1:
        st.metric("RMSE", f"${final_metrics['rmse_usd']:,.0f}")
    with tech_col2:
        st.metric("Raw Price R\u00b2", f"{final_metrics['r2_usd']:.3f}")
    with tech_col3:
        st.metric("Log MAE", f"{final_metrics['log_mae']:.3f}")


st.info(
    "On the final test set, the model's asking-price estimates differed from the "
    f"advertised prices by about {final_metrics['mape_percent']:.0f}% on average "
    "when measured using MAPE. Performance is generally stronger for common market "
    "properties and less certain for very high-value luxury listings."
)


# =========================================================
# PREDICTION RANGE PERFORMANCE
# =========================================================

section_header(
    "Estimated price range performance",
    subtitle="PropertyLens provides an estimated price range in addition to one central asking-price estimate.",
)

interval_data = metadata["interval_validation"]

metric_cards([
    {"label": "Nominal coverage", "value": f"{metadata['interval_level']:.0%}", "icon": "ruler"},
    {"label": "Observed Test Coverage", "value": f"{interval_data['observed_coverage']:.2%}", "icon": "circle-check"},
    {"label": "Median Range Width", "value": f"${interval_data['median_width_usd']:,.0f}", "icon": "ruler"},
], columns=st.columns(3))


st.info(
    f"The estimated range was calibrated for "
    f"{metadata['interval_level']:.0%} nominal coverage. "
    f"On the final test set, "
    f"{interval_data['observed_coverage']:.2%} of advertised asking prices "
    "fell within their model-generated ranges."
)

with st.expander("See prediction-range technical details"):
    st.write(f"Calibration rows: **{metadata['calibration_rows']:,}**")
    st.write(f"Conformal q-hat: **{metadata['q_hat']:.4f}**")
    st.write(f"Mean interval width: **${interval_data['mean_width_usd']:,.0f}**")


# =========================================================
# GLOBAL FEATURE IMPORTANCE
# =========================================================

section_header(
    "Global feature importance",
    subtitle="Shows which property characteristics had the strongest overall influence on the final XGBoost model.",
)


if shap_df is not None and not shap_df.empty:

    shap_chart_df = (
        shap_df
        .sort_values("mean_abs_shap", ascending=True)
        .copy()
    )

    shap_chart = (
        alt.Chart(shap_chart_df)
        .mark_bar(cornerRadiusEnd=5)
        .encode(
            y=alt.Y("display_name:N", sort=None, title=None),
            x=alt.X(
                "relative_importance:Q",
                title="Relative Importance (%)",
                axis=alt.Axis(format=".0f", tickMinStep=10),
            ),
            tooltip=[
                alt.Tooltip("display_name:N", title="Feature"),
                alt.Tooltip("relative_importance:Q", title="Relative Importance", format=".1f"),
                alt.Tooltip("mean_abs_shap:Q", title="Mean |SHAP|", format=".4f"),
            ],
        )
        .properties(height=380)
    )

    st.altair_chart(shap_chart, width="stretch")

    top_features = (
        shap_df
        .sort_values("mean_abs_shap", ascending=False)
        .head(3)
        .reset_index(drop=True)
    )

    factor_cols = st.columns(len(top_features))

    icons = {
        "Property Size": "ruler",
        "Bedrooms": "bed-double",
        "Bathrooms": "shower-head",
        "Floor Level": "layers",
        "Location (District)": "map-pin",
        "Property Type": "house",
    }

    for column, (_, row) in zip(factor_cols, top_features.iterrows()):

        feature_name = row["display_name"]
        icon = icons.get(feature_name, "chart-column")

        with column:
            with st.container(border=True):
                heading_with_icon(feature_name, icon)
                st.metric(
                    "Relative Importance",
                    f"{row['relative_importance']:.1f}%",
                )

    most_important = (
        shap_df
        .sort_values("mean_abs_shap", ascending=False)
        .iloc[0]["display_name"]
    )

    st.info(
        f"{most_important} had the strongest overall influence on the model's "
        "predictions in this analysis. Other features also contribute, so "
        "PropertyLens considers all six inputs together when estimating an asking price."
    )

    with st.expander("What does SHAP importance mean?"):
        st.write(
            "SHAP helps explain how much each feature influences the machine-learning model. "
            "For global importance, the absolute SHAP values are averaged across many property "
            "listings. A larger value means that the feature tends to have a stronger effect on "
            "the model's predictions overall. Global importance does not mean that the feature "
            "always increases the predicted price \u2014 its effect can be different for different properties."
        )

else:
    st.warning(
        "Global SHAP results have not been generated yet. Run scripts/generate_global_shap.py first."
    )


# =========================================================
# REAL-WORLD QA
# =========================================================

section_header(
    "Real-world QA",
    subtitle="A small practical check using real property listings outside the main model-development workflow.",
)


if qa_df is not None and not qa_df.empty:

    successful_qa = (
        qa_df[qa_df["status"] == "success"].copy()
        if "status" in qa_df.columns
        else qa_df.copy()
    )

    if not successful_qa.empty:

        metric_cards([
            {"label": "Listings Tested", "value": f"{len(successful_qa):,}", "icon": "microscope"},
            {"label": "Median Error", "value": f"{successful_qa['percentage_error'].median():.2f}%", "icon": "chart-line"},
            {"label": "Mean Error", "value": f"{successful_qa['percentage_error'].mean():.2f}%", "icon": "calculator"},
            {"label": "Inside Range", "value": f"{successful_qa['inside_range'].astype(bool).mean() * 100:.0f}%", "icon": "circle-check"},
        ], columns=st.columns(4))


        st.info(
            "This QA sample is a practical sanity check, not the main statistical evaluation. "
            "The final held-out test set remains the primary measure of model performance."
        )

        qa_display = successful_qa[[
            "listing_name", "advertised_price_usd", "estimated_price_usd",
            "percentage_error", "inside_range",
        ]].copy()

        qa_display = qa_display.rename(columns={
            "listing_name": "Listing",
            "advertised_price_usd": "Advertised Price",
            "estimated_price_usd": "PropertyLens Estimate",
            "percentage_error": "Error (%)",
            "inside_range": "Inside Range",
        })

        with st.expander("See real-world QA examples"):
            st.dataframe(
                qa_display,
                hide_index=True,
                column_config={
                    "Advertised Price": st.column_config.NumberColumn(format="$%,.0f"),
                    "PropertyLens Estimate": st.column_config.NumberColumn(format="$%,.0f"),
                    "Error (%)": st.column_config.NumberColumn(format="%.2f%%"),
                    "Inside Range": st.column_config.CheckboxColumn(),
                },
            )

else:
    st.info("Real-world QA results are not available.")


# =========================================================
# HOW TO READ THE METRICS
# =========================================================

section_header("How to read these metrics")

with st.expander("Explain the metrics in simple language"):
    st.markdown(
        """
        **MAE \u2014 Mean Absolute Error**

        Shows the average dollar difference between the model estimate
        and the advertised asking price.

        **MAPE \u2014 Mean Absolute Percentage Error**

        Shows the average percentage difference between the estimate
        and advertised price.

        **RMSE \u2014 Root Mean Squared Error**

        Gives more weight to large prediction errors. It can become large
        when a few expensive luxury properties are difficult to predict.

        **Log RMSE**

        Measures prediction error after prices are transformed to a
        logarithmic scale. This helps evaluate properties across a
        very wide range of asking prices.

        **R\u00b2**

        Measures how much of the variation in prices is explained by
        the model. Higher values are generally better.
        """
    )


# =========================================================
# FOOTER
# =========================================================

disclaimer(
    "Model performance is based on advertised property listing data and should "
    "not be interpreted as an official property valuation accuracy guarantee."
)
