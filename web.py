import streamlit as st
import pickle
import numpy as np

# Load model
model = pickle.load(open("heart_disease_model.pkl", "rb"))

# Custom CSS for elegant and cozy design
st.markdown("""
<style>
    /* Main background and container styling */
    .main {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        padding: 0;
    }
    
    .block-container {
        background: rgba(255, 255, 255, 0.95);
        border-radius: 20px;
        padding: 2rem;
        margin: 1rem;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
        backdrop-filter: blur(10px);
    }
    
    /* Header styling */
    .main-header {
        text-align: center;
        padding: 2rem 0;
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        border-radius: 15px;
        margin-bottom: 2rem;
        color: white;
        box-shadow: 0 10px 30px rgba(79, 172, 254, 0.3);
    }
    
    .sub-header {
        text-align: center;
        padding: 1.5rem 0;
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        border-radius: 15px;
        margin-bottom: 2rem;
        color: white;
        box-shadow: 0 8px 25px rgba(250, 112, 154, 0.3);
    }
    
    /* Button styling */
    .stButton > button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.75rem 2rem;
        font-weight: 600;
        font-size: 1.1rem;
        box-shadow: 0 8px 20px rgba(102, 126, 234, 0.3);
        transition: all 0.3s ease;
        width: 100%;
        margin: 1rem 0;
    }
    
    .stButton > button:hover {
        transform: translateY(-2px);
        box-shadow: 0 12px 25px rgba(102, 126, 234, 0.4);
    }
    
    /* Input field styling */
    .stNumberInput > div > div > input,
    .stSelectbox > div > div > div {
        background: rgba(255, 255, 255, 0.8);
        border: 2px solid #e1e8ed;
        border-radius: 12px;
        padding: 0.75rem;
        transition: all 0.3s ease;
    }
    
    .stNumberInput > div > div > input:focus,
    .stSelectbox > div > div > div:focus {
        border-color: #667eea;
        box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
    }
    
    /* Card-like containers for input groups */
    .input-card {
        background: rgba(255, 255, 255, 0.7);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        border: 1px solid rgba(102, 126, 234, 0.2);
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.05);
    }
    
    /* Success and error message styling */
    .success-card {
        background: linear-gradient(135deg, #4facfe 0%, #00f2fe 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        text-align: center;
        box-shadow: 0 8px 25px rgba(79, 172, 254, 0.3);
    }
    
    .error-card {
        background: linear-gradient(135deg, #fa709a 0%, #fee140 100%);
        color: white;
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        text-align: center;
        box-shadow: 0 8px 25px rgba(250, 112, 154, 0.3);
    }
    
    /* Suggestion cards */
    .suggestion-card {
        background: linear-gradient(135deg, #a8edea 0%, #fed6e3 100%);
        padding: 1.5rem;
        border-radius: 15px;
        margin: 1rem 0;
        box-shadow: 0 5px 15px rgba(0, 0, 0, 0.1);
    }
    
    /* Navigation styling */
    .nav-button {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        border: none;
        border-radius: 25px;
        padding: 0.5rem 1.5rem;
        font-weight: 500;
        cursor: pointer;
        margin: 0.5rem;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
    }
    
    /* Hide default streamlit styling */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Welcome card styling */
    .welcome-card {
        background: rgba(255, 255, 255, 0.9);
        padding: 3rem 2rem;
        border-radius: 20px;
        text-align: center;
        margin: 2rem 0;
        box-shadow: 0 15px 35px rgba(0, 0, 0, 0.1);
    }
    
    .welcome-text {
        font-size: 1.2rem;
        line-height: 1.8;
        color: #555;
        margin: 1rem 0;
    }
    
    .feature-highlight {
        background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
        color: white;
        padding: 1rem;
        border-radius: 10px;
        margin: 0.5rem;
        display: inline-block;
        font-weight: 500;
        box-shadow: 0 5px 15px rgba(102, 126, 234, 0.3);
    }
</style>
""", unsafe_allow_html=True)

