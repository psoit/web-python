import random
import streamlit as st

st.set_page_config(page_title="Piškvorky od PSoIT", page_icon="⭕", layout="wide")
SIZE = 10
WIN = 5
DIRECTIONS = ((0, 1), (1, 0), (1, 1), (1, -1))


def winner(board):
    for row in range(SIZE):
        for col in range(SIZE):
            mark = board[row * SIZE + col]
            if not mark:
                continue
            for dr, dc in DIRECTIONS:
                end_row, end_col = row + (WIN - 1) * dr, col + (WIN - 1) * dc
                if 0 <= end_row < SIZE and 0 <= end_col < SIZE and all(
                    board[(row + step * dr) * SIZE + col + step * dc] == mark
                    for step in range(1, WIN)
                ):
                    return mark
    return None


def move_score(board, index, mark):
    row, col = divmod(index, SIZE)
    score = 0
    for dr, dc in DIRECTIONS:
        count = 1
        open_ends = 0
        for sign in (-1, 1):
            r, c = row + sign * dr, col + sign * dc
            while 0 <= r < SIZE and 0 <= c < SIZE and board[r * SIZE + c] == mark:
                count += 1
                r += sign * dr
                c += sign * dc
            if 0 <= r < SIZE and 0 <= c < SIZE and not board[r * SIZE + c]:
                open_ends += 1
        if count >= WIN:
            score += 100000
        elif open_ends:
            score += (10 ** count) * open_ends
    return score


def computer_move(board):
    available = [i for i, cell in enumerate(board) if not cell]
    ranked = [(move_score(board, i, "O"), move_score(board, i, "X"), i) for i in available]
    wins = [i for attack, _, i in ranked if attack >= 100000]
    if wins:
        return random.choice(wins)
    blocks = [i for _, defense, i in ranked if defense >= 100000]
    if blocks:
        return random.choice(blocks)
    if random.random() < 0.15:
        return random.choice(available)
    scores = [(attack + defense * 0.9, i) for attack, defense, i in ranked]
    best = max(score for score, _ in scores)
    return random.choice([i for score, i in scores if score == best])


def play(index):
    board = st.session_state.board
    if board[index] or winner(board) or all(board):
        return
    board[index] = "X"
    if not winner(board) and not all(board):
        board[computer_move(board)] = "O"


def reset():
    st.session_state.board = [""] * (SIZE * SIZE)


if "board" not in st.session_state or len(st.session_state.board) != SIZE * SIZE:
    reset()

st.markdown("""
<style>
[data-testid="stMainBlockContainer"] { max-width: 720px; }
[data-testid="stHorizontalBlock"] {
    gap: 0.25rem;
    flex-wrap: nowrap;
}
[data-testid="stHorizontalBlock"] > [data-testid="stColumn"] {
    flex: 1 1 0;
    width: 0;
    min-width: 0;
}
[data-testid="stHorizontalBlock"] [data-testid="stButton"] button {
    width: 100%;
    aspect-ratio: 1 / 1;
    min-height: 0;
    padding: 0;
    font-size: clamp(0.8rem, 3vw, 1.5rem);
}
@media (max-width: 600px) {
    [data-testid="stMainBlockContainer"] {
        padding-left: 0.5rem;
        padding-right: 0.5rem;
    }
    [data-testid="stHorizontalBlock"] { gap: 0.125rem; }
}
</style>
""", unsafe_allow_html=True)

st.title("⭕ Piškvorky od PSoIT")
st.write("Hraješ za **X**, počítač za **O**. Vyhrává ten, kdo jako první spojí **pět značek** v řadě, sloupci nebo šikmo.")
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

for row in range(SIZE):
    columns = st.columns(SIZE, gap="small")
    for col in range(SIZE):
        index = row * SIZE + col
        columns[col].button(board[index] or "　", key=f"cell_{index}",
                            on_click=play, args=(index,),
                            disabled=bool(board[index]) or bool(result) or all(board),
                            use_container_width=True)

st.button("Nová hra", on_click=reset)
