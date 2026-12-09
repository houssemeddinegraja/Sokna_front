import streamlit as st 
import base64
from datetime import time 
def app():
    st.markdown("""
<style>
/* Make the header visually invisible but functional */
header {
    background: transparent !important;
    box-shadow: none !important;
}

/ Remove Streamlit decorations inside the header /
header [data-testid="stDecoration"] {
    display: none;
}

/ Remove toolbar background but keep hamburger /
header [data-testid="stToolbar"] {
    background: transparent !important;
}

/ Optional: reduce header height impact */
header {
    height: 0px;
}
/* Style text_input container like file uploader */
div[data-testid="stTextInput"] {
    background: rgba(0,0,0,0.5);
    padding: 20px;
    border-radius: 12px;
}

/* Style the input field itself */
div[data-testid="stTextInput"] input {
    background: white !important;
    color: black !important;
    border-radius: 10px;
    padding: 10px;
    font-size: 18px;
}

</style>
""", unsafe_allow_html=True)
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
    
    st.markdown(
    """
    <div style="
        text-align: center;
        color: #ffd166;
        text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
        font-size: 60px;
        font-weight: bold;
    ">
        Adding a new house 
    </div>
    """,
    unsafe_allow_html=True
    )
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
1. Adding photos :
</h1>
""", unsafe_allow_html=True)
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
    /* Make file uploader label bold */
div[data-testid="stFileUploader"] label {
    font-weight: bold !important;
    font-size: 20px;
    color: #ffd166;
}

    
    </style>
    """,
    unsafe_allow_html=True
    )
    images=st.file_uploader("Upload images : ",type=["png","jpg","jpeg","webp"],accept_multiple_files=True)
    if images is not None:
        for image in images:
            st.image(image)
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
2. Price / month :
</h1>
""", unsafe_allow_html=True)
    val =st.text_input("",max_chars=60,label_visibility="collapsed")
    if val:
        if val and not val.isdigit():
            st.markdown("""
                    <div style="background:rgba(255,0,0,0.6);color:white;
                    padding:15px;border-radius:10px;font-size:18px;
                    text-align:center;max-width:70%;margin:auto;">
                    <i>Only numbers allowed .</i>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
                        <div style="background:#ffd166;color:black;
                        padding:10px;border-radius:8px;font-size:16px;
                        text-align:center;font-weight:bold;
                        max-width:50%;margin:auto;">
                        <i>Nice !</i>
                        </div>
                    """, unsafe_allow_html=True)
            print(val)
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
3. Neighborhood safety level :
</h1>
""", unsafe_allow_html=True)
    st.markdown("""
<div style="
    color:white;
    font-weight:bold;
    font-size:20px;
    margin-bottom:5px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
Select a value :
</div>
""", unsafe_allow_html=True)
    safety_level=st.slider("",0 ,10)
    print(safety_level)
    if safety_level:
        if (0<=safety_level<=3):
             st.markdown("""
                    <div style="background:rgba(255,0,0,0.6);color:white;
                    padding:15px;border-radius:10px;font-size:18px;
                    text-align:center;max-width:70%;margin:auto;">
                    <i>Risky !</i>
                    </div>
                """, unsafe_allow_html=True)
        elif (4<=safety_level<=6):
            st.markdown("""
                        <div style="background:#ffd166;color:black;
                        padding:15px;border-radius:10px;font-size:18px;
                        text-align:center;font-weight:bold;
                        max-width:70%;margin:auto;">
                        <i>Average </i>
                        </div>
                    """, unsafe_allow_html=True)
        else:
            st.markdown("""
                        <div style="background:#58D53B;color:black;
                        padding:15px;border-radius:10px;font-size:18px;
                        text-align:center;font-weight:bold;
                        max-width:70%;margin:auto;">
                        <i>Safe ! </i>
                        </div>
                    """, unsafe_allow_html=True)
               
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
4. Number of rooms : 
</h1>
""", unsafe_allow_html=True)
    st.markdown("""
<div style="
    color:white;
    font-weight:bold;
    font-size:20px;
    margin-bottom:5px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
