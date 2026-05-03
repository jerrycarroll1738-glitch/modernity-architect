import streamlit as st

# Application Layout and Historical Aesthetic Styling
st.set_page_config(page_title="The Modernity Architect", page_icon="📜", layout="centered")

# CSS: Professional Serif Typography and High-Contrast Ink
st.markdown("""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=IM+Fell+English+SC&family=Lustria&display=swap');

    .stApp {
        background-color: #fdf5e6;
        color: #2c1e1a !important;
        font-family: 'Lustria', serif;
    }
    
    h1 {
        font-family: 'IM Fell English SC', serif;
        color: #3e2723 !important;
        text-align: center;
        font-size: 3.5rem !important;
        border-bottom: 2px solid #5d4037;
    }

    h2, h3 {
        font-family: 'IM Fell English SC', serif;
        color: #4e342e !important;
        border-bottom: 1px solid #d7ccc8;
    }

    p, span, label, .stMarkdown {
        color: #2c1e1a !important;
        line-height: 1.6;
    }

    .stButton>button {
        background-color: #5d4037 !important;
        color: #ffffff !important;
        font-family: 'IM Fell English SC', serif;
        font-size: 1.1rem;
        border-radius: 4px;
        border: 1px solid #3e2723;
    }

    section[data-testid="stSidebar"] {
        background-color: #f5eedf !important;
        border-right: 1px solid #d7ccc8;
    }
    </style>
    """, unsafe_allow_html=True)

if 'current_q' not in st.session_state:
    st.session_state.current_q = 0

def next_question():
    st.session_state.current_q += 1

def reset_questions():
    st.session_state.current_q = 0

st.title("📜 The Modernity Architect")
st.markdown("<div style='text-align: center; font-style: italic;'>Interactive Examination of Modern Political Theory</div>", unsafe_allow_html=True)
st.markdown(f"<div style='text-align: center; font-weight: bold;'>Gerald Carroll | POLI 303 Final Project</div>", unsafe_allow_html=True)
st.divider()

module = st.sidebar.selectbox("Choose a Thinker:", 
                             ["Introduction", "1. Michel de Montaigne", "2. Théodore de Bèze", "3. James Harrington"],
                             on_change=reset_questions)

if module == "Introduction":
    st.header("Project Overview")
    st.write("""
    This lesson explores the shift from traditional authority to modern governance. 
    By interacting with these thinkers, you will uncover the foundations of skepticism, 
    the right to resist tyranny, and the material basis of republican power.
    """)
    st.info("👈 Use the sidebar to select a thinker and begin.")

elif module == "1. Michel de Montaigne":
    st.header("Module 1: Michel de Montaigne")
    st.markdown("**THE BIG PICTURE:** Montaigne’s project was to challenge European ethnocentrism by arguing that 'barbarism' is often just a label for what is unfamiliar.")
    
    questions = [
        {"q": "Q1: Should we label unfamiliar customs 'barbaric'?", "a": "No", 
         "reading": "Of Cannibals", "page": "185", "quote": "each man calls barbarism whatever is not his own practice."},
        {"q": "Q2: Are Europeans inherently more 'reasonable' than the indigenous peoples of the Americas?", "a": "No", 
         "reading": "Of Cannibals", "page": "189", "quote": "We may well call these people barbarians, in respect to the rules of reason, but not in respect to ourselves."},
        {"q": "Q3: Is human curiosity greater than our capacity to truly understand?", "a": "Yes", 
         "reading": "Of Cannibals", "page": "182", "quote": "I am afraid we have eyes bigger than our bellies, and more curiosity than capacity."},
        {"q": "Q4: Is it virtuous to disturb the peace of others just to settle your own conscience?", "a": "No", 
         "reading": "Of Freedom of Conscience", "page": "506", "quote": "It is a very great industry... to be willing to settle one's conscience by the disturbance of others."},
        {"q": "Q5: Does forced conversion succeed in changing internal conviction?", "a": "No", 
         "reading": "Of Freedom of Conscience", "page": "507", "quote": "It has no other effect than to make them obstinate... and to sharpen their zeal."}
    ]
    
    if st.session_state.current_q < 5:
        curr = questions[st.session_state.current_q]
        st.subheader(f"Question {st.session_state.current_q + 1} of 5")
        ans = st.radio(curr['q'], ["Yes", "No"], key=f"m_{st.session_state.current_q}")
        if st.button("Submit Answer"):
            if ans == curr['a']:
                st.success(f"**CORRECT.**")
                st.markdown(f"**Reading Source:** Michel de Montaigne, *{curr['reading']}* (p. {curr['page']})")
                st.markdown(f"**Textual Evidence:** \"{curr['quote']}\"")
                st.button("Next Question", on_click=next_question)
            else:
                st.error("INCORRECT. Montaigne warns against judging by habit rather than reason.")
    else:
        st.balloons()
        st.success("Montaigne Module Complete!")
        if st.button("Reset Module"): reset_questions()

