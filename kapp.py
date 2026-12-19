
import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="VERTEX Electronics Lab",
    page_icon="⚡",
    layout="wide"
)

st.title("⚡ VERTEX")
st.subheader("Virtual Electronics Laboratory")
st.write("Build, connect, test and explore electronic circuits.")

st.sidebar.title("VERTEX LAB")
page = st.sidebar.radio(
    "Select Workspace",
    [
        "Home",
        "Components Library",
        "Circuit Designer",
        "Logic Gate Tester",
        "Ohm's Law Calculator",
        "About"
    ]
)

components = {
    "Resistors": ["100Ω", "220Ω", "330Ω", "1kΩ", "10kΩ"],
    "Capacitors": ["10µF", "100µF", "470µF", "1000µF"],
    "Diodes": ["1N4007", "1N4148", "LED"],
    "Transistors": ["BC547", "BC557", "2N2222"],
    "Integrated Circuits": [
        "74HC00 NAND",
        "74HC04 NOT",
        "74HC08 AND",
        "74HC32 OR",
        "74HC02 NOR",
        "74HC86 XOR"
    ],
    "Microcontrollers": ["ESP32", "Arduino UNO"],
    "Sensors": ["DHT11", "LDR", "IR Sensor", "Ultrasonic Sensor"],
    "Other": ["Breadboard", "Battery", "Switch", "Buzzer"]
}

if page == "Home":
    st.header("Welcome to VERTEX")
    st.write(
        "A virtual electronics laboratory where students "
        "can explore electronic components, design circuits "
        "and test basic electronic projects."
    )

    col1, col2, col3 = st.columns(3)
    col1.metric("Component Categories", len(components))
    col2.metric(
        "Available Components",
        sum(len(v) for v in components.values())
    )
    col3.metric("Lab Status", "Ready")

    st.info("Select a workspace from the sidebar to get started.")

elif page == "Components Library":
    st.header("Electronic Components Library")

    for category, items in components.items():
        with st.expander(category):
            for item in items:
                st.write("🔹", item)

elif page == "Circuit Designer":
    st.header("Circuit Designer")
    st.write("Create a basic circuit connection plan.")

    category = st.selectbox(
        "Select Component Category",
        list(components.keys())
    )

    component = st.selectbox(
        "Select Component",
        components[category]
    )

    if st.button("Add Component"):
        if "circuit" not in st.session_state:
            st.session_state.circuit = []

        st.session_state.circuit.append(component)
        st.success(f"{component} added to your workspace.")

    st.subheader("Your Circuit Components")

    if "circuit" in st.session_state:
        for i, item in enumerate(st.session_state.circuit, 1):
            st.write(f"{i}. {item}")

        if st.button("Clear Workspace"):
            st.session_state.circuit = []
            st.rerun()

    st.warning(
        "This version creates a component list. "
        "It does not yet perform electrical simulation."
    )

elif page == "Logic Gate Tester":
    st.header("Digital Logic Gate Tester")

    gate = st.selectbox(
        "Select Logic Gate",
        ["AND", "OR", "NOT", "NAND", "NOR", "XOR", "XNOR"]
    )

    a = st.selectbox("Input A", [0, 1])
    b = st.selectbox("Input B", [0, 1])

    if st.button("Test Logic Gate"):
        if gate == "AND":
            result = a & b
        elif gate == "OR":
            result = a | b
        elif gate == "NOT":
            result = 1 - a
        elif gate == "NAND":
            result = 1 - (a & b)
        elif gate == "NOR":
            result = 1 - (a | b)
        elif gate == "XOR":
            result = a ^ b
        else:
            result = 1 - (a ^ b)

        st.success(f"Output: {result}")
        st.write("Test Status: PASS")

elif page == "Ohm's Law Calculator":
    st.header("Ohm's Law Calculator")

    voltage = st.number_input(
        "Voltage (V)", min_value=0.0, value=5.0
    )

    resistance = st.number_input(
        "Resistance (Ω)", min_value=0.001, value=1000.0
    )

    if st.button("Calculate"):
        current = voltage / resistance
        power = voltage * current

        st.metric("Current", f"{current * 1000:.3f} mA")
        st.metric("Power", f"{power:.4f} W")

elif page == "About":
    st.header("About VERTEX")
    st.write("""
    VERTEX is a virtual electronics laboratory designed
    for students, hobbyists and electronics engineers.

    Main objectives:
    - Explore electronic components.
    - Create circuit connection plans.
    - Test digital logic gates.
    - Calculate electrical parameters.
    - Learn practical electronics.
    """)
    st.caption("VERTEX Electronics Lab | Python Project")
