import streamlit as st
import base64
def app():

    """st.markdown(
        <style>        
            .stAppHeader.st-emotion-cache-1imcqvs.est0q591 
            {
                visibility:hidden;
            } 
        
        
        </style>      
                
                 , unsafe_allow_html=True
    )"""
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
    
    /* Main Uploader Container */
        div[data-testid="stFileUploader"] {
            background: rgba(0,0,0,0.5);
            padding: 20px;
            border-radius: 12px;
        }
    
        /* 1. Keep Drag and Drop text inside the white box BLACK */
        [data-testid="stFileUploaderDropzone"] * {
            color: black !important;
        }
    
        /* 2. Make the uploaded file name text WHITE */
        [data-testid="stFileUploaderFileName"] {
            color: white !important;
        }
    
        /* 3. Style the buttons (Browse and X) to be Golden with BLACK text/icons */
        div[data-testid="stFileUploader"] button {
            background-color: #ffd166 !important;
            color: black !important;
            border: none !important;
        }
    
        /* Ensure the 'X' icon inside the button is also black */
        div[data-testid="stFileUploader"] svg {
            fill: black !important;
        }
    
        /* Keep the list items (file info) white */
        div[data-testid="stFileUploader"] ul li {
            color: white !important;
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
        font-size: 80px;
        font-weight: bold;
    ">
        My account 
    </div>
    """,
    unsafe_allow_html=True
    )



    def get_base64_image(image_path):
        with open(image_path, "rb") as img:
            return base64.b64encode(img.read()).decode()

    bg_img = get_base64_image("imageblur.jpg")

    st.markdown(
        f"""
        <style>
        .stApp {{
            background-image: url("data:image/webp;base64,{bg_img}");
            background-size: cover;
            background-position: center;
            background-repeat: no-repeat;
        }}
        </style>
        """,
        unsafe_allow_html=True
    )

    st.divider()
    st.subheader("If you want to add a profile picture")

    if "profile_photo" not in st.session_state:
        st.session_state.profile_photo = None

    uploaded_photo = st.file_uploader(
        "Choose a picture from your local files",
        type=["png", "jpg", "jpeg"],
        label_visibility="collapsed"
    )

    if uploaded_photo:
        st.session_state.profile_photo = uploaded_photo.read()
    else:
        # This triggers when the user clicks the 'X' button
        st.session_state.profile_photo = None

    if st.session_state.profile_photo:
        encoded_img = base64.b64encode(st.session_state.profile_photo).decode()
        avatar_html = f"""
        <img src="data:image/png;base64,{encoded_img}"
             style="width:140px;height:140px;border-radius:50%;
             object-fit:cover;border:3px solid #02ab21;">
        """
    else:
        avatar_html = """
        <div style="
            width:140px;
            height:140px;
            border-radius:50%;
            background-color:#222;
            display:flex;
            align-items:center;
            justify-content:center;
            font-size:15px;
            text-align:center;
            color:grey;
            border:3px dashed #555;
        ">
        Profile Picture Preview
        </div>
        """

    st.markdown(
        f"""
        <div style="display:flex;justify-content:center;margin-bottom:20px;">
            {avatar_html}
        </div>
        """,
        unsafe_allow_html=True
    )

    st.divider()

    with st.form("account_form"):
        st.subheader("And if you want to update your information")

        username = st.text_input("Username", value="student123")
        email = st.text_input("Email", value="user@insat.ucar.tn")

        new_password = st.text_input("New password", type="password")
        confirm_password = st.text_input("Confirm new password", type="password")

        submit = st.form_submit_button("Save changes")
    st.markdown(
    """
    <style>
    
    h3 {
        color: #ffd166 !important;
        font-style: italic;
        font-weight: bold;
        text-align: center;
    }
    
    
    label {
        color: #ffd166 !important;
        font-weight: 600;
    }
    </style>
    """,
    unsafe_allow_html=True
    )


    if submit:
        if not username or not email or not new_password or not confirm_password:
            st.markdown("""
                <div style="background:rgba(255,0,0,0.6);color:white;
                padding:15px;border-radius:10px;font-size:18px;
                text-align:center;max-width:70%;margin:auto;">
                <i>Please fill in all fields.</i>
                </div>
            """, unsafe_allow_html=True)

        elif "@insat.ucar.tn" not in email:
            st.markdown("""
                <div style="background:rgba(255,0,0,0.6);color:white;
                padding:15px;border-radius:10px;font-size:18px;
                text-align:center;max-width:70%;margin:auto;">
                <i>Invalid email address(INSAT students specific).</i>
                </div>
            """, unsafe_allow_html=True)

        elif new_password and new_password != confirm_password:
            st.markdown("""
                <div style="background:rgba(255,0,0,0.6);color:white;
                padding:15px;border-radius:10px;font-size:18px;
                text-align:center;max-width:70%;margin:auto;">
                <i>Passwords do not match.</i>
                </div>
            """, unsafe_allow_html=True)

        elif new_password and len(new_password) < 6:
            st.markdown("""
                <div style="background:rgba(255,0,0,0.6);color:white;
                padding:15px;border-radius:10px;font-size:18px;
                text-align:center;max-width:70%;margin:auto;">
                <i>Password must be at least 6 characters.</i>
                </div>
            """, unsafe_allow_html=True)

        else:
            st.markdown("""
                <div style="background:#ffd166;color:black;
                padding:15px;border-radius:10px;font-size:26px;
                text-align:center;font-weight:bold;
                max-width:70%;margin:auto;">
                <i>Account updated successfully !</i>
                </div>
            """, unsafe_allow_html=True)