elif module == "2. Théodore de Bèze":
    st.header("Module 2: Théodore de Bèze")
    st.markdown("**THE BIG PICTURE:** Bèze’s project was to establish a legal and moral basis for resisting rulers who violate their contractual duties to the people.")
    
    questions = [
        {"q": "Q1: Were magistrates created solely for their own power?", "a": "No", 
         "reading": "The Right of Magistrates", "page": "103", "quote": "Peoples were not created for the sake of magistrates, but on the contrary, magistrates for the sake of peoples."},
        {"q": "Q2: Did the community of people exist before the magistrate was instituted?", "a": "Yes", 
         "reading": "The Right of Magistrates", "page": "104", "quote": "The people exist before the magistrate... therefore the people are not created for the magistrate."},
        {"q": "Q3: Does a mutual obligation exist between a King and his officers?", "a": "Yes", 
         "reading": "The Right of Magistrates", "page": "110", "quote": "No one will deny that there is a mutual obligation between the King and the officers of the kingdom."},
        {"q": "Q4: Can a prince be 'unmade' if he violates the conditions of his rule?", "a": "Yes", 
         "reading": "The Right of Magistrates", "page": "124", "quote": "those who have the power to make him, have also the power to unmake him."},
        {"q": "Q5: Is a ruler who ignores the law and public welfare considered a tyrant?", "a": "Yes", 
         "reading": "The Right of Magistrates", "page": "128", "quote": "A tyrant is he who... governs contrary to the laws and the public welfare."}
    ]

    if st.session_state.current_q < 5:
        curr = questions[st.session_state.current_q]
        st.subheader(f"Question {st.session_state.current_q + 1} of 5")
        ans = st.radio(curr['q'], ["Yes", "No"], key=f"b_{st.session_state.current_q}")
        if st.button("Submit Answer"):
            if ans == curr['a']:
                st.success(f"**CORRECT.**")
                st.markdown(f"**Reading Source:** Théodore de Bèze, *{curr['reading']}* (p. {curr['page']})")
                st.markdown(f"**Textual Evidence:** \"{curr['quote']}\"")
                st.button("Next Question", on_click=next_question)
            else:
                st.error("INCORRECT. Authority in Bèze's view is a conditional contract.")
    else:
        st.balloons()
        st.success("Bèze Module Complete!")
        if st.button("Reset Module"): reset_questions()

elif module == "3. James Harrington":
    st.header("Module 3: James Harrington")
    st.markdown("**THE BIG PICTURE:** Harrington’s project was to prove that political stability depends on the distribution of property matching the distribution of power.")
    
    questions = [
        {"q": "Q1: Does the distribution of land determine the nature of a state?", "a": "Yes", 
         "reading": "The Commonwealth of Oceana", "page": "11", "quote": "As is the proportion or balance of dominion or property in land, such is the nature of the empire."},
        {"q": "Q2: Is an empire a commonwealth if the whole people are the landlords?", "a": "Yes", 
         "reading": "The Commonwealth of Oceana", "page": "13", "quote": "If the whole people be landlords... the empire is a commonwealth."},
        {"q": "Q3: Is government an art based on the foundation of common right?", "a": "Yes", 
         "reading": "The Commonwealth of Oceana", "page": "8", "quote": "Government is an art whereby a civil society of men is instituted and preserved upon the foundation of common right."},
        {"q": "Q4: Does the balance of property dictate the power of an army?", "a": "Yes", 
         "reading": "The Art of Lawgiving", "page": "605", "quote": "An army is a beast that has a great belly and must be fed... this will come to the balance of property."},
        {"q": "Q5: Is equality of power derived from equality of estates?", "a": "Yes", 
         "reading": "The Commonwealth of Oceana", "page": "15", "quote": "Equality of estates causes equality of power, and equality of power is the liberty of the commonwealth."}
    ]

    if st.session_state.current_q < 5:
        curr = questions[st.session_state.current_q]
        st.subheader(f"Question {st.session_state.current_q + 1} of 5")
        ans = st.radio(curr['q'], ["Yes", "No"], key=f"h_{st.session_state.current_q}")
        if st.button("Submit Answer"):
            if ans == curr['a']:
                st.success(f"**CORRECT.**")
                st.markdown(f"**Reading Source:** James Harrington, *{curr['reading']}* (p. {curr['page']})")
                st.markdown(f"**Textual Evidence:** \"{curr['quote']}\"")
                st.button("Next Question", on_click=next_question)
            else:
                st.error("INCORRECT. Harrington maintains that 'power follows property'.")
    else:
        st.balloons()
        st.success("Harrington Module Complete!")
        if st.button("Reset Module"): reset_questions()