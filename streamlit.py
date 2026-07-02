import streamlit as st
import requests

# FastAPI backend ka URL
API_URL = "https://car-prediction-app-6eox.onrender.com"

# 🎨 Page Config - Wide layout aur premium title
st.set_page_config(page_title="Premium Car Predictor", page_icon="🚘", layout="wide")

# 💅 Custom CSS for better button styling and headers
st.markdown("""
    <style>
    .stButton>button {
        width: 100%;
        background-color: #ff4b4b;
        color: white;
        font-size: 18px;
        font-weight: bold;
        border-radius: 8px;
        padding: 10px;
        border: none;
    }
    .stButton>button:hover {
        background-color: #ff3333;
        color: white;
        border: none;
    }
    .main-header {
        font-size: 2.8rem;
        color: #ff4b4b;
        font-weight: 800;
        text-align: center;
        margin-bottom: -10px;
    }
    .sub-header {
        text-align: center;
        font-size: 1.1rem;
        color: #666;
        margin-bottom: 40px;
    }
    </style>
""", unsafe_allow_html=True)

# 🏆 Header Section
st.markdown('<p class="main-header">🚘 AI Car Price Predictor</p>', unsafe_allow_html=True)
st.markdown('<p class="sub-header">Get an accurate, data-driven valuation for your used car in seconds.</p>', unsafe_allow_html=True)
st.divider()

# 📐 Layout design - Left side Form, Right side Result
col1, padding, col2 = st.columns([1.2, 0.1, 0.8])

with col1:
    st.subheader("📝 Enter Car Specifications")
    with st.form("prediction_form", border=True):
        
        # Car Name
        car_name = st.text_input("🏷️ Car Model Name (e.g., ritz, swift, city)", value="ritz")
        
        st.markdown("#### 📊 Core Details")
        c1, c2, c3 = st.columns(3)
        with c1:
            year = st.number_input("📅 Mfg. Year", min_value=1990, max_value=2024, step=1, value=2014)
        with c2:
            present_price = st.number_input("💰 Showroom Price (₹ Lakhs)", min_value=0.0, value=5.59, step=0.1, format="%.2f")
        with c3:
            kms_driven = st.number_input("🛣️ Kms Driven", min_value=0, value=27000, step=1000)
            
        st.markdown("#### ⚙️ Engine & History")
        c4, c5, c6, c7 = st.columns(4)
        with c4:
            fuel_type = st.selectbox("⛽ Fuel", ["Petrol", "Diesel", "CNG"])
        with c5:
            transmission = st.selectbox("🕹️ Gearbox", ["Manual", "Automatic"])
        with c6:
            seller_type = st.selectbox("🤝 Seller", ["Dealer", "Individual"])
        with c7:
            owner = st.selectbox("👤 Owners", [0, 1, 2, 3])

        st.markdown("<br>", unsafe_allow_html=True)
        submit_button = st.form_submit_button("🚀 Calculate Estimated Price")

with col2:
    st.subheader("💡 Estimated Valuation")
    
    # Right side par result dikhane ke liye logic
    if submit_button:
        # LOGIC UNTOUCHED - Same as before
        payload = {
            "Car_Name": car_name,
            "year": str(year),
            "Present_Price": present_price,
            "Kms_Driven": kms_driven,
            "Fuel_Type": fuel_type,
            "Seller_Type": seller_type,
            "Transmission": transmission,
            "Owner": owner
        }
        
        try:
            with st.spinner("Analyzing market trends and car condition..."):
                # ✅ CHANGE YAHAN KIYA HAI - Line 65
                response = requests.post(f"{API_URL}/predict", json=payload)
                
            if response.status_code == 200:
                result = response.json()
                price = result.get("predicted_price") 
                
                # 🌟 Streamlit Metric format me result (Bahot professional lagta hai)
                st.metric(label="Predicted Resale Value", value=f"₹ {price:.2f} Lakhs", delta="Based on current market data")
                st.success("🎉 Analysis Complete!")
                st.balloons()
                
            else:
                st.error(f"Validation Error {response.status_code}: Please check your inputs.")
                st.json(response.json()) 
                
        except requests.exceptions.ConnectionError:
            st.error("🚨 Backend server (FastAPI) is offline. Please ensure uvicorn is running.")
    else:
        # Default empty state jab app pehli baar open ho
        st.info("👈 Fill out the details on the left panel and click '**Calculate Estimated Price**' to see the AI valuation here.")
        
        # Ek sleek placeholder image app ko visually appealing banane ke liye
        st.image("https://images.unsplash.com/photo-1552519507-da3b142c6e3d?ixlib=rb-4.0.3&auto=format&fit=crop&w=800&q=80", use_container_width=True)
