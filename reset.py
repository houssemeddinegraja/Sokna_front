import streamlit as st

#def main():
st.set_page_config("Sokna Password Reset", "houselogo1.jpg")

# Custom CSS to hide the header and the top padding
hide_st_style = """
            <style>
            #MainMenu {visibility: hidden;}
            header {visibility: hidden;}
            footer {visibility: hidden;}
            .stApp [data-testid="stHeader"] {
                display: none;
            }
            /* Optional: This removes the padding at the top so your background fills the space */
            .main .block-container {
                padding-top: 0rem;
            }
            /* Add this to your existing hide_st_style block */
            a:hover {
                color: #ffd166 !important;
                text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
                transition: 0.3s;
            }
            </style>
            """
st.markdown(hide_st_style, unsafe_allow_html=True)

st.markdown(
    """
    <style>
    /* Form container */
    div[data-testid="stForm"] {
        background: rgba(0,0,0,0.6);
        padding: 30px;
        border-radius: 15px;
        max-width: 500px;
        margin: auto;
    }

    /* Center everything */
    div[data-testid="stForm"] > div {
        align-items: center;
    }

    /* Inputs */
    div[data-testid="stForm"] input {
        border-radius: 10px;
    }

    /* Button */
    /* Target the submit button inside the form */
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

/* Optional: Add a hover effect so it feels interactive */
div[data-testid="stFormSubmitButton"] > button:hover {
    background-color: #ffc13b !important;
    box-shadow: 0px 10px 15px rgba(255, 209, 102, 0.4);
}

    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <div style="
        text-align: center;
        color: #ffd166;
        text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
        font-size: 100px;
        font-weight: bold;
    ">
        S O K N A
    </div>
    """,
    unsafe_allow_html=True
)
st.markdown(
    """
    <style>
    /* Labels inside the form */
    div[data-testid="stForm"] label {
        color: #ffd166;
        font-size: 18px;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown(
    """
    <style>
    .stApp {
        background-image: url("https://i.pinimg.com/originals/5e/3a/d1/5e3ad1988efd93a3a86e073e68d3445b.jpg");
        background-size: cover;
        background-position: center;
        background-repeat: no-repeat;
    }
    </style>
    """,
    unsafe_allow_html=True
)

st.markdown("""
      <div style="
        text-align: center;
        color: white;
        font-size: 50px;
        font-weight: bold;
    ">
        <i>Reset Your Password</i>
        </div>
""", unsafe_allow_html=True)

with st.form("pass_reset"):
    new_pass = st.text_input("Create a new password", type="password")
    pass_ver = st.text_input("Verify that password", type="password")
    button = st.form_submit_button("Validate")

    if button:
        if not new_pass or not pass_ver:
            st.markdown("""<div style="
                        background: rgba(255,0,0,0.6);
                        color: white;
                        padding: 15px 15px;
                        border-radius: 10px;
                        font-size: 20px;
                        display: block;
                        margin: 10px auto;
                        text-align: center;
                        max-width: 70%;
                    ">
                <i>Please fill all fields</i>
                </div>""", unsafe_allow_html=True)
        elif new_pass == pass_ver:
            st.markdown(
                """
                <div style="
                    background: #ffd166;
                    color: black;
                    padding: 15px 15px;
                    border-radius: 10px;
                    font-size: 23px;
                    display: block;
                    margin: 10px auto;
                    text-align: center;
                    max-width: 70%;
                ">
                    <i>New Password Created !</i>
                </div>
                """,
                unsafe_allow_html=True
            )
        else:
            st.markdown("""
                        <div style="
                                background: rgba(255,0,0,0.6);
                                color: white;
                                padding: 15px 15px;
                                border-radius: 10px;
                                font-size: 20px;
                                display: block;
                                margin: 10px auto;
                                text-align: center;
                                max-width: 70%;
                            ">
                        <i>Passwords don't match</i>
                        </div>""", unsafe_allow_html=True)

st.markdown("""
    <div style="text-align: center;
    color: white;
    font-size: 20px;">
    <b><a href="?page=login" target="_self">Once you're done, go back to the login page and proceed</a></b>
    </div>
    """, unsafe_allow_html=True)