import streamlit as st
import requests
from streamlit_lottie import st_lottie

# --- 1. CONFIG & STYLE ---
st.set_page_config(page_title="StudySpark AI", page_icon="🦉", layout="centered")

def load_lottieurl(url: str):
    try:
        r = requests.get(url, timeout=2)
        if r.status_code == 200:
            return r.json()
    except:
        return None
    return None

st.markdown("""
    <style>
    .stApp { background-color: #FFFFFF; }
    .stButton>button {
        background-color: #58CC02;
        color: white;
        border-radius: 15px;
        border-bottom: 5px solid #46A302;
        font-weight: bold;
        padding: 15px;
        font-size: 18px;
        width: 100%;
        border: none;
    }
    .otieno-card {
        background-color: #F7F7F7;
        padding: 25px;
        border-radius: 20px;
        border: 2px solid #E5E5E5;
        color: #3C3C3C;
    }
    </style>
""", unsafe_allow_html=True)

# --- 2. SIDEBAR ---
with st.sidebar:
    st.title("🏆 Progress")
    st.metric(label="Daily Streak", value="1 Day", delta="🔥")
    st.progress(20)
    st.write("---")
    debug_mode = st.checkbox("Show Technical Errors")

# 3. HEADER 
col1, col2 = st.columns([1, 4])
with col1:
    lottie_owl = load_lottieurl("https://lottie.host/81729606-538a-449e-990a-11504936357d/Oit6D8s9Jv.json")
    if lottie_owl:
        st_lottie(lottie_owl, height=120, key="owl_mascot")
    else:
        st.markdown("<h1 style='font-size: 80px; margin:0;'>🦉</h1>", unsafe_allow_html=True)

with col2:
    st.title("StudySpark")
    st.write("Jambo! I am **Otieno**. Ready to master Math?")

# --- 4. THE UPDATED REQUEST LOGIC ---
question = st.text_input("", placeholder="Ask me a math question...")

if st.button("CHECK ANSWER"):
    if question:
        with st.spinner("Otieno is consulting the KLB Textbooks..."):
            try:
                # UPDATED: Using 127.0.0.1 
                # Increased timeout to 120s because Llama 3 on CPU can be slow
                BACKEND_URL = "http://127.0.0.1:8000/ask-tutor"
                payload = {"question": question, "subject": "math"}
                
               # Increased timeout to 300 seconds (5 minutes) 
                # Local CPU inference can be very slow on the first run
                response = requests.post(
                    "http://127.0.0.1:8000/ask-tutor", 
                    json={"question": question, "subject": "math"}, 
                    timeout=300 
                )
                
                if response.status_code == 200:
                    data = response.json()
                    st.balloons()
                    st.markdown(f"""
                        <div class="otieno-card">
                            <h2 style='color: #58CC02; margin-top:0;'>🦉 Otieno's Lesson:</h2>
                            <p style='font-size: 18px;'>{data['answer']}</p>
                        </div>
                    """, unsafe_allow_html=True)
                else:
                    st.error(f"Backend Error: Received Status {response.status_code}")
                    if debug_mode:
                        st.code(response.text)

            except requests.exceptions.ConnectionError:
                st.error("🚨 Connection Failed! Otieno cannot find the Backend.")
                st.info("Check if Terminal 1 (Uvicorn) is still running at http://127.0.0.1:8000")
            except Exception as e:
                st.error("An unexpected error occurred.")
                if debug_mode:
                    st.exception(e)
    else:
        st.warning("Please type a question first!")