st.set_page_config(
    page_title="Heart Disease Diagnostic Tool", 
    page_icon="🫀", 
    layout="centered",
    initial_sidebar_state="collapsed"
)

# Initialize session state
if "page" not in st.session_state:
    st.session_state.page = "welcome"
if "diagnosis" not in st.session_state:
    st.session_state.diagnosis = None
if "input_data" not in st.session_state:
    st.session_state.input_data = None

# Page Navigation Functions
def go_to_inputs():
    st.session_state.page = "inputs"
    st.rerun()

def go_to_results():
    st.session_state.page = "results"
    st.rerun()

def go_to_suggestions():
    st.session_state.page = "suggestions"
    st.rerun()

def go_home():
    st.session_state.page = "welcome"
    st.session_state.diagnosis = None
    st.session_state.input_data = None
    st.rerun()

# WELCOME PAGE
if st.session_state.page == "welcome":
    st.markdown('<div class="main-header"><h1>🫀 Heart Disease Diagnostic Assistant</h1></div>', unsafe_allow_html=True)
    
    st.markdown("""
    <div class="welcome-card">
        <h2 style="color: #667eea; margin-bottom: 1rem;">Welcome to Your Virtual Cardiologist</h2>
        <div class="welcome-text">
            This advanced diagnostic tool uses <strong>machine learning</strong> to assess your heart disease risk 
            based on comprehensive health indicators. Get professional-grade insights in minutes.
        </div>
        <br>
        <div style="margin: 2rem 0;">
            <div class="feature-highlight">🧠 AI-Powered Analysis</div>
            <div class="feature-highlight">📊 Comprehensive Assessment</div>
            <div class="feature-highlight">🩺 Professional Insights</div>
        </div>
        <div class="welcome-text" style="margin-top: 2rem; font-size: 0.95rem; color: #777;">
            <em>⚠️ This tool provides educational insights and is not a substitute for professional medical advice.</em>
        </div>
    </div>
    """, unsafe_allow_html=True)
    
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        if st.button("🚀 Start Your Health Assessment", key="start_btn"):
            go_to_inputs()

# INPUT PAGE
elif st.session_state.page == "inputs":
    st.markdown('<div class="sub-header"><h2>📋 Patient Health Assessment</h2><p>Please provide your health information for accurate analysis</p></div>', unsafe_allow_html=True)
    
    # Basic Information Section
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    st.markdown("### 👤 Basic Information")
    col1, col2 = st.columns(2)
    with col1:
        age = st.number_input("**Age**", min_value=1, max_value=120, value=50, key="age")
    with col2:
        sex = st.selectbox("**Gender**", ["Male", "Female"], key="sex")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Symptoms Section
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    st.markdown("### 💓 Chest Pain & Symptoms")
    cp = st.selectbox("**Chest Pain Type**", 
                      ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"], 
                      key="cp")
    exang = st.selectbox("**Exercise Induced Angina**", ["No", "Yes"], key="exang")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Vital Signs Section
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    st.markdown("### 🩸 Vital Signs & Blood Work")
    col1, col2 = st.columns(2)
    with col1:
        trestbps = st.number_input("**Resting Blood Pressure** (mm Hg)", 
                                   min_value=80, max_value=200, value=120, key="trestbps")
        chol = st.number_input("**Serum Cholesterol** (mg/dl)", 
                               min_value=100, max_value=600, value=240, key="chol")
        thalach = st.number_input("**Max Heart Rate Achieved**", 
                                  min_value=60, max_value=220, value=150, key="thalach")
    with col2:
        fbs = st.selectbox("**Fasting Blood Sugar > 120 mg/dl**", ["No", "Yes"], key="fbs")
        oldpeak = st.number_input("**ST Depression (Oldpeak)**", 
                                  min_value=0.0, max_value=10.0, step=0.1, value=0.0, key="oldpeak")
        slope = st.selectbox("**Slope of Peak Exercise ST**", 
                             ["Upsloping", "Flat", "Downsloping"], key="slope")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Clinical Tests Section
    st.markdown('<div class="input-card">', unsafe_allow_html=True)
    st.markdown("### 🔬 Clinical Test Results")
    col1, col2 = st.columns(2)
    with col1:
        restecg = st.selectbox("**Resting ECG Results**", 
                               ["Normal", "ST-T abnormality", "Left ventricular hypertrophy"], key="restecg")
        ca = st.selectbox("**Number of Major Vessels Colored**", [0, 1, 2, 3], key="ca")
    with col2:
        thal = st.selectbox("**Thalassemia**", 
                            ["Normal", "Fixed Defect", "Reversible Defect"], key="thal")
    st.markdown('</div>', unsafe_allow_html=True)
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("🏠 Back to Home", key="home_btn"):
            go_home()
    
    with col3:
        if st.button("🔬 Analyze My Health", key="predict_btn"):
            # Process input data (same logic as original)
            cp_options = ["Typical Angina", "Atypical Angina", "Non-anginal Pain", "Asymptomatic"]
            restecg_options = ["Normal", "ST-T abnormality", "Left ventricular hypertrophy"]
            slope_options = ["Upsloping", "Flat", "Downsloping"]
            thal_options = ["Normal", "Fixed Defect", "Reversible Defect"]
            
            input_data = np.array([[  
                age,
                1 if sex == "Male" else 0,
                cp_options.index(cp),
                trestbps,
                chol,
                1 if fbs == "Yes" else 0,
                restecg_options.index(restecg),
                thalach,
                1 if exang == "Yes" else 0,
                oldpeak,
                slope_options.index(slope),
                ca,
                thal_options.index(thal)
            ]])
            
            st.session_state.input_data = input_data
            result = model.predict(input_data)[0]
            st.session_state.diagnosis = result
            go_to_results()

