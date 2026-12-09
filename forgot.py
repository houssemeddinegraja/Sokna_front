import streamlit as st
def main():
    st.set_page_config("Forgotten Password","houselogo1.jpg")

    st.markdown("""
    <style>
    #MainMenu {visibility: hidden;}
    header {visibility: hidden;}
    footer {visibility: hidden;}
    .stApp [data-testid="stHeader"] {display: none;}
    .main .block-container {padding-top: 0rem;}
    </style>
    """, unsafe_allow_html=True)


    st.markdown("""
    <style>
    .stApp {
        background-image: url("https://i.pinimg.com/originals/5e/3a/d1/5e3ad1988efd93a3a86e073e68d3445b.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """, unsafe_allow_html=True)


    st.markdown("""
    <div style="
        text-align: center;
        color: #ffd166;
        text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
        font-size: 90px;
        font-weight: bold;
    ">
        S O K N A
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        text-align: center;
        color: white;
        font-size: 45px;
        font-weight: bold;
    ">
        <i>Forgot password ?</i>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="
        text-align: center;
        color: #ffd166;
        text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
        font-size: 20px;
    ">
        <i>Type your university email address to get a link to recover your account</i>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("""
    <style>
    div[data-testid="stForm"] {
        background: rgba(0,0,0,0.6);
        padding: 30px;
        border-radius: 15px;
        max-width: 500px;
        margin: auto;
    }
    
    div[data-testid="stForm"] label {
        color: #ffd166;
        font-size: 18px;
        font-weight: 600;
    }
    
    div[data-testid="stFormSubmitButton"] > button {
            background-color: #ffd166 !important;
            color: black !important;
            font-weight: bold !important;
            font-size: 20px !important;
            border: none !important;
            border-radius: 10px !important;
            width: 100% !important;
            padding: 10px 15px !important;
            text-transform: none !important; /* Prevents auto-uppercase if present */
        }
        
        div[data-testid="stFormSubmitButton"] > button:hover {
            background-color: #ffc13b !important;
            box-shadow: 0px 10px 15px rgba(255, 209, 102, 0.4);
        }
    </style>
    """, unsafe_allow_html=True)

    # -------------------- FORM --------------------
    with st.form("forgot_password_form"):
        email = st.text_input("Input institutional email address")
        submit = st.form_submit_button("Send the link")

    # -------------------- LOGIC --------------------
    if submit:
        if not email:
            st.markdown("""
            <div style="
                background: rgba(255,0,0,0.6);
                color: white;
                padding: 15px;
                border-radius: 10px;
                font-size: 18px;
                text-align: center;
                max-width: 500px;
                margin: 15px auto;
            ">
            Please enter your email adress.
            </div>
            """, unsafe_allow_html=True)

        elif "@insat.ucar.tn" not in email:
            st.markdown("""
            <div style="
                background: rgba(255,0,0,0.6);
                color: white;
                padding: 15px;
                border-radius: 10px;
                font-size: 18px;
                text-align: center;
                max-width: 500px;
                margin: 15px auto;
            ">
            Invalid email address (INSAT specific)
            </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown("""
            <div style="
                background: #ffd166;
                color: black;
                padding: 15px;
                border-radius: 10px;
                font-size: 22px;
                font-weight: bold;
                text-align: center;
                max-width: 500px;
                margin: 15px auto;
            ">
            📩 Check your email
            </div>
            """, unsafe_allow_html=True)


    st.markdown("""
    <div style="text-align:center;margin-top:25px;">
    <a href="?page=login"  style="color:white;font-size:16px;">
    ← Go back
    </a>
    </div>
    """, unsafe_allow_html=True)
