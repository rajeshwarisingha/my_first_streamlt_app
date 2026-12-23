
import streamlit as st

st.set_page_config(
    page_title="Mr. Paragon's Challenge",
    page_icon="💜",
    layout="centered"
)

# -------------------- DESIGN --------------------

st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #DCC6F5, #B8C9F5, #E6D5F7);
}

h1, h2, h3, p, label {
    color: #241044;
}

div.stButton > button {
    background-color: #FFFFFF !important;
    color: #241044 !important;
    border: 2px solid #7B2CBF !important;
    border-radius: 12px !important;
    font-size: 38px !important;
    font-weight: 900 !important;
    height: 100px !important;
}

div.stButton > button:hover {
    background-color: #E9D5FF !important;
    color: #241044 !important;
    border-color: #5A189A !important;
}

.question-box {
    background-color: white;
    color: #241044;
    padding: 18px;
    border-radius: 12px;
    border-left: 6px solid #7B2CBF;
    margin-bottom: 15px;
    font-size: 20px;
    font-weight: bold;
}

.result-box {
    background-color: white;
    color: #5A189A;
    padding: 25px;
    border-radius: 15px;
    text-align: center;
    font-size: 30px;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# -------------------- SESSION STATE --------------------

defaults = {
    "board": [""] * 9,
    "game_over": False,
    "winner": None,
    "level": 1,
    "tic_tac_toe_attempts": 0,
    "quiz_started": False,
    "quiz_index": 0,
    "score": 0,
    "quiz_finished": False,
    "lost": False
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -------------------- TIC TAC TOE LOGIC --------------------

def check_winner():
    board = st.session_state.board

    wins = [
        [0, 1, 2], [3, 4, 5], [6, 7, 8],
        [0, 3, 6], [1, 4, 7], [2, 5, 8],
        [0, 4, 8], [2, 4, 6]
    ]

    for a, b, c in wins:
        if board[a] == board[b] == board[c] != "":
            return board[a]

    if "" not in board:
        return "Draw"

    return None


# HARD COMPUTER

def computer_move():
    board = st.session_state.board

    # Win if possible
    for i in range(9):
        if board[i] == "":
            board[i] = "O"

            if check_winner() == "O":
                return

            board[i] = ""

    # Block player's winning move
    for i in range(9):
        if board[i] == "":
            board[i] = "X"

            if check_winner() == "X":
                board[i] = "O"
                return

            board[i] = ""

    # Prefer centre, corners, then sides
    preferred_moves = [4, 0, 2, 6, 8, 1, 3, 5, 7]

    for i in preferred_moves:
        if board[i] == "":
            board[i] = "O"
            return


# EASY COMPUTER

def easy_computer_move():
    board = st.session_state.board

    easy_moves = [0, 2, 6, 8, 1, 3, 5, 7, 4]

    for i in easy_moves:
        if board[i] == "":
            board[i] = "O"
            return


def reset_board():
    st.session_state.board = [""] * 9
    st.session_state.game_over = False
    st.session_state.winner = None


def player_move(position):
    if st.session_state.board[position] == "":
        st.session_state.board[position] = "X"

        result = check_winner()

        if result:
            st.session_state.game_over = True
            st.session_state.winner = result
            return

        # First attempt: hard computer
        if st.session_state.tic_tac_toe_attempts == 0:
            computer_move()

        # Second attempt onward: easy computer
        else:
            easy_computer_move()

        result = check_winner()

        if result:
            st.session_state.game_over = True
            st.session_state.winner = result


# -------------------- QUESTIONS --------------------

questions = [
    {
        "question": "What is her favourite colour?",
        "options": ["White and Black", "Pink", "Purple", "Blue"],
        "answer": "White and Black"
    },
    {
        "question": "What is her favourite food?",
        "options": ["Pizza", "Chocolate", "Burger", "Ice Cream"],
        "answer": "Chocolate"
    },
    {
        "question": "What is her favourite place?",
        "options": ["Paris", "London", "Hudson River", "New York"],
        "answer": "Hudson River"
    },
    {
        "question": "What is her favourite leisure activity?",
        "options": ["Dancing", "Reading", "Singing", "Painting"],
        "answer": "Reading"
    },
    {
        "question": "What is her favourite movie?",
        "options": [
            "Titanic",
            "Your Name",
            "Whisper of the Heart",
            "Frozen"
        ],
        "answer": "Whisper of the Heart"
    },
    {
        "question": "What is her favourite song?",
        "options": [
            "Perfect",
            "Theher Ja",
            "Until I Found You",
            "Photograph"
        ],
        "answer": "Theher Ja"
    }
]


# -------------------- TITLE --------------------

st.title("💜 Lady Lovelace & Mr. Paragon")
st.markdown("### A little challenge awaits you...")


# ==================================================
# LEVEL 1: TIC TAC TOE
# ==================================================

if st.session_state.level == 1:

    st.header("Level 1: Tic Tac Toe")

    st.write("You are X. The computer is O.")
    st.write("Win to unlock Level 2!")

    if st.session_state.tic_tac_toe_attempts == 0:
        st.caption("Attempt 1: The computer will play strategically.")
    else:
        st.caption("The computer is now playing at an easier level. 💜")

    cols = st.columns(3)

    for i in range(9):
        with cols[i % 3]:
            if st.button(
                st.session_state.board[i]
                if st.session_state.board[i] else " ",
                key=f"cell_{i}",
                disabled=(
                    st.session_state.board[i] != ""
                    or st.session_state.game_over
                ),
                use_container_width=True
            ):
                player_move(i)
                st.rerun()

    if st.session_state.game_over:

        if st.session_state.winner == "X":

            st.success("You won! Level 2 unlocked! 💜")

            if st.button("Go to Level 2"):
                st.session_state.level = 2
                st.rerun()

        elif st.session_state.winner == "O":

            st.error("The computer won! Try again!")

            if st.button("Play Again"):
                st.session_state.tic_tac_toe_attempts += 1
                reset_board()
                st.rerun()

        else:

            st.warning("It's a draw! Try again.")

            if st.button("Try Again"):
                st.session_state.tic_tac_toe_attempts += 1
                reset_board()
                st.rerun()


# ==================================================
# LEVEL 2: QUESTIONS
# ==================================================

elif st.session_state.level == 2:

    st.header("Level 2: How Well Do You Know Her?")

    if not st.session_state.quiz_started:

        st.markdown(
            '<div class="question-box">'
            'Do you think you can win her?'
            '</div>',
            unsafe_allow_html=True
        )

        answer = st.radio(
            "Choose your answer:",
            ["Yes 💜", "No"],
            key="first_question"
        )

        if st.button("Submit"):

            if answer == "Yes 💜":
                st.session_state.quiz_started = True
                st.rerun()

            else:
                st.session_state.lost = True
                st.rerun()

    elif st.session_state.lost:

        st.error("You lost the game! 💔")

    elif not st.session_state.quiz_finished:

        index = st.session_state.quiz_index
        question = questions[index]

        st.progress((index + 1) / len(questions))
        st.write(f"Question {index + 1} of 6")

        st.markdown(
            f'<div class="question-box">'
            f'{question["question"]}'
            f'</div>',
            unsafe_allow_html=True
        )

        with st.form(key=f"question_form_{index}"):

            selected = st.radio(
                "Select your answer:",
                question["options"],
                key=f"answer_{index}"
            )

            submitted = st.form_submit_button("Next")

            if submitted:

                if selected == question["answer"]:
                    st.session_state.score += 1

                st.session_state.quiz_index += 1

                if st.session_state.quiz_index >= len(questions):
                    st.session_state.quiz_finished = True

                st.rerun()


    # -------------------- FINAL RESULT --------------------

    if st.session_state.quiz_finished:

        score = st.session_state.score

        st.header("Your Final Result")
        st.write(f"Your score: {score}/6")

        # ALL SIX ANSWERS MUST BE CORRECT

        if score == 6:

            st.markdown(
                '<div class="result-box">'
                'YOU TWO ARE A PERFECT MATCH 💜'
                '</div>',
                unsafe_allow_html=True
            )

            st.balloons()

        else:

            st.markdown(
                '<div class="result-box">'
                'BETTER LUCK NEXT TIME 💔'
                '</div>',
                unsafe_allow_html=True
            )


    # -------------------- RESTART --------------------

    if st.session_state.quiz_finished or st.session_state.lost:

        if st.button("Play Again 🔄"):

            for key in list(st.session_state.keys()):
                del st.session_state[key]

            st.rerun()


# -------------------- FOOTER --------------------

st.divider()
st.caption("Made with 💜 for Lady Lovelace & Mr. Paragon")
