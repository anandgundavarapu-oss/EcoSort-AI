
import streamlit as st
import tensorflow as tf
import pandas as pd
import plotly.express as px

from PIL import Image
import sys
from pathlib import Path
from datetime import datetime

sys.path.append(str(Path(__file__).resolve().parent.parent))

from utils.classifier import classify_waste
from utils.recommendations import get_recommendation
from utils.database import (
    initialize_database,
    save_classification,
    get_classification_history
)


st.set_page_config(
    page_title="EcoSort AI",
    page_icon="♻️",
    layout="wide"
)


# Initialize database
initialize_database()


@st.cache_resource
def load_model():
    return tf.keras.models.load_model(
        "models/waste_classifier.keras"
    )


model = load_model()


st.title("♻️ EcoSort AI")
st.subheader("AI-Based Recycling & Waste Management")

st.write(
    "An intelligent platform for waste classification, "
    "recycling recommendations and waste analytics."
)

st.divider()


# Waste classification
st.header("Waste Classification")

uploaded_file = st.file_uploader(
    "Upload a waste image",
    type=["jpg", "jpeg", "png"]
)


if uploaded_file is not None:

    image = Image.open(uploaded_file)

    st.image(
        image,
        caption="Uploaded Waste Image",
        use_container_width=True
    )

    if st.button("Classify Waste"):

        with st.spinner("AI is analysing your image..."):

            result = classify_waste(image, model)

        st.success("Classification completed!")

        st.subheader(
            f"Detected Category: {result['category'].title()}"
        )

        st.metric(
            "AI Confidence",
            f"{result['confidence']:.2f}%"
        )

        # Save classification permanently
        save_classification(
            result["category"].title(),
            round(result["confidence"], 2)
        )

        recommendation = get_recommendation(
            result["category"]
        )

        if recommendation:

            st.divider()
            st.subheader("♻️ Recycling Recommendations")

            st.write(
                "**Recyclable:**",
                recommendation["recyclable"]
            )

            st.write(
                "**Disposal Method:**",
                recommendation["disposal"]
            )

            st.write(
                "**Preparation:**",
                recommendation["preparation"]
            )

            st.info(
                "🌍 " + recommendation["environment"]
            )


# Retrieve permanent classification history
history = get_classification_history()


# Analytics dashboard
st.divider()
st.header("📊 Waste Analytics Dashboard")

if history:

    df = pd.DataFrame(history)

    total = len(df)
    average_confidence = df["confidence"].mean()
    categories_count = df["category"].nunique()

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Classified", total)

    col2.metric(
        "Average Confidence",
        f"{average_confidence:.2f}%"
    )

    col3.metric(
        "Categories Identified",
        categories_count
    )

    st.subheader("Waste Category Distribution")

    category_counts = (
        df["category"]
        .value_counts()
        .reset_index()
    )

    category_counts.columns = [
        "Category",
        "Count"
    ]

    fig = px.pie(
        category_counts,
        names="Category",
        values="Count",
        hole=0.4,
        title="Classification Distribution"
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )

else:

    st.info(
        "Classify some waste images to generate dashboard analytics."
    )


# Classification history
st.divider()
st.header("📋 Classification History")

if history:

    for item in history:

        st.write(
            f"**{item['category']}** | "
            f"Confidence: {item['confidence']:.2f}% | "
            f"Time: {item['time']}"
        )

else:

    st.info("No classification history available yet.")


st.divider()

st.caption(
    "EcoSort AI | Smart Waste Management System"
)
