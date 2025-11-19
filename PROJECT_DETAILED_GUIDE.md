# Chess Game AI – Deep Dive

This document explains every relevant file, class, and function inside the repository. Each section includes annotated code snippets so you can understand the flow without jumping back and forth between files.

---

## 1. How to Run the Project

```powershell
# Create/activate venv (if not already)
python -m venv venv
.\venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Launch the game
python playchess.py
```

Choose either **VS AI** or **2 PLAYER** on the start screen.

---

## 2. Directory Overview

````text
chess-game-AI-project/
├── playchess.py            # Main GUI + orchestration
├── board/                  # Board data structures & rule helpers
│   ├── chessboard.py       # Builds the 8x8 Tile grid
│   ├── move.py             # Check, pin, en passant, castling logic
│   └── tile.py             # Minimal Tile container
├── pieces/                 # One file per chess piece
├── player/                 # AI implementation (Minimax + pruning)
├── chessart/               # Piece sprites
└── HOW_IT_WORKS.md         # Existing conceptual explanation
````

---

## 3. `playchess.py` – Frontend + Game Loop

### 3.1 Initialization and Theme

```python
import pygame
from board.chessboard import board
from board.move import move
from player.AI import AI

pygame.init()
gamedisplay = pygame.display.set_mode((800, 800))
pygame.display.set_caption("Chess Game - AI Edition")
clock = pygame.time.Clock()

chessBoard = board()
chessBoard.createboard()
movex = move()
ai = AI()
```

This file pulls together every module: it renders the board, captures input, and decides whether to call human move handlers or `AI.evaluate`.

### 3.2 Menu + Buttons

```python
def draw_button(surface, x, y, width, height, text, text_rect, base_color, hover_color, mouse_pos):
    button_rect = pygame.Rect(x, y, width, height)
    is_hover = button_rect.collidepoint(mouse_pos)
    if is_hover:
        draw_gradient_rect(surface, hover_color, base_color, [x, y, width, height])
        pygame.draw.rect(surface, TEXT_WHITE, [x, y, width, height], 3)
    else:
        draw_gradient_rect(surface, base_color, hover_color, [x, y, width, height])
        pygame.draw.rect(surface, TEXT_WHITE, [x, y, width, height], 2)
    surface.blit(text, text_rect)
    return button_rect, is_hover
```

The main menu loop draws the gradient background, shows two buttons (`VS AI`, `2 PLAYER`), and sets `saki` based on which rectangle receives a click.

### 3.3 Board Rendering

```python
def drawchesspieces():
    allTiles.clear()
    allpieces.clear()
    pygame.draw.rect(gamedisplay, DARK_BG, [0, 0, 800, 800])

    for rows in range(8):
        for column in range(8):
            color = BOARD_LIGHT if (rows + column) % 2 == 0 else BOARD_DARK
            square(xpos, ypos, width, height, color)

            if rows == 7:
                coord_text = small_font.render(str(column + 1), True, TEXT_DARK if (rows + column) % 2 == 0 else TEXT_WHITE)
                gamedisplay.blit(coord_text, (xpos + width - 20, ypos + height - 20))
            if column == 0:
                coord_text = small_font.render(chr(97 + rows), True, TEXT_DARK if (rows + column) % 2 == 0 else TEXT_WHITE)
                gamedisplay.blit(coord_text, (xpos + 5, ypos + 5))

            if chessBoard.gameTiles[rows][column].pieceonTile.tostring() != "-":
                img = pygame.image.load("./chessart/" + ...)
                img = pygame.transform.scale(img, (100, 100))
                allpieces.append([img, [xpos, ypos], chessBoard.gameTiles[rows][column].pieceonTile])
```

`allTiles` keeps the last board overlay (useful for highlighting moves), while `allpieces` stores `[Surface, (x, y), pieceRef]` so they can be blitted each frame.

### 3.4 Interaction Flow

1. **First click** – locate the selected piece, fetch raw moves via `piece.legalmoveb`, then call `movex.pinnedb/pinnedw` to filter moves that would expose the king.
2. **Highlight** – move targets get green overlays (empty squares get a dot, capture squares get a red border).
3. **Second click** – if the clicked square matches one of the legal moves, the board is updated, special moves are checked (en passant, castling, promotion), and control flips to the other player (or AI).

### 3.5 AI Hook

```python
if saki == 'ai':
    ...
    if turn % 2 == 1 and not promotion:   # Black (AI) turn
        sc = copy.deepcopy(chessBoard.gameTiles)
        y, x, fx, fy = ai.evaluate(sc)
        chessBoard.gameTiles = ai.move(chessBoard.gameTiles, y, x, fx, fy)
        drawchesspieces()
```

The deep copy `sc` allows the AI to analyse moves without mutating the live board. Once the best move is returned, `ai.move` applies it to the real `gameTiles`.

---

## 4. `board/` Package

### 4.1 `tile.py`

```python
class Tile:
    pieceonTile = None
    tileCorrdinate = None

    def __init__(self, coordinate, piece):
        self.tileCorrdinate = coordinate
        self.pieceonTile = piece
```

Each tile is just a coordinate + piece wrapper.

### 4.2 `chessboard.py`

```python
class board:
    gameTiles = [[0 for x in range(8)] for y in range(8)]

    def createboard(self):
        for rows in range(8):
            for column in range(8):
                self.gameTiles[rows][column] = Tile(count, nullpiece())
                count += 1

            # After a row is initialised with nullpieces, overwrite the first two
            # and last two ranks with actual chess pieces.
            self.gameTiles[0][0] = Tile(0, rook("Black", 0))
            ...
```

