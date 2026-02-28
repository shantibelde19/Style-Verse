import streamlit as st
from PIL import Image
import numpy as np
import cv2

# ---------------- PAGE CONFIG ---------------- #
st.set_page_config(page_title="VogueVision", page_icon="👗", layout="centered")

st.title("👗 VogueVision")
st.subheader("AI Powered College Fashion Stylist")

st.markdown("---")

# ---------------- IMAGE INPUT OPTIONS ---------------- #

st.markdown("### 📸 Choose Image Source")

option = st.radio("Select Option:", ["Upload Photo", "Use Camera"])

image = None
detected_skin_tone = None
avg_color = None

if option == "Upload Photo":
    uploaded_file = st.file_uploader("Upload Your Photo", type=["jpg", "png", "jpeg"])
    if uploaded_file:
        image = Image.open(uploaded_file)

elif option == "Use Camera":
    camera_photo = st.camera_input("Take a picture")
    if camera_photo:
        image = Image.open(camera_photo)

# ---------------- PROCESS IMAGE ---------------- #

if image is not None:

    st.image(image, caption="Your Image", use_column_width=True)

    img_array = np.array(image)

    h, w, _ = img_array.shape
    center = img_array[h//3:2*h//3, w//3:2*w//3]

    avg_color = np.mean(center.reshape(-1, 3), axis=0)
    brightness = np.mean(avg_color)

    if brightness > 180:
        detected_skin_tone = "Fair"
    elif brightness > 140:
        detected_skin_tone = "Medium"
    elif brightness > 100:
        detected_skin_tone = "Dusky"
    else:
        detected_skin_tone = "Dark"

    st.success(f"✨ Detected Skin Tone: {detected_skin_tone}")
    st.write(f"🎨 Skin RGB Value: {avg_color.astype(int)}")

st.markdown("---")

# ---------------- USER INPUTS ---------------- #

col1, col2 = st.columns(2)

with col1:
    occasion = st.selectbox("🎉 Occasion", ["College", "Party", "Wedding", "Interview"])

with col2:
    weather = st.selectbox("🌦 Weather", ["Sunny", "Rainy", "Winter"])

budget = st.slider("💰 Budget (₹)", 500, 10000, 3000, step=500)

st.markdown("---")

# ---------------- GENERATE LOOK ---------------- #

if st.button("✨ Generate My Vogue Look"):

    if detected_skin_tone is None:
        st.warning("⚠ Please upload or capture your photo first!")
    else:

        # Color Suggestions
        if detected_skin_tone == "Fair":
            colors = ["Emerald Green", "Navy Blue", "Burgundy"]
            overlay_color = (0, 128, 0)
        elif detected_skin_tone == "Medium":
            colors = ["Teal", "Mustard", "Olive"]
            overlay_color = (0, 128, 128)
        elif detected_skin_tone == "Dusky":
            colors = ["Royal Blue", "Coral", "Cream"]
            overlay_color = (65, 105, 225)
        else:
            colors = ["Bright Yellow", "White", "Magenta"]
            overlay_color = (255, 255, 0)

        # Outfit Logic
        if occasion == "Wedding":
            outfit = "Traditional Ethnic Wear"
        elif occasion == "Party":
            outfit = "Trendy Jacket + Stylish Fit"
        elif occasion == "Interview":
            outfit = "Formal Blazer Set"
        else:
            outfit = "Casual Tee + Jeans"

        # ---------------- DISPLAY RESULTS ---------------- #

        st.success("🔥 Your VogueVision Result")

        st.write("👕 Outfit:", outfit)
        st.write("🎨 Best Colors:", ", ".join(colors))

        # ---------------- VIRTUAL TRY-ON EFFECT ---------------- #

        st.markdown("### 🎭 Virtual Color Try-On Preview")

        overlay = img_array.copy()
        overlay[:] = overlay_color

        blended = cv2.addWeighted(img_array, 0.7, overlay, 0.3, 0)

        st.image(blended, caption="Color Preview Effect", use_column_width=True)

        confidence = 85
        if budget > 5000:
            confidence += 5
        elif budget < 2000:
            confidence -= 5

        st.progress(confidence / 100)
        st.write(f"🔥 Style Confidence Score: {confidence}%")

        st.markdown("---")

        st.markdown("### 🛍 Shop Your Look")
        st.markdown("[🛒 Amazon](https://www.amazon.in/)")
        st.markdown("[🛒 Myntra](https://www.myntra.com/)")