# RESULTS PAGE
elif st.session_state.page == "results":
    st.markdown('<div class="sub-header"><h2>🩺 Diagnostic Results</h2><p>Your health assessment is complete</p></div>', unsafe_allow_html=True)
    
    if st.session_state.diagnosis is not None:
        if st.session_state.diagnosis == 1:
            st.markdown("""
            <div class="error-card">
                <h2>🔴 High Risk Detected</h2>
                <h3>You may be at high risk of heart disease</h3>
                <p style="margin-top: 1rem; font-size: 1.1rem;">
                    Our analysis indicates elevated risk factors that require immediate attention.
                    Please consult with a healthcare professional as soon as possible.
                </p>
            </div>
            """, unsafe_allow_html=True)
        else:
            st.markdown("""
            <div class="success-card">
                <h2>🟢 Low Risk Assessment</h2>
                <h3>No significant signs of heart disease detected</h3>
                <p style="margin-top: 1rem; font-size: 1.1rem;">
                    Your current health indicators suggest a lower risk for heart disease.
                    Continue maintaining your healthy lifestyle!
                </p>
            </div>
            """, unsafe_allow_html=True)
        
        st.markdown("""
        <div style="background: rgba(255, 193, 7, 0.1); padding: 1rem; border-radius: 10px; 
                    border-left: 4px solid #ffc107; margin: 1rem 0;">
            <strong>⚠️ Important Disclaimer:</strong> This tool provides educational insights based on statistical models 
            and is not a substitute for professional medical advice, diagnosis, or treatment.
        </div>
        """, unsafe_allow_html=True)
        
        # Navigation buttons
        col1, col2, col3 = st.columns([1, 2, 1])
        with col1:
            if st.button("🏠 New Assessment", key="new_assessment"):
                go_home()
        
        #with col3:
            #if st.button("📋 View Recommendations", key="suggestions_btn"):
                #st.session_state.page = "suggestions"
                #st.rerun()

