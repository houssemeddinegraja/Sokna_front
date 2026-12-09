# app.py
import streamlit as st
st.set_page_config("Sokna Registration", "assets/houselogo1.jpg")
hide_st_style = """
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
.main .block-container {
    padding-top: 0rem;
}
a:hover {
    color: #ffd166 !important;
    text-shadow: 0px 0px 10px rgba(255, 209, 102, 0.8);
    transition: 0.3s;
}
</style>
"""

st.markdown(hide_st_style, unsafe_allow_html=True)

# Router: read query params and import the page module that provides main()
params = st.query_params

# CHANGE: Default to "landing" instead of "register"
page = params.get("page", "landing")

if page == "landing":
    import landing1 as landing
    landing.main()   # We will set this up in Step 2
elif page == "register":
    import registration as reg
    reg.main()
elif page == "login":
    import login as login
    login.main()
elif page == "forgot":
    import forgot as forgot
    forgot.main()
else:
    st.write("There's no page here, bro.")
