import streamlit as st
import math

st.set_page_config(
    page_title="Geometry Calculator",
    page_icon="📐"
)

st.title("📐 Geometry Calculator")

category = st.sidebar.radio(
    "Select Category",
    ["2D Shapes", "3D Shapes"]
)

# ======================
# 2D SHAPES
# ======================

if category == "2D Shapes":

    shape = st.selectbox(
        "Select Shape",
        [
            "Rectangle",
            "Square",
            "Triangle",
            "Circle",
            "Parallelogram",
            "Trapezium",
            "Rhombus"
        ]
    )

    # Rectangle
    if shape == "Rectangle":

        length = st.number_input("Length", min_value=0.0)
        width = st.number_input("Width", min_value=0.0)

        if st.button("Calculate"):

            area = length * width
            perimeter = 2 * (length + width)

            st.metric("Area", f"{area:.2f}")
            st.metric("Perimeter", f"{perimeter:.2f}")

    # Square
    elif shape == "Square":

        side = st.number_input("Side", min_value=0.0)

        if st.button("Calculate"):

            area = side ** 2
            perimeter = 4 * side

            st.metric("Area", f"{area:.2f}")
            st.metric("Perimeter", f"{perimeter:.2f}")

    # Triangle
    elif shape == "Triangle":

        a = st.number_input("Side A", min_value=0.0)
        b = st.number_input("Side B", min_value=0.0)
        c = st.number_input("Side C", min_value=0.0)

        if st.button("Calculate"):

            if a + b > c and a + c > b and b + c > a:

                s = (a + b + c) / 2

                area = math.sqrt(
                    s * (s - a) * (s - b) * (s - c)
                )

                perimeter = a + b + c

                st.metric("Area", f"{area:.2f}")
                st.metric("Perimeter", f"{perimeter:.2f}")

            else:
                st.error("Invalid Triangle")

    # Circle
    elif shape == "Circle":

        radius = st.number_input("Radius", min_value=0.0)

        if st.button("Calculate"):

            area = math.pi * radius ** 2
            circumference = 2 * math.pi * radius

            st.metric("Area", f"{area:.2f}")
            st.metric("Circumference", f"{circumference:.2f}")

    # Parallelogram
    elif shape == "Parallelogram":

        base = st.number_input("Base", min_value=0.0)
        height = st.number_input("Height", min_value=0.0)
        side = st.number_input("Side Length", min_value=0.0)

        if st.button("Calculate"):

            area = base * height
            perimeter = 2 * (base + side)

            st.metric("Area", f"{area:.2f}")
            st.metric("Perimeter", f"{perimeter:.2f}")

    # Trapezium
    elif shape == "Trapezium":

        a = st.number_input("Parallel Side A", min_value=0.0)
        b = st.number_input("Parallel Side B", min_value=0.0)
        h = st.number_input("Height", min_value=0.0)

        if st.button("Calculate"):

            area = ((a + b) / 2) * h

            st.metric("Area", f"{area:.2f}")

    # Rhombus
    elif shape == "Rhombus":

        d1 = st.number_input("Diagonal 1", min_value=0.0)
        d2 = st.number_input("Diagonal 2", min_value=0.0)
        side = st.number_input("Side", min_value=0.0)

        if st.button("Calculate"):

            area = (d1 * d2) / 2
            perimeter = 4 * side

            st.metric("Area", f"{area:.2f}")
            st.metric("Perimeter", f"{perimeter:.2f}")

# ======================
# 3D SHAPES
# ======================

else:

    shape = st.selectbox(
        "Select Shape",
        [
            "Cube",
            "Cuboid",
            "Sphere",
            "Cylinder",
            "Cone",
            "Hemisphere",
            "Pyramid",
            "Prism"
        ]
    )

    # Cube
    if shape == "Cube":

        side = st.number_input("Side Length", min_value=0.0)

        if st.button("Calculate"):

            volume = side ** 3
            surface_area = 6 * side ** 2

            st.metric("Volume", f"{volume:.2f}")
            st.metric("Surface Area", f"{surface_area:.2f}")

    # Cuboid
    elif shape == "Cuboid":

        length = st.number_input("Length", min_value=0.0)
        width = st.number_input("Width", min_value=0.0)
        height = st.number_input("Height", min_value=0.0)

        if st.button("Calculate"):

            volume = length * width * height

            surface_area = 2 * (
                length * width +
                width * height +
                length * height
            )

            st.metric("Volume", f"{volume:.2f}")
            st.metric("Surface Area", f"{surface_area:.2f}")

    # Sphere
    elif shape == "Sphere":

        radius = st.number_input("Radius", min_value=0.0)

        if st.button("Calculate"):

            volume = (4 / 3) * math.pi * radius ** 3
            surface_area = 4 * math.pi * radius ** 2

            st.metric("Volume", f"{volume:.2f}")
            st.metric("Surface Area", f"{surface_area:.2f}")

    # Cylinder
    elif shape == "Cylinder":

        radius = st.number_input("Radius", min_value=0.0)
        height = st.number_input("Height", min_value=0.0)

        if st.button("Calculate"):

            volume = math.pi * radius ** 2 * height

            surface_area = 2 * math.pi * radius * (
                radius + height
            )

            st.metric("Volume", f"{volume:.2f}")
            st.metric("Surface Area", f"{surface_area:.2f}")

    # Cone
    elif shape == "Cone":

        radius = st.number_input("Radius", min_value=0.0)
        height = st.number_input("Height", min_value=0.0)

        if st.button("Calculate"):

            slant_height = math.sqrt(
                radius ** 2 + height ** 2
            )

            volume = (
                (1 / 3)
                * math.pi
                * radius ** 2
                * height
            )

            surface_area = (
                math.pi
                * radius
                * (radius + slant_height)
            )

            st.metric("Volume", f"{volume:.2f}")
            st.metric("Surface Area", f"{surface_area:.2f}")

    # Hemisphere
    elif shape == "Hemisphere":

        radius = st.number_input("Radius", min_value=0.0)

        if st.button("Calculate"):

            volume = (
                (2 / 3)
                * math.pi
                * radius ** 3
            )

            surface_area = (
                3
                * math.pi
                * radius ** 2
            )

            st.metric("Volume", f"{volume:.2f}")
            st.metric("Surface Area", f"{surface_area:.2f}")

    # Pyramid
    elif shape == "Pyramid":

        base_area = st.number_input(
            "Base Area",
            min_value=0.0
        )

        height = st.number_input(
            "Height",
            min_value=0.0
        )

        if st.button("Calculate"):

            volume = (
                1 / 3
            ) * base_area * height

            st.metric(
                "Volume",
                f"{volume:.2f}"
            )

    # Prism
    elif shape == "Prism":

        base_area = st.number_input(
            "Base Area",
            min_value=0.0
        )

        height = st.number_input(
            "Height",
            min_value=0.0
        )

        if st.button("Calculate"):

            volume = base_area * height

            st.metric(
                "Volume",
                f"{volume:.2f}"
            )

st.markdown("---")
