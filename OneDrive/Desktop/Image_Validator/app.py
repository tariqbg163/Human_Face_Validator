import streamlit as st
import cv2
import numpy as np

from PIL import Image

from models.validator import (
    validate_photo
)

st.set_page_config(
    page_title="Passport Validator",
    layout="centered"
)

st.title(
    "University Admission Photo Validator"
)

uploaded = st.file_uploader(
    "Upload Passport Size Photo",
    type=["jpg", "jpeg", "png"]
)

if uploaded:

    image = Image.open(uploaded)

    image_np = np.array(image)

    image_np = cv2.cvtColor(
        image_np,
        cv2.COLOR_RGB2BGR
    )

    st.image(
        image,
        caption="Uploaded Image",
        width=300
    )

    result = validate_photo(
        image_np
    )

    st.subheader(
        "Validation Report"
    )

    for key, value in result.items():

        if key == "accepted":
            continue

        if value:
            st.success(f"{key} ✓")
        else:
            st.error(f"{key} ✗")

    if result["accepted"]:

        st.success(
            "Photo Accepted"
        )

    else:

        st.error(
            "Photo Rejected"
        )