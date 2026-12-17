
import streamlit as st

st.title("RGB Color Mixer")

st.write("Adjust RGB values to generate your desired color.")

# RGB sliders
r = st.slider("Red", 0, 255, 0)
g = st.slider("Green", 0, 255, 0)
b = st.slider("Blue", 0, 255, 0)

# Generate HEX color
color = f"#{r:02x}{g:02x}{b:02x}"

st.subheader("Selected Color")

# Display color
st.color_picker("Color Preview", value=color, disabled=True)

st.write("RGB Value:", r, g, b)
st.write("HEX Code:", color)
