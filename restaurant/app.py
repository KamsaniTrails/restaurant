import streamlit as st
from dotenv import load_dotenv
import os
from langchain_core.prompts import PromptTemplate
from langchain_groq import ChatGroq

load_dotenv()
api_key = os.getenv("API_KEY")
# LLM
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    api_key=api_key

)

# Restaurant Name Prompt
prompt_template_name = PromptTemplate(
    input_variables=["cuisine"],
    template="""
    I want to open a restaurant for {cuisine} food.
    Suggest exactly ONE fancy restaurant name.
    Return only the restaurant name.
    """
)

# Menu Items Prompt
prompt_menu_items = PromptTemplate(
    input_variables=["restaurant_name"],
    template="""
    Suggest 10 menu items for {restaurant_name}.
    Return only the item names, one per line.
    """
)
#sequentialchain
# | means pipe operator, it takes the o/p of the first chain and feeds it as i/p of the next chain
chain1 = prompt_template_name | llm
chain2 = prompt_menu_items | llm

# Streamlit UI
#browser tab title and icon 
st.set_page_config(
    page_title="Restaurant Generator",
    page_icon="🍽️"
)

st.markdown("""
<style>
.stApp {
    background-color: white;
}

h1, h2, h3, p, label, div {
    color: black;
}
input[type="text"] {
    background-color: #e6e6e6 !important;
    color: black !important;
    border-radius: 8px !important;
    border: 1px solid #ccc !important;
}

/* placeholder */
input[type="text"]::placeholder {
    color: #777 !important;
}

div[data-baseweb="select"] > div {
    background-color: #e6e6e6 !important;
    color: black !important;
}
ul[role="listbox"] {
    background-color: #e6e6e6 !important;
}

ul[role="option"] li {
    color: black !important;
    background-color: #e6e6e6 !important;
}

/* Hover on option */
ul[role="listbox"] li:hover {
    background-color: #d0d0d0 !important;
}

.stButton > button {
    background-color: #4CAF50 !important;  /* green */
    color: white !important;
    border-radius: 8px !important;
    padding: 0.5rem 1rem !important;
    border: none !important;
}


/* Hover effect */
.stButton > button:hover {
    background-color: #45a049 !important;
}
</style>
""", unsafe_allow_html=True)
# Main page heading
st.title("🍽️ AI Restaurant Generator")

# cuisine = st.text_input(
#     "Enter a cuisine",
#     placeholder="Indian, Italian, American..."
# )

cuisine = st.selectbox(
    "Select a Cuisine",
    [
        "Indian",
        "Italian",
        "American",
        "Chinese",
        "Mexican",
        "Japanese",
        "Thai",
        "Korean",
        "French",
        "Mediterranean",
        "Pakistan",
        "Bangladesh",
        "Vietnamese",
        "Caribbean",
        "Greek",
        "Spanish",
        "Turkish",
        "Moroccan",
        "Ethiopian",
        "Brazilian",
        "Peruvian",
        "German",
        "Russian",
        "Lebanese",
        "Indonesian",
        "Filipino",
        "Malaysian",
        "African",
        "Middle Eastern",
        "Fusion",
        "Other"
    ]
)

if st.button("Generate"):

    if cuisine.strip():

        # Restaurant Name
        name_response = chain1.invoke(
            {"cuisine": cuisine}
        )

        restaurant_name = name_response.content.strip()

        # Menu Items
        menu_response = chain2.invoke(
            {"restaurant_name": restaurant_name}
        )

        st.subheader("🏪 Restaurant Name")
        st.success(restaurant_name)

        st.subheader("📋 Menu Items")

        menu_items = [
            item.strip()
            for item in menu_response.content.split("\n")
            if item.strip()
        ]

        for item in menu_items:
            st.write(f" {item}")

    else:
        st.warning("Please enter a cuisine.")