import streamlit as st
import pandas as pd

# --- Simulation Function (Deterministic, CSV-driven) ---
def simulate_virus(attribute_data, num_systems, initial_state):
    # Initialize system states
    systems = [initial_state] + ["Healthy"] * (num_systems - 1)
    infection_history = []
    affected_files = []

    # Process each step
    for step in sorted(attribute_data["step"].unique()):
        step_data = attribute_data[attribute_data["step"] == step]

        # Go through each system
        for idx, row in step_data.iterrows():
            system_id = int(row["system_id"]) - 1
            cpu = row["cpu"]
            files_changed = row["files_changed"]
            anomaly = row["anomaly"]

            # Spread & Infection Rules
            if systems[system_id] == "Infected":
                # Mark the file as affected
                affected_files.append({
                    "step": step,
                    "system_id": system_id + 1,
                    "file": f"File_{step}"
                })

            if systems[system_id] == "Healthy":
                # Infection possible if another system is infected
                if "Infected" in systems and (cpu > 60 or files_changed > 5 or anomaly > 0.7):
                    systems[system_id] = "Infected"
                # Or becomes defended if attributes are very high
                elif cpu > 80 or files_changed > 8 or anomaly > 0.8:
                    systems[system_id] = "Defended"

            elif systems[system_id] == "Infected":
                # Recovery detection
                if cpu < 50 and anomaly < 0.5:
                    systems[system_id] = "Defended"

        # Save state at this step
        infection_history.append((step, systems.copy()))

    return systems, infection_history, affected_files


# --- Streamlit UI ---
st.title("🦠 Virus Simulation Tool (Deterministic, Attribute-Based from CSV)")

# --- Upload CSV ---
st.header("📂 Upload Attribute Data (CSV)")
uploaded_file = st.file_uploader("Upload CSV with columns: step, system_id, cpu, files_changed, anomaly", type=["csv"])

# --- Simulation Setup ---
st.header("⚙️ Simulation Setup")
num_systems = st.number_input("Total Systems in Network:", 2, 50, 3)
initial_state = st.selectbox("Initial State of First System:", ["Healthy", "Infected", "Defended"])

# --- Action Buttons ---
st.header("▶️ Run Simulation")
run_button = st.button("Run Deterministic Simulation")
reset_button = st.button("Reset Simulation")

# --- Run Logic ---
if run_button and uploaded_file is not None:
    # Read CSV
    df = pd.read_csv(uploaded_file)

    # Validate columns
    required_cols = {"step", "system_id", "cpu", "files_changed", "anomaly"}
    if not required_cols.issubset(df.columns):
        st.error(f"CSV must contain columns: {required_cols}")
    else:
        systems, history, affected_files = simulate_virus(df, num_systems, initial_state)
        st.session_state.results = (systems, history, affected_files)
        st.success("✅ Deterministic Simulation Completed!")

if reset_button:
    st.session_state.clear()
    st.rerun()

# --- Results Section ---
st.header("📊 Simulation Results")

if "results" in st.session_state:
    systems, history, affected_files = st.session_state.results

    # Final System States
    st.subheader("Final System States")
    result_table = {"System": list(range(1, len(systems) + 1)), "State": systems}
    st.table(result_table)

    # Infection Timeline
    st.subheader("Infection Timeline")
    for step, state in history:
        st.text(f"Step {step}: {state}")

    # Affected Files
    st.subheader("📂 Affected Files")
    if affected_files:
        df = pd.DataFrame(affected_files)
        st.table(df)
        st.write(f"**Total Affected Files:** {len(df)}")
        # Allow download as CSV
        csv = df.to_csv(index=False).encode("utf-8")
        st.download_button("📥 Download Affected Files CSV", csv, "affected_files.csv", "text/csv")
    else:
        st.info("✅ No files were affected in this simulation.")

else:
    st.info("⚠️ No results yet. Please upload a CSV and run the simulation.")