Select a value :
</div>
""", unsafe_allow_html=True)

    nb_rooms=st.slider("",0 ,5)
    print(nb_rooms)
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
5. Owner's or Samsar's Phone : 
</h1>
""", unsafe_allow_html=True)
    number =st.text_input(" ",max_chars=60,label_visibility="collapsed")
    if number:
        if number and not number.isdigit():
            st.markdown("""
                    <div style="background:rgba(255,0,0,0.6);color:white;
                    padding:15px;border-radius:10px;font-size:18px;
                    text-align:center;max-width:70%;margin:auto;">
                    <i>Only numbers are allowed .</i>
                    </div>
                """, unsafe_allow_html=True)
        elif (len(number)!=8):
            st.markdown("""
                    <div style="background:rgba(255,0,0,0.6);color:white;
                    padding:15px;border-radius:10px;font-size:18px;
                    text-align:center;max-width:70%;margin:auto;">
                    <i>This number is invalid.</i>
                    </div>
                """, unsafe_allow_html=True)
        elif(number[0]=="1" or number[0]=="0" or number[0]=="3" or number[0]=="6" or number[0]=="8"):
            st.markdown("""
                    <div style="background:rgba(255,0,0,0.6);color:white;
                    padding:15px;border-radius:10px;font-size:18px;
                    text-align:center;max-width:70%;margin:auto;">
                    <i>This number is invalid.</i>
                    </div>
                """, unsafe_allow_html=True)
        else:
            st.markdown("""
                        <div style="background:#58D53B;color:black;
                        padding:15px;border-radius:10px;font-size:18px;
                        text-align:center;font-weight:bold;
                        max-width:70%;margin:auto;">
                        <i>Thank you !</i>
                        </div>
                    """, unsafe_allow_html=True)
            
    
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
6. Owner availability : 
</h1>
""", unsafe_allow_html=True)
    st.markdown("""
<div style="
    color:white;
    font-weight:bold;
    font-size:20px;
    margin-bottom:5px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
Select a value :
</div>
""", unsafe_allow_html=True)
    disponibility=st.slider("",1 ,10)
    print(disponibility)
    
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
7. Commute time to university : 
</h1>
""", unsafe_allow_html=True)
    st.markdown("""
<div style="
    color:white;
    font-weight:bold;
    font-size:20px;
    margin-bottom:5px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
Select a time :
</div>
""", unsafe_allow_html=True)
    seconds_since_midnight = st.slider(
        "",
        min_value=0,
        max_value=60,
        step=1
    )

    h = seconds_since_midnight // 60
    m = (seconds_since_midnight % 60)
    

    t =time (h, m)
    st.markdown(f"""
<div style="
    background: rgba(0,0,0,0.5);
    color: #ffd166;
    padding: 15px;
    border-radius: 12px;
    font-size: 22px;
    font-weight: bold;
    text-align: center;
    max-width: 70%;
    margin: auto;
    margin-top: 15px;
">
⏰ Selected time : {t.strftime("%H  hour (s) and %M (min)")}
</div>
""", unsafe_allow_html=True)
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    margin-bottom: 15px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
8. Facilities : 
</h1>
""", unsafe_allow_html=True)
    st.markdown("""
<div style="
    color:white;
    font-weight:bold;
    font-size:20px;
    margin-bottom:5px;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
Among the facilities below, what do you have near your apartment ?

</div>
""", unsafe_allow_html=True)
    
    options = ["Supermarket", "Pharmacy", "Restaurant", "Bakery","Drug store","Café"]

    choices = st.multiselect("", options)
    for option in options:
        print(option)
    st.markdown("---")
    st.markdown("""
<h1 style="
    text-align: left;
    color: #ffd166;
    font-size: 32px;
    font-weight: bold;
    text-shadow: 0px 0px 10px rgba(0,0,0, 0.8);
">
9. Leave a comment : 
</h1>
""", unsafe_allow_html=True)
    st.markdown(
        """
        <style>
        .comment-box textarea {
            border-radius: 12px;
            border: 2px solid #040348;
            padding: 12px;
            font-size: 16px;
        }
        </style>
        """,
        unsafe_allow_html=True
    )
    

    description = st.text_area(
        "",
        placeholder="Type in anything you would like to add, every detail is useful :)",
        height=200
    )
    
     
    
   
