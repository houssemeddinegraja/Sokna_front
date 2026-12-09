import streamlit as st
from streamlit_option_menu import option_menu
st.set_page_config("Sokna Registration","houselogo2.png")

import about, account, home, addhouse

st.set_page_config(
    page_title="SOKNA",
initial_sidebar_state="expanded"
)

# main.py
st.markdown("""
<style>
#MainMenu {visibility: hidden;}
footer {visibility: hidden;}
header {background: transparent;}
</style>
""", unsafe_allow_html=True)


class MultiApp:
    def __init__(self):
        self.apps = []

    def add_app(self, title, function):
        self.apps.append({
            "title": title,
            "function": function
        })

    def run(self):

        st.markdown(
            """
            <style>
            [data-testid="stSidebar"] {
                background-color: #00072D;
            }

            [data-testid="stSidebar"] > div:first-child {
                padding-top: 20px;
            }
            </style>
            """,
            unsafe_allow_html=True
        )

        with st.sidebar:
            app = option_menu(
                menu_title="SOKNA",
                options=["Home", "Account", "Add house", "About"],
                icons=[
                    "house-fill",
                    "person-circle",
                    "plus-square-fill",
                    "info-circle-fill"
                ],
                menu_icon="house-door",
                default_index=0,
                styles={
                    "container":{
                        "background-color":"#030444"
                    },
                    "icon": {
                        "color": "white",
                        "font-size": "22px"
                    },
                    "nav-link": {
                        "color": "white",
                        "font-size": "20px",
                        "margin-bottom": "14px",
                        "border-radius": "1px",
                        "padding": "12px"
                    },
                    "nav-link-selected": {
                        "background-color": "#ffd166",
                        "color": "#050770",
                        "icon":{
                            "color": "#050770"
                        }
                    }
                }
            )


        
        if app == 'Home':
            home.app()
        elif app == 'Account':
            account.app()
        elif app == 'Add house':
            addhouse.app()
        elif app == 'About':
            about.app()


app = MultiApp()
app.run()