`gameTiles[row][col]` is referenced across *every* module, so understanding this 8×8 matrix is crucial.

---

## 5. `pieces/` Package

Every file shares the same shape:

```python
class rook(piece):
    def tostring(self):
        return 'R' if self.alliance == "Black" else "r"

    def calculatecoordinates(self):
        a = self.position / 8
        b = self.position % 8
        return [math.floor(a), b]

    def legalmoveb(self, gameTiles):
        legalmoves = []
        x, y = self.calculatecoordinates()
        # explore until blocked by board edge or own piece
```

Highlights:

* **Pawns (`pawn.py`)** – track `self.enpassant` so `move.py` can tell whether an adjacent pawn can be captured en passant.
* **Rooks & Kings** – expose a `.moved` boolean so castling logic can check whether either has moved before.
* **Null pieces** – `nullpiece.tostring()` returns `"-"` and `alliance = None`, making it easy to detect empties.

---

## 6. `board/move.py` – Rule Engine

Key helpers inspect and mutate the board temporarily to make sure the king is never left in check.

```python
def checkb(self, gametiles):
    king_pos = locate('K')
    for m in range(8):
        for k in range(8):
            if gametiles[m][k].pieceonTile.alliance == 'White':
                moves = gametiles[m][k].pieceonTile.legalmoveb(gametiles)
                if [king_row, king_col] in moves:
                    return ["checked", [m, k]]
    return ["notchecked"]
```

```python
def movesifcheckedb(self, gametiles):
    for each black piece:
        for each candidate move:
            simulate move (swap tiles, drop `nullpiece`)
            if self.checkb(...) == "notchecked":
                append to legal list
            undo simulation
```

Additional helpers:

* `pinnedw/pinnedb` – remove moves that would expose your own king.
* `castlingw/castlingb` – verify zero movement and empty in-between squares.
* `enpassantb` – detect when the special capture is available.

---

## 7. `player/AI.py` – Minimax + Alpha-Beta Pruning

### 7.1 Entry Point

```python
def evaluate(self, gametiles):
    tp.clear()                      # global move store
    self.minimax(gametiles, 3, -1e9, 1e9, False)
    # tp now contains all depth-3 optimal moves for Black
    return random.choice(tp)[0:4]
```

### 7.2 Minimax Core

```python
def minimax(self, gametiles, depth, alpha, beta, player):
    if depth == 0 or self.checkmate(gametiles) or self.stalemate(gametiles, player):
        return self.calculateb(gametiles)

    if not player:          # Black / AI → minimise
        minEval = +inf
        moves = self.eva(gametiles, player)[0]
        for move in moves:
            mts = gametiles[move[2]][move[3]].pieceonTile
            gametiles = self.move(... move ...)
            evalk = self.minimax(gametiles, depth-1, alpha, beta, True)
            minEval = min(minEval, evalk)
            beta = min(beta, evalk)
            gametiles = self.revmove(... mts ...)
            if beta <= alpha:
                break
        return minEval
    else:                   # White / human → maximise
        ...
```

The AI looks three ply deep (its move + player response + AI reply). Alpha-beta pruning (`alpha`, `beta`) chops away branches that cannot influence the final decision.

### 7.3 Evaluation Function

```python
piece_values = {
    'P': -100, 'N': -320, 'B': -330, 'R': -500, 'Q': -900, 'K': -20000,
    'p': 100,  'n': 320,  'b': 330,  'r': 500,  'q': 900,  'k': 20000
}

if piece_str in ['Q', 'q', 'R', 'r', 'B', 'b', 'N', 'n']:
    moves = gametiles[y][x].pieceonTile.legalmoveb(gametiles)
    if moves is not None:
        value += len(moves) * (10 if piece_str.islower() else -10)
```

Black pieces are negative, White pieces are positive. Mobility bonuses (+/-10 per available move) and king placement bonuses are also applied.

### 7.4 Move Simulation

* `move()` – apply a black move, update rook/king `.moved`, handle promotions.
* `movew()` – white move analogue.
* `revmove()` – undo any simulated move so the next branch can start from a clean board.

---

## 8. Putting It All Together – Move Flow

1. **User clicks a square** → `playchess.py` grabs `(x, y)` and finds the corresponding piece.
2. **Generate moves** → `piece.legalmoveb` produces raw options.
3. **Filter pins / check responses** → `board/move.py` ensures the king stays safe.
4. **Highlight target squares** → stored in `moves`; UI draws overlays.
5. **Second click** → if the destination is in `moves`, update `gameTiles`, handle promotions/castling/en-passant, and redraw.
6. **AI turn?** → `AI.evaluate(copy of gameTiles)` runs Minimax and applies the best move.
7. **Loop** until `move.checkmate(...)` or `stalemate(...)` triggers the end screen.

---

## 9. Quick Reference Table

| Area             | File(s)                 | Responsibility                                  |
|------------------|-------------------------|-------------------------------------------------|
| UI + loop        | `playchess.py`          | Rendering, input, calling AI / rules            |
| Board state      | `board/chessboard.py`   | Builds and exposes the 8×8 `gameTiles` matrix   |
| Tiles            | `board/tile.py`         | Lightweight coordinate + piece wrapper          |
| Pieces           | `pieces/*.py`           | Movement logic per chess piece                  |
| Rule validation  | `board/move.py`         | Check detection, pins, castling, en passant     |
| AI               | `player/AI.py`          | Minimax + alpha-beta pruning + scoring          |

With this document + the original source files you now have a line-by-line explanation of how the project works. Skim the snippets above while reading the referenced functions to connect the dots even faster.
