import streamlit as st
import base64
def main():
    #---styles
    st.markdown("""
       <style>
     
    header[data-testid="stHeader"] {
        display: none;
    }
    
    /* Remove top padding completely */
    div.block-container {
        padding-top: 0rem !important;
    }
    
    /* Remove space above everything */
    section.main > div {
        padding-top: 0rem !important;
    }
       /* Remove Streamlit default padding and max width */
    div.block-container {
        padding: 0 !important;
        margin: 0 !important;
        max-width: 100% !important;
    }
    /* Also remove padding from main wrapper */
    main {
        padding: 0 !important;
    }
     * {
      margin: 0; 
      padding: 0;
      box-sizing: border-box;
    }
    :root {
      /* Colors */
      --white-color:#fff;
      --dark-color: #252525;
      --primary-color:  #00072D;
      --secondary-color: #ffd166;
      --light-pink-color: #faf4f5;
      --medium-gray-color: #ccc;
    
      /* Font size */
      --font-size-s: 0.9rem;
      --font-size-n: 1rem;
      --font-size-m: 1.12rem;
      --font-size-1: 1.5rem;
      --font-size-x1: 2rem;
      --font-size-xx1: 2.3rem;
    
      /* Font weight */
      --font-weight-normal: 400;
      --font-weight-medium: 500;
      --font-weight-semibold: 600;
      --font-weight-bold: 700;
    
      /* Border radius */
      --border-radius-s: 8px;
      --border-radius-m: 30px;
      --border-radius-circle: 50%;
    
      /* Site max width */
      --site-max-width: 1300px;
    }
    ul{
        list-style: none;
    }
    a{
        text-decoration: none !important;
    }
    button{
        cursor: pointer;
        border: none;
        background-color: none;
        
    }
    header{
        width: 100% !important;
        display: block;
        background: var(--primary-color);
        margin: 0 !important;
        padding: 0 !important;
        
        
    } 
    header .navbar {
        width: 100%;
        display: flex;
        padding: 20px 40px;  /* adjust as you like */
        align-items: center;
        justify-content: space-between;
    }
    
    .navbar .nav-logo .logo-text {
        color: #ffd166 !important;
        text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8) !important;
        font-weight: bold !important;
    }
    
    .navbar .nav-menu {
        display: flex;
        gap: 10px;
    }
    
    .navbar .nav-menu .nav-link {
        padding: 10px 18px !important;
        color: var(--white-color) !important;
        font-size: 20px !important;
        font-weight: bold !important;
        border-radius: var(--border-radius-m) !important;
        transition: 0.3s ease !important;
        
    }
    .navbar .nav-menu .nav-link:hover{
        color: var(--primary-color) !important;
        background: var(--secondary-color) !important;
        
        
    }
    [data-testid="stAppViewContainer"] {
        background-color:  #00072D !important;
    }
    
       
       </style>
    """, unsafe_allow_html=True)
    #---Body
    st.markdown("""
                <header>
    <nav class="navbar">
    <div class="nav-logo">
    <h2 class="logo-text" style="color: #ffd166 !important;">SOKNA</h2>
    </div>
    <ul class="nav-menu">
    <li class="nav-item">
    <a href="?page=register" target="_self" class="nav-link">Sign in</a>
    </li>
    <li class="nav-item">
    <a href="?page=login" target="_self" class="nav-link">Sign up</a>
    </li>
    <li class="nav-item">
    <a href="#" class="nav-link">Contact us</a>
    </li>
    </ul>
    </nav>
    </header>         
                """, unsafe_allow_html=True)


    #uno dos tres cuatro , zumba asiiii

    # 3. Custom CSS (Matching your Login/Add House style)
    hide_st_style = """
                    <style>               
                    .stApp [data-testid="stHeader"] { display: none; }
                    .main .block-container { padding-top: 2rem; }
    
    /* Reusable Gold Glow Text */
                    .gold-glow {
                        color: #FFD700;
                        text-shadow: 0px 0px 15px rgba(255, 255, 255, 0.03);
                        font-weight: bold;
                        text-align: center;
                    }
    
    /* The Container that holds all cards */
            .cards-container {
                text-align: center;
                display: flex;
                gap: 20px;
                
                align-items: stretch; /* This makes all children the same height */
                flex-wrap: wrap;
                margin-bottom: 40px;
            }
    
            .info-card {
        background: rgba(255, 255, 255, 0.03);
        padding: 30px;
        border-radius: 15px;
        border: 1px solid rgba(255, 210, 102, 0.4);
        color: white;
        text-align: center; 
        flex: 1 1 250px; /* GROW to fill space, SHRINK if needed, but BASE size is 250px */
        margin: 0 11px;
        display: flex;
        flex-direction: column;
        justify-content: center;
    }
    
    
            /* This is the rounded-corner rectangle from your sketch */
            .role-badge {
                border: 2px solid #ffd166;
                border-radius: 20px;
                padding: 8px 40px;
                color: #ffd166;
                font-weight: bold;
                text-transform: uppercase;
                background: rgba(255, 209, 102, 0.1);
            }
    
                    /* Button Styling to match your Login page */
                    div.stButton > button {
                        background-color: #ffd166 !important;
                        color: black !important;
                        font-weight: bold !important;
                        font-size: 22px !important;
                        border-radius: 12px !important;
                        width: 100% !important;
                        padding: 15px !important;
                        border: none !important;
                        transition: 0.3s;
                    }
                    div.stButton > button:hover {
                        background-color: #ffc13b !important;
                        box-shadow: 0px 0px 20px rgba(255, 209, 102, 0.6);
                        transform: translateY(-2px);
                    }
                    </style>
                    """
    st.markdown(hide_st_style, unsafe_allow_html=True)
    #vision
    st.markdown("""
            <div style="
            text-align: center;
            color: #ffd166;
            text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
            font-size: 80px;
            font-weight: bold;">Sokna's Vision</div> 
                """,unsafe_allow_html=True)

    def get_base64_image(image_path):
        try:
            with open(image_path, "rb") as img_file:
                return base64.b64encode(img_file.read()).decode()
        except FileNotFoundError:
            return ""

    img_path = "D:/PythonProject/assets/soknaVision.jpg"
    img_base64 = get_base64_image(img_path)
    st.markdown(
            """<div class = "gold-glow"  style="text-align: center; color: #ffc13b; font-size: 25px; margin-bottom: 50px; text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);"><i>University Life is Hard. Finding a Home Shouldn't Be.</i></div>""",
            unsafe_allow_html=True)

    # --- VISION SECTION (FLEXBOX LAYOUT) ---
    st.markdown(f"""
        <style>
        /* Flex Container */
        .vision-flex-container {{
            display: flex;
            text-align: justify;
            align-items: center; 
            justify-content: space-between;
            gap: 40px; 
            margin: 40px auto;
            padding: 0 5%;
            max-width: var(--site-max-width);
        }}

        /* Flex Items */
        .vision-text-box {{
            flex: 1.2; 
            font-size: 23px;
            line-height: 1.6;
            font-style: italic;
            color: #e0e0e0;
        }}

        .vision-image-box {{
            flex: 1; 
        }}

        /* Image Styling */
        .vision-image-box img {{
            width: 110%;
            border-radius: 20px;
            
            object-fit: cover;
        }}

        /* Make it responsive for smaller screens */
        @media (max-width: 800px) {{
            .vision-flex-container {{
                flex-direction: column;
                text-align: center;
            }}
        }}
        </style>

        <div class="vision-flex-container">
            <div class="vision-text-box">
                <p>Traditional rental platforms often overlook the specific realities of student life. 
                Factors such as proximity to campus, flexible leases, and peer-reviewed safety are rarely prioritized.</p>
                <br>
                <p>This application proposes <b>a transparent, student-centered ecosystem where users can make informed 
                housing decisions based on real data and experiences</b>.</p>
            </div>
            <div class="vision-image-box">
                <img src="data:image/jpeg;base64,{img_base64}" alt="Sokna Vision Room">
            </div>
        </div>
        """, unsafe_allow_html=True)
     # 5. App Information Section
    st.markdown("""
            <div style="
            text-align: center;
            color: #ffd166;
            text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
            font-size: 60px;
            font-weight: bold;"> Platform Capabilities</div> 
                """,unsafe_allow_html=True)

    st.markdown("""
            <div class="cards-container">
                <div class="info-card">
                    <h3 style="color: #ffd166; text-align: center;">Verified Listings</h3>
                    <p>Every house in our app is submitted, as well as reviewed by actual students who are able to share their experience with rent.</p>
                </div>
                <div class="info-card">
                    <h3 style="color: #ffd166; text-align: center;">Flexible Search</h3>
                    <p>Navigate a real-life map using interactive pin placing, compare prices, amenities, and commute times to find a home that fits your budget and needs.</p>
                </div>
                <div class="info-card">
                    <h3 style="color: #ffd166;">AI-powered Pricing</h3>
                    <p>Predict the price of any house you search for with the help of our integrated AI prediction tool.</p>
                </div>
            </div>
        """, unsafe_allow_html=True)

    #footer
