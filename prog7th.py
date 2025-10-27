import hashlib
import base64
import streamlit as st

# ---------------- Hash Functions ----------------
def compute_hash(text, algo="sha256"):
    h = hashlib.new(algo)
    h.update(text.encode())
    return h.hexdigest()

def compute_file_hash(file, algo="sha256"):
    h = hashlib.new(algo)
    while chunk := file.read(4096):
        h.update(chunk)
    return h.hexdigest()

# ---------------- Normal Function ----------------
def normal_function(x):
    # Simple logic (square a number)
    return x * x

# ---------------- Obfuscated Function ----------------
def obfuscated_function(x):
    # Hidden function logic (square a number, but obfuscated)
    code = """
def hidden_logic(n):
    return n * n
result = hidden_logic(x)
"""
    encoded = base64.b64encode(code.encode()).decode()

    decoded = base64.b64decode(encoded).decode()
    local_vars = {"x": x}
    exec(decoded, {}, local_vars)
    return local_vars["result"]

# ---------------- Streamlit UI ----------------
st.set_page_config(page_title="Hash & Obfuscation Lab", page_icon="🔐", layout="wide")

st.markdown("<h1 style='text-align:center; color:#4CAF50;'>🔐 Data Security Lab - Hashing & Obfuscation</h1>", unsafe_allow_html=True)
st.markdown("---")

# ----------- Section 1: Hash Functions -----------
st.subheader("1️⃣ Hash Functions Demo")

col1, col2 = st.columns(2)

with col1:
    st.markdown("### ✍️ Text Input")
    text = st.text_area("Enter text to hash:")
    algo_text = st.selectbox("Choose Algorithm (Text):", ["md5", "sha1", "sha256", "sha512"], key="algo_text")
    if st.button("Generate Text Hash"):
        if text:
            st.success("✅ Hash generated successfully!")
            st.code(compute_hash(text, algo_text), language="bash")

with col2:
    st.markdown("### 📂 File Input")
    uploaded = st.file_uploader("Upload a file for hashing", type=None)
    algo_file = st.selectbox("Choose Algorithm (File):", ["md5", "sha1", "sha256", "sha512"], key="algo_file")
    if uploaded and st.button("Generate File Hash"):
        uploaded.seek(0)
        st.success("✅ File hash generated successfully!")
        st.code(compute_file_hash(uploaded, algo_file), language="bash")

st.markdown("---")

# ----------- Section 2: Obfuscation -----------
st.subheader("2️⃣ Code Obfuscation Demo")

st.info("Here we demonstrate a **normal function** vs an **obfuscated function** that hides logic.")

col3, col4 = st.columns(2)

with col3:
    st.markdown("### 🔹 Normal Function")
    x = st.number_input("Enter a number:", value=5, key="normal_input")
    if st.button("Run Normal Function"):
        st.write(f"👉 Output: **{normal_function(x)}**")

with col4:
    st.markdown("### 🔸 Obfuscated Function")
    x2 = st.number_input("Enter a number:", value=5, key="obf_input")
    if st.button("Run Obfuscated Function"):
        st.write(f"👉 Output: **{obfuscated_function(x2)}**")

st.markdown("---")
st.caption("🎓 Data Security & Privacy Lab | Hashing + Obfuscation Example")