# SUGGESTIONS PAGE
elif st.session_state.page == "suggestions":
    st.markdown('<div class="sub-header"><h2>📚 Personalized Health Recommendations</h2><p>Expert guidance based on your assessment</p></div>', unsafe_allow_html=True)
    
    if st.session_state.diagnosis == 1:
        st.markdown("""
        <div class="suggestion-card">
            <h3 style="color: #d63384; margin-bottom: 1rem;">🚨 High Priority Recommendations</h3>
            
            <div style="margin: 1rem 0; padding: 1rem; background: rgba(220, 53, 69, 0.1); border-radius: 8px;">
                <h4>🏥 Immediate Medical Attention</h4>
                <ul>
                    <li><strong>Book a comprehensive cardiac evaluation</strong> (ECG, echocardiogram, stress test)</li>
                    <li><strong>Consult a cardiologist</strong> within 1-2 weeks</li>
                    <li><strong>Complete lipid panel and cardiac biomarkers</strong></li>
                </ul>
            </div>
            
            <div style="margin: 1rem 0; padding: 1rem; background: rgba(25, 135, 84, 0.1); border-radius: 8px;">
                <h4>🥗 Lifestyle Modifications</h4>
                <ul>
                    <li><strong>Adopt a Mediterranean or DASH diet</strong> - rich in vegetables, lean proteins, whole grains</li>
                    <li><strong>Start gentle exercise</strong> - 30 minutes of walking daily (with doctor's clearance)</li>
                    <li><strong>Monitor vital signs weekly</strong> - blood pressure, heart rate, blood sugar</li>
                    <li><strong>Stress management</strong> - meditation, deep breathing, adequate sleep (7-8 hours)</li>
                </ul>
            </div>
            
            <div style="margin: 1rem 0; padding: 1rem; background: rgba(255, 193, 7, 0.1); border-radius: 8px;">
                <h4>⚠️ What to Avoid</h4>
                <ul>
                    <li>Heavy physical exertion without medical clearance</li>
                    <li>High-sodium, processed foods</li>
                    <li>Smoking and excessive alcohol consumption</li>
                    <li>Ignoring symptoms like chest pain or shortness of breath</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
    else:
        st.markdown("""
        <div class="suggestion-card">
            <h3 style="color: #198754; margin-bottom: 1rem;">💚 Preventive Health Recommendations</h3>
            
            <div style="margin: 1rem 0; padding: 1rem; background: rgba(25, 135, 84, 0.1); border-radius: 8px;">
                <h4>🎯 Maintain Your Heart Health</h4>
                <ul>
                    <li><strong>Continue heart-healthy habits</strong> - balanced diet, regular exercise</li>
                    <li><strong>Regular health screenings</strong> - annual check-ups, especially if over 40</li>
                    <li><strong>Stay physically active</strong> - aim for 150 minutes of moderate exercise weekly</li>
                    <li><strong>Stress management</strong> - practice relaxation techniques, maintain work-life balance</li>
                </ul>
            </div>
            
            <div style="margin: 1rem 0; padding: 1rem; background: rgba(13, 110, 253, 0.1); border-radius: 8px;">
                <h4>🌟 Optimization Tips</h4>
                <ul>
                    <li><strong>Nutrition focus</strong> - plenty of fruits, vegetables, whole grains, lean proteins</li>
                    <li><strong>Hydration</strong> - drink adequate water, limit sugary beverages</li>
                    <li><strong>Quality sleep</strong> - maintain consistent sleep schedule (7-8 hours nightly)</li>
                    <li><strong>Social connections</strong> - maintain strong relationships and community involvement</li>
                </ul>
            </div>
            
            <div style="margin: 1rem 0; padding: 1rem; background: rgba(102, 16, 242, 0.1); border-radius: 8px;">
                <h4>📅 Monitoring Schedule</h4>
                <ul>
                    <li>Reassess heart health every 6-12 months</li>
                    <li>Monitor blood pressure monthly if you have risk factors</li>
                    <li>Annual cholesterol screening</li>
                    <li>Stay updated with preventive care guidelines</li>
                </ul>
            </div>
        </div>
        """, unsafe_allow_html=True)
    
    # Navigation buttons
    col1, col2, col3 = st.columns([1, 2, 1])
    with col1:
        if st.button("⬅️ Back to Results", key="back_to_results"):
            st.session_state.page = "results"
            st.rerun()
    
    with col3:
        if st.button("🏠 New Assessment", key="home_from_suggestions"):
            go_home()