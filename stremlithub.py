import streamlit as st

# 1. Page Configuration
st.set_page_config(page_title="Streamlit App Portfolio", layout="wide")

# 🎨 LIGHT SIDEBAR TINT: Clean separation without distraction
# Choose one color below. Currently using a very soft, professional ice-blue/grey (#F0F4F8).
# Alternative ideas: Soft green (#F0FDFC) or warm cream (#FDFBF7)
st.markdown("""
    <style>
    [data-testid="stSidebar"] {
        background-color: #F0F4F8 !important; 
        border-right: 1px solid #E2E8F0 !important;
    }
    </style>
""", unsafe_allow_html=True)

# 2. Main Page Headers
st.title("🚀 My Streamlit App Portfolio")
st.write("Welcome! Use the navigation menu in the sidebar to filter through my projects.")
st.divider()

# 3. Sidebar Radio Setup (Back to clean, standard look)
st.sidebar.header("🎯 Navigation Menu")

selected_section = st.sidebar.radio(
    "Choose a domain to view:",
    options=[
        "✨ Show All Apps",
        "🔍 MultiModal, LLMs",
        "🔍 Clustering & Anomaly Detection",
        "💬 Natural Language Processing (NLP)",
        "🤖 Core Machine Learning Applications"
    ]
)

# ==========================================
# SECTION 1: MultiModal AI Models
# ==========================================
if selected_section == "✨ Show All Apps" or selected_section == "🔍 MultiModal, LLMs":
    st.header("🔍 1. MultiModal, LLMs (Trained on Kaggle GPUs, hosted on Hugging Face)")
    col1,col2  = st.columns(2)

    with col1:
        st.subheader("📊 MultiModal — Vision & NLP Fusion")
        # st.write("MultiModal — Vision & NLP Fusion")
        st.write("[visit below apps here.](https://huggingface.co/spaces/mlkash/prakash_multi_modal_hub)")
        st.write("-Detect 'Object on the Ground from Satellite Image' (Vision Modal)")        
        st.write("-Predict 'Pet Adoption Speed' (vision+NLP Fusion)")
        st.write("-Detect 'Fire Accident smoke' (Vision Modal)")
        st.write("-Detect 'Garbage on desk' (Vision Modal)")


    with col2:
        st.subheader("⚠️ Mulit-Lingual Language Models for NLP")
        # st.write("Identify outliers, fraud, and unusual patterns in your datasets.")
        st.write("[visit below apps here.](https://huggingface.co/spaces/mlkash/prakash_multi_lingual_lm_hub)")
        # st.write("[Predict 'Ratings from Review', 'User Age range from his Tweet', 'Thai Sentiment analysis'](https://huggingface.co/spaces/mlkash/prakash_multi_lingual_lm_hub)")  
        st.write("-Detect 'LLM Prompt Attack Type'")
        st.write("-Predict 'Ratings from Review'")
        st.write("-Predict 'User Age range from their Tweet'")
        st.write("-Thai Sentiment analysis")        
    

    st.divider()

# ==========================================
# SECTION 2: Unsupervised Learning & Analytics
# ==========================================
if selected_section == "✨ Show All Apps" or selected_section == "🔍 Clustering & Anomaly Detection":
    st.header("🔍 2. Clustering & Anomaly Detection")
    col1, col2 = st.columns(2)

    with col1:
        st.subheader("📊 Clustering Models")
        st.write("Group data points based on feature similarities.")
        st.write("[Predict planets around distant stars (1000 features)](https://cluster-models-bpxk8zdtcqtyezzwizuwm3.streamlit.app/)")
        st.write("[Predict clusters of elite football players, based on their tactical strengths](https://cluster-models-iazhi6jbtfbcrdzfnbzr47.streamlit.app/)")

    with col2:
        st.subheader("⚠️ Anomaly Detection")
        st.write("Identify outliers, fraud, and unusual patterns in your datasets.")
        st.write("[Predict Anomaly in Electric Generators (Sensor data,200 features)](https://anomaly-models-yu2agjtx8arhmgfudhkcwq.streamlit.app/)")

    st.divider()

# ==========================================
# SECTION 3: Natural Language Processing (NLP)
# ==========================================
if selected_section == "✨ Show All Apps" or selected_section == "💬 Natural Language Processing (NLP)":
    st.header("💬 3. Natural Language Processing (NLP)")
    col3, col4, col5 = st.columns(3)

    with col3:
        st.subheader("🧠 NLP (Classification + Regression)")
        st.write("Combined pipeline generating both labels and numeric scores from text inputs.")
        st.write("[Predict Bacterial Activity and Intensity](https://multilablenlpml-nqkw3usmpytiwhygvhjmv6.streamlit.app/)")    

    with col4:
        st.subheader("🏷️ NLP (Classification)")
        st.write("Text analysis tasks like sentiment detection or spam filtering.")
        st.write("[Predict AI Generated Text](https://nlpmodels-ata24gzcgrjkrilbdchams.streamlit.app/)")
        st.write("[Predict Item Category From Description(Russian Lanuguage)](https://nlpmodels-fixbdrlivnwktov2fz9lht.streamlit.app/)")
        st.write("[Detect LLM Prompt Attack type](https://nlpmodels-nmqhqfsp5l2ttsbuu7bqnd.streamlit.app/)")

    with col5:
        st.subheader("📈 NLP (Regression)")
        st.write("Predict continuous values from text (e.g., essay grading scores).")
        st.write("[Predict Popularity Score of Restaurant Dishes](https://nlpmodels-qifvkusydvegbbxocpfzdd.streamlit.app/)")



    st.divider()

# ==========================================
# SECTION 4: Standard Machine Learning
# ==========================================
if selected_section == "✨ Show All Apps" or selected_section == "🤖 Core Machine Learning Applications":
    st.header("🤖 4. Core Machine Learning Applications")
    col6, col7, col8 = st.columns(3)

    with col6:
        st.subheader("⚡ Classification + Regression")
        st.write("Dual-purpose models executing multi-task predictions simultaneously.")
        st.write("[Predict store island (clustering), tool type (classification), and price (regression)](https://multilableclassicml-8xp79eepkdo7mgcev4xmxn.streamlit.app/)")    

    with col7:
        st.subheader("🎯 Classification")
        st.write("Predict distinct categories and labels (e.g., Churn,Risk, Default prediction).")
        #st.link_button("Open Metabolic Risk App", "https://metabolic-risk-prediction-x4h7gs5mbur39jzxsuyvue.streamlit.app/")
        st.write("[Predict Metabolic Risk of a Person](https://metabolic-risk-prediction-x4h7gs5mbur39jzxsuyvue.streamlit.app/)")
        st.write("[Predict Insurance Cross Selling](https://interactive-kaggle-model-eptw3t5d59mzbazywvzeqk.streamlit.app/)")


    with col8:
        st.subheader("📉 Regression")
        st.write("Predict numbers and continuous trends (e.g., Sales, Pricing forecast).")
        #st.link_button("Open 'Bank Operational Cost per month' App", "https://kaggle-models-pjf6kck2czs57f2t5be2ah.streamlit.app/")
        st.write("[Predict Bank Operational Cost per month](https://kaggle-models-pjf6kck2czs57f2t5be2ah.streamlit.app/)")
        #st.link_button("Open 'Predict Satellite Position' App", "https://interactive-kaggle-models-2w8lgffwwyalwvkcb4egsg.streamlit.app/")
        st.write("[Predict Satellite Position](https://interactive-kaggle-models-2w8lgffwwyalwvkcb4egsg.streamlit.app/)")



    st.divider()
