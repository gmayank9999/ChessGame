# 🎯 How This Chess Game Works - Complete Explanation

## 📋 Table of Contents
1. [Overall Architecture](#overall-architecture)
2. [Board Representation](#board-representation)
3. [Piece System](#piece-system)
4. [Move Validation](#move-validation)
5. [AI Algorithm (Minimax)](#ai-algorithm-minimax)
6. [Game Flow](#game-flow)
7. [How Everything Connects](#how-everything-connects)

---

## 🏗️ Overall Architecture

The project is organized into **4 main modules**:

```
chess-game-AI-project/
├── board/          # Board representation & move validation
├── pieces/         # All chess pieces (pawn, rook, etc.)
├── player/         # AI implementation
└── playchess.py    # Main game loop & GUI
```

---

## 🎲 Board Representation

### The Core Data Structure

The chess board is represented as a **2D array (8x8)** of `Tile` objects:

```python
gameTiles = [[Tile, Tile, ...],  # Row 0
             [Tile, Tile, ...],  # Row 1
             ...                  # Row 2-7
            ]
```

### What is a Tile?

Each `Tile` contains:
- **`tileCoordinate`**: Position number (0-63)
- **`pieceonTile`**: The piece object (or `nullpiece` if empty)

```python
# Example: Tile at position 0 with a Black Rook
Tile(0, rook("Black", 0))
```

### Board Initialization

When the game starts (`createboard()`):
1. Creates 64 empty tiles with `nullpiece()`
2. Places Black pieces on rows 0-1
3. Places White pieces on rows 6-7
4. Each piece knows its position (0-63)

**Position System:**
- Position 0 = top-left (a8)
- Position 63 = bottom-right (h1)
- Formula: `position = row * 8 + column`

---

## ♟️ Piece System

### Piece Hierarchy

Every piece inherits from the base `piece` class and has:

```python
class rook(piece):
    alliance = "Black" or "White"  # Which side
    position = 0-63                 # Where on board
    moved = False                   # For castling
```

### Key Method: `legalmoveb()`

**Every piece has a `legalmoveb(gametiles)` method** that returns all possible moves:

```python
def legalmoveb(self, gametiles):
    legalmoves = []
    # Calculate all possible moves based on piece type
    # Returns: [[row1, col1], [row2, col2], ...]
    return legalmoves
```

### How Each Piece Calculates Moves

**Rook Example:**
```python
# Rook moves horizontally and vertically
# Check each direction until blocked
while True:
    if square is empty:
        add to legalmoves
        continue
    elif square has enemy piece:
        add to legalmoves (capture)
        break
    else:  # blocked by own piece
        break
```

**Each piece type** (pawn, knight, bishop, queen, king) has its own movement logic!

---

## ✅ Move Validation

### The `move` Class

Handles special chess rules:

### 1. **Check Detection** (`checkw()`, `checkb()`)

```python
def checkw(gametiles):
    # Find White king position
    # Check if any Black piece can attack it
    for each Black piece:
        if king in piece.legalmoveb():
            return "checked"
    return "notchecked"
```

### 2. **Valid Moves When in Check** (`movesifcheckedw()`)

When in check, only moves that:
- Block the check, OR
- Capture the attacking piece, OR
- Move the king out of check

are allowed.

**How it works:**
```python
for each piece:
    for each possible move:
        # Try the move temporarily
        make_move()
        # Check if still in check
        if not in_check():
            add to valid_moves
        # Undo the move
        undo_move()
```

### 3. **Pinned Pieces** (`pinnedw()`, `pinnedb()`)

A piece is "pinned" if moving it would expose the king to check.

**Example:**
```
Your Rook is protecting your King from an enemy Bishop.
If you move the Rook, your King would be in check.
So the Rook is "pinned" and can only move along the pin line.
```

### 4. **Special Moves**

- **Castling**: King + Rook move together (if neither has moved)
- **En Passant**: Pawn captures diagonally when opponent pawn moves 2 squares
- **Pawn Promotion**: Pawn becomes Queen/Rook/Bishop/Knight at 8th rank

---

## 🤖 AI Algorithm (Minimax)

### The Core Idea

**Minimax** is a decision-making algorithm for two-player games:
- **AI (Black)** tries to **minimize** the score
- **Player (White)** tries to **maximize** the score
- AI looks ahead 3 moves to find the best move

### How Minimax Works

```
                    Current Position (AI's turn)
                           |
        ┌──────────────────┼──────────────────┐
        |                  |                  |
    Move 1              Move 2           Move 3
        |                  |                  |
    ┌───┴───┐          ┌───┴───┐          ┌───┴───┐
    |       |          |       |          |       |
Player  Player    Player  Player    Player  Player
Move1  Move2     Move1  Move2     Move1  Move2
```

**AI evaluates each path and picks the move with the best worst-case outcome.**

### The Algorithm Flow

```python
def minimax(gametiles, depth, alpha, beta, player):
    # Base case: reached max depth or game over
    if depth == 0 or checkmate or stalemate:
        return evaluate_position(gametiles)
    
    if player == False:  # AI's turn (minimize)
        minEval = +infinity
        for each possible move:
            make_move()
            eval = minimax(gametiles, depth-1, alpha, beta, True)
            undo_move()
            minEval = min(minEval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break  # Alpha-beta pruning!
        return minEval
    
    else:  # Player's turn (maximize)
        maxEval = -infinity
        for each possible move:
            make_move()
            eval = minimax(gametiles, depth-1, alpha, beta, False)
            undo_move()
            maxEval = max(maxEval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break  # Alpha-beta pruning!
        return maxEval
```

### Alpha-Beta Pruning

**Optimization technique** that skips evaluating branches that won't affect the final decision:

```
If AI finds a move with score -100, and Player finds a move with score +50,
we don't need to check Player's other moves because AI won't choose that path anyway!
```

### Evaluation Function (`calculateb()`)

Scores the board position:

```python
def calculateb(gametiles):
    value = 0
    for each square:
        piece = gametiles[row][col].pieceonTile
        # Add piece value
        value += piece_values[piece]
        
        # Bonus for piece position
        if piece is in center:
            value += bonus
        if piece has many moves:
            value += mobility_bonus
    
    # Positive = good for White
    # Negative = good for Black
    return value
```

**Piece Values:**
- Pawn: ±100
- Knight/Bishop: ±320-330
- Rook: ±500
- Queen: ±900
- King: ±20000 (very important!)

---

## 🎮 Game Flow

### 1. **Menu Screen**
```
User clicks "VS AI" or "2 PLAYER"
↓
Sets game mode
```

### 2. **Game Loop** (for each turn)

```
┌─────────────────────────────────┐
│ 1. Draw the board               │
│ 2. Check for checkmate/stalemate │
│ 3. Wait for user input           │
│ 4. User clicks a piece           │
│ 5. Show valid moves (green dots) │
│ 6. User clicks destination      │
│ 7. Validate move                 │
│ 8. Make the move                 │
│ 9. Check for pawn promotion     │
│ 10. Switch turns                 │
│ 11. If AI mode: AI makes move    │
└─────────────────────────────────┘
```

### 3. **Move Execution**

```python
# When user clicks a square
1. Get piece at clicked position
2. Get all legal moves: piece.legalmoveb(gametiles)
3. Filter for pinned pieces: movex.pinnedw(moves)
4. If in check: only moves that escape check
5. Show valid moves (green highlights)
6. User clicks destination
7. Execute move:
   - Move piece from source to destination
   - Update piece position
   - Handle special cases (castling, en passant)
   - Check for promotion
```

### 4. **AI Turn** (if AI mode)

```python
1. AI.evaluate(gametiles) is called
2. Minimax searches 3 moves ahead
3. AI picks best move
4. Move is executed automatically
5. Turn switches back to player
```

---

## 🔗 How Everything Connects

### Complete Flow Example

**Scenario: Player wants to move a Rook**

```
1. playchess.py (GUI)
   ↓ User clicks on Rook
   
2. playchess.py calls:
   rook.legalmoveb(chessBoard.gameTiles)
   ↓
   
3. rook.py calculates moves:
   - Checks all horizontal/vertical squares
   - Returns: [[1,0], [2,0], [3,0], ...]
   ↓
   
4. playchess.py calls:
   movex.pinnedw(moves, row, col)
   ↓
   
5. move.py checks if Rook is pinned:
   - Temporarily moves Rook
   - Checks if King is still safe
   - Returns only safe moves
   ↓
   
6. playchess.py displays green highlights
   ↓
   
7. User clicks destination
   ↓
   
8. playchess.py executes move:
   chessBoard.gameTiles[new_row][new_col].pieceonTile = rook
   chessBoard.gameTiles[old_row][old_col].pieceonTile = nullpiece()
   ↓
   
9. Board is redrawn with new positions
```

### AI Decision Example

```
1. AI.evaluate() is called
   ↓
2. minimax(gametiles, depth=3, ...)
   ↓
3. For each possible Black move:
   a. Make move temporarily
   b. minimax(depth=2, player=White)
      - For each White response:
        * Make move temporarily
        * minimax(depth=1, player=Black)
          - For each Black response:
            * Evaluate position
            * Return score
        * Undo move
        * Track best score
      - Undo move
   c. Undo move
   d. Track best move
   ↓
4. Return best move [from_row, from_col, to_row, to_col]
   ↓
5. Execute move on board
```

---

## 🎯 Key Concepts Summary

### 1. **Board = 2D Array of Tiles**
   - Each Tile contains a Piece (or nullpiece)
   - Position system: 0-63

### 2. **Pieces Calculate Their Own Moves**
   - Each piece type has `legalmoveb()` method
   - Returns list of [row, col] positions

### 3. **Move Validation Ensures Legality**
   - Check detection
   - Pinned pieces
   - Special rules (castling, en passant)

### 4. **AI Uses Minimax**
   - Looks 3 moves ahead
   - Evaluates positions
   - Picks best move
   - Uses alpha-beta pruning for speed

### 5. **GUI Handles User Interaction**
   - Displays board
   - Shows valid moves
   - Executes moves
   - Calls AI when needed

---

## 🚀 Why This Design Works

✅ **Modular**: Each component has a clear responsibility  
✅ **Extensible**: Easy to add new pieces or rules  
✅ **Object-Oriented**: Pieces are objects with behavior  
✅ **Efficient**: Alpha-beta pruning makes AI fast  
✅ **Complete**: Handles all chess rules including special cases  

---

## 💡 Understanding the Code

**When you see:**
- `gameTiles[row][col]` → Accessing a square on the board
- `pieceonTile.legalmoveb()` → Getting possible moves for a piece
- `movex.checkw()` → Checking if White king is in check
- `ai.evaluate()` → AI deciding its move
- `minimax()` → AI searching the game tree

**Remember:**
- Everything revolves around the `gameTiles` 2D array
- Pieces know how to move themselves
- AI evaluates positions and picks best moves
- GUI connects everything together

---

This is a **complete, working chess engine** with AI! 🎉
