import random
import streamlit as st

st.set_page_config(page_title="Piškvorky", page_icon="⭕")

LINES = ((0, 1, 2), (3, 4, 5), (6, 7, 8), (0, 3, 6),
         (1, 4, 7), (2, 5, 8), (0, 4, 8), (2, 4, 6))


def winner(board):
    for a, b, c in LINES:
        if board[a] and board[a] == board[b] == board[c]:
            return board[a]
    return None


def minimax(board, computer_turn):
    result = winner(board)
    if result:
        return 1 if result == "O" else -1
    available = [i for i, cell in enumerate(board) if not cell]
    if not available:
        return 0
    scores = []
    for i in available:
        board[i] = "O" if computer_turn else "X"
        scores.append(minimax(board, not computer_turn))
        board[i] = ""
    return max(scores) if computer_turn else min(scores)


def computer_move(board):
    choices = []
    for i, cell in enumerate(board):
        if not cell:
            board[i] = "O"
            score = minimax(board, False)
            board[i] = ""
            choices.append((score, i))
    # Občas zvolí náhodný tah, takže ho lze porazit.
    if random.random() < 0.35:
        return random.choice([i for _, i in choices])
    best = max(score for score, _ in choices)
    return random.choice([i for score, i in choices if score == best])


def play(index):
    board = st.session_state.board
    if board[index] or winner(board) or all(board):
        return
    board[index] = "X"
    if not winner(board) and not all(board):
        board[computer_move(board)] = "O"


def reset():
    st.session_state.board = [""] * 9


if "board" not in st.session_state:
    reset()

st.title("⭕ Piškvorky")
st.write("Hraješ za **X**, počítač za **O**. Vyhrává ten, kdo jako první spojí tři značky v řadě.")
board = st.session_state.board
result = winner(board)
if result == "X":
    st.success("Vyhráváš! 🎉")
elif result == "O":
    st.error("Vyhrál počítač. Zkus to znovu!")
elif all(board):
    st.info("Remíza! 🤝")
else:
    st.info("Jsi na tahu. Klikni na prázdné políčko.")

for row in range(3):
    columns = st.columns(3)
    for col in range(3):
        index = row * 3 + col
        columns[col].button(board[index] or "　", key=f"cell_{index}",
                            on_click=play, args=(index,),
                            disabled=bool(board[index]) or bool(result) or all(board),
                            use_container_width=True)

st.button("Nová hra", on_click=reset)
