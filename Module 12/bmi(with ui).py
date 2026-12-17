
import streamlit as st
from abc import ABC, abstractmethod


# -----------------------------
# ABSTRACT BASE CLASS
# -----------------------------

class Person(ABC):

    def __init__(self, name, age, weight, height):
        self.name = name.strip()
        self.age = age
        self._weight = weight
        self._height = height

    @property
    def weight(self):
        return self._weight

    @weight.setter
    def weight(self, value):
        if value <= 0:
            raise ValueError("Weight must be greater than 0 kg.")
        self._weight = float(value)

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        if value <= 0:
            raise ValueError("Height must be greater than 0 m.")
        self._height = float(value)

    @abstractmethod
    def calculate_bmi(self):
        pass

    @abstractmethod
    def get_bmi_category(self):
        pass


# -----------------------------
# ADULT CLASS
# -----------------------------

class Adult(Person):

    def calculate_bmi(self):
        return self.weight / (self.height ** 2)

    def get_bmi_category(self):
        bmi = self.calculate_bmi()

        if bmi < 18.5:
            return "Underweight"
        elif bmi < 25:
            return "Normal weight"
        elif bmi < 30:
            return "Overweight"
        else:
            return "Obese"


# -----------------------------
# CHILD CLASS
# -----------------------------

class Child(Person):

    def calculate_bmi(self):
        return self.weight / (self.height ** 2)

    def get_bmi_category(self):
        bmi = self.calculate_bmi()

        if bmi < 14:
            return "Underweight"
        elif bmi < 18:
            return "Normal weight"
        elif bmi < 24:
            return "Overweight"
        else:
            return "Obese"


# -----------------------------
# STREAMLIT PAGE CONFIG
# -----------------------------

st.set_page_config(
    page_title="BMI Calculator",
    page_icon="⚖️",
    layout="centered"
)


# -----------------------------
# CUSTOM CSS
# -----------------------------

st.markdown("""
<style>

.stApp {
    background-color: #f3f6fb;
}

.main-title {
    text-align: center;
    color: #17365d;
    font-size: 38px;
    font-weight: bold;
}

.subtitle {
    text-align: center;
    color: #64748b;
    font-size: 16px;
    margin-bottom: 30px;
}

.result-box {
    padding: 20px;
    border-radius: 12px;
    background-color: white;
    text-align: center;
    box-shadow: 0px 2px 10px rgba(0,0,0,0.08);
}

.bmi-number {
    font-size: 42px;
    font-weight: bold;
    color: #17365d;
}

.category {
    font-size: 22px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)


# -----------------------------
# APPLICATION HEADER
# -----------------------------

st.markdown(
    '<div class="main-title">⚖️ BMI Calculator</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Calculate your Body Mass Index using your personal information.'
    '</div>',
    unsafe_allow_html=True
)


# -----------------------------
# INPUT FORM
# -----------------------------

st.subheader("👤 Personal Information")

with st.form("bmi_form"):

    name = st.text_input(
        "Full Name",
        placeholder="Enter your name"
    )

    age = st.number_input(
        "Age",
        min_value=1,
        max_value=120,
        value=25,
        step=1
    )

    col1, col2 = st.columns(2)

    with col1:
        weight = st.number_input(
            "Weight (kg)",
            min_value=0.1,
            max_value=500.0,
            value=70.0,
            step=0.5
        )

    with col2:
        height = st.number_input(
            "Height (m)",
            min_value=0.1,
            max_value=3.0,
            value=1.75,
            step=0.01,
            format="%.2f"
        )

    submitted = st.form_submit_button(
        "Calculate BMI ⚖️",
        use_container_width=True
    )


# -----------------------------
# BMI CALCULATION
# -----------------------------

if submitted:

    if not name.strip():
        st.error("Please enter your name.")

    else:

        try:

            if age < 18:
                person = Child(
                    name, age, weight, height
                )
            else:
                person = Adult(
                    name, age, weight, height
                )

            bmi = person.calculate_bmi()
            category = person.get_bmi_category()

            st.divider()

            st.subheader("📊 Your BMI Results")

            # Category colors
            colors = {
                "Underweight": "#3498db",
                "Normal weight": "#27ae60",
                "Overweight": "#f39c12",
                "Obese": "#e74c3c"
            }

            color = colors[category]

            st.markdown(
                f"""
                <div class="result-box">

                    <p style="color:#64748b;">
                        BMI RESULT FOR
                    </p>

                    <h2>{person.name}</h2>

                    <div class="bmi-number">
                        {bmi:.2f}
                    </div>

                    <div class="category"
                         style="color:{color};">
                        {category}
                    </div>

                </div>
                """,
                unsafe_allow_html=True
            )

            st.write("")

            # Personal details
            st.subheader("📋 Personal Details")

            col1, col2 = st.columns(2)

            with col1:
                st.metric("Age", f"{person.age} years")
                st.metric("Weight", f"{person.weight} kg")

            with col2:
                st.metric(
                    "Group",
                    person.__class__.__name__
                )
                st.metric("Height", f"{person.height} m")

            # BMI information
            st.divider()

            st.subheader("📈 BMI Information")

            st.progress(
                min(bmi / 40, 1.0)
            )

            st.caption(
                "This indicator visualizes your BMI value "
                "on a scale of 0–40."
            )

            st.info(
                "BMI is a screening measure, not a diagnosis. "
                "Adult BMI categories are not appropriate for "
                "children; pediatric BMI should be interpreted "
                "using age- and sex-specific growth charts."
            )

        except ValueError as err:
            st.error(f"Input error: {err}")


# -----------------------------
# FOOTER
# -----------------------------

st.divider()

st.markdown(
    "<center style='color:gray;'>"
    "BMI Calculator | Python & Streamlit"
    "</center>",
    unsafe_allow_html=True
)
