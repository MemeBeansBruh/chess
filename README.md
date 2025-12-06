# Python Chess Game

A complete chess game implementation in Python with full rule support, move validation, and command-line gameplay.

## Features

- **Full Chess Rules**: Implements all standard chess moves and rules
  - Pawn moves (including double move from start)
  - Rook, Bishop, Queen, Knight, and King moves
  - Capture mechanics
  - Check and checkmate detection
  - Stalemate detection
  
- **Move Validation**: 
  - Validates all legal moves
  - Prevents moves that would leave king in check
  - Supports algebraic notation (e.g., `e2e4`)

- **Game State**:
  - Visual board display
  - Move history tracking
  - Turn alternation (White/Black)
  - Check/checkmate/stalemate announcements

## Requirements

- Python 3.6+
- No external dependencies

## How to Run

```bash
python chess_game.py
```

## How to Play

1. The game displays the board after each move
2. White moves first
3. Enter moves in algebraic notation: `[from_column][from_row][to_column][to_row]`
   - Columns: a-h (left to right)
   - Rows: 1-8 (bottom to top)
   - Example: `e2e4` moves piece from e2 to e4

4. The game validates all moves and prevents illegal moves
5. Type `quit` to exit the game

## Board Display

```
  a b c d e f g h
  ---------------
8 R N B Q K B N R 8
7 P P P P P P P P 7
6 . . . . . . . . 6
5 . . . . . . . . 5
4 . . . . . . . . 4
3 . . . . . . . . 3
2 p p p p p p p p 2
1 r n b q k b n r 1
  ---------------
  a b c d e f g h
```

- Uppercase letters: White pieces
- Lowercase letters: Black pieces
- `.` : Empty square

## Game Rules

### Piece Movements

- **Pawn**: Moves forward 1 square (or 2 from starting position), captures diagonally
- **Rook**: Moves horizontally or vertically any number of squares
- **Knight**: Moves in L-shape (2+1 squares)
- **Bishop**: Moves diagonally any number of squares
- **Queen**: Moves horizontally, vertically, or diagonally any number of squares
- **King**: Moves 1 square in any direction

### Special Conditions

- **Check**: King is under attack
- **Checkmate**: King is in check with no legal moves (current player loses)
- **Stalemate**: King is not in check but player has no legal moves (game is a draw)

## Example Game Session

```
Welcome to Python Chess!
Enter moves in algebraic notation (e.g., 'e2e4')
Type 'quit' to exit

  a b c d e f g h
  ---------------
8 r n b q k b n r 8
7 p p p p p p p p 7
6 . . . . . . . . 6
5 . . . . . . . . 5
4 . . . . . . . . 4
3 . . . . . . . . 3
2 P P P P P P P P 2
1 R N B Q K B N R 1
  ---------------
  a b c d e f g h

White's turn
Enter move (or 'quit'): e2e4
```

## Architecture

### Main Classes

- **Piece**: Represents individual chess pieces
- **Board**: Manages board state, validates moves, detects check/checkmate
- **Game**: Manages game flow, user input, and turn management
- **Enums**: PieceType and Color for type safety

### Key Methods

- `get_valid_moves()`: Returns all legal moves for a piece
- `make_move()`: Executes a move if legal
- `is_checkmate()`: Detects checkmate
- `is_stalemate()`: Detects stalemate
- `parse_move()`: Converts algebraic notation to board coordinates

## Future Enhancements

- Castling moves
- En passant captures
- Pawn promotion
- Move notation (PGN format)
- Undo moves
- AI opponent
- Save/load games
