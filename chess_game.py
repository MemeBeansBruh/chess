"""
Python Chess Game
A complete chess game implementation with board representation, move validation, and CLI gameplay.
"""

import copy
from enum import Enum
from typing import List, Tuple, Optional, Set


class PieceType(Enum):
    """Chess piece types"""
    PAWN = "P"
    ROOK = "R"
    KNIGHT = "N"
    BISHOP = "B"
    QUEEN = "Q"
    KING = "K"


class Color(Enum):
    """Piece colors"""
    WHITE = "W"
    BLACK = "B"


class Piece:
    """Represents a chess piece"""
    
    # ANSI color codes
    WHITE_COLOR = "\033[91m"  # Bright red
    BLACK_COLOR = "\033[94m"  # Bright blue
    RESET = "\033[0m"
    
    def __init__(self, piece_type: PieceType, color: Color):
        self.type = piece_type
        self.color = color
        self.has_moved = False
    
    def __str__(self) -> str:
        symbol = self.type.value
        if self.color == Color.WHITE:
            return f"{self.WHITE_COLOR}{symbol}{self.RESET}"
        else:
            return f"{self.BLACK_COLOR}{symbol.lower()}{self.RESET}"
    
    def __repr__(self) -> str:
        return f"{self.color.name} {self.type.name}"


class Board:
    """Chess board representation and move validation"""
    
    def __init__(self):
        self.squares = [[None for _ in range(8)] for _ in range(8)]
        self._setup_starting_position()
        self.move_history = []
        self.white_king_pos = (7, 4)
        self.black_king_pos = (0, 4)
    
    def _setup_starting_position(self):
        """Set up the starting chess position"""
        # Black pieces
        self.squares[0][0] = Piece(PieceType.ROOK, Color.BLACK)
        self.squares[0][1] = Piece(PieceType.KNIGHT, Color.BLACK)
        self.squares[0][2] = Piece(PieceType.BISHOP, Color.BLACK)
        self.squares[0][3] = Piece(PieceType.QUEEN, Color.BLACK)
        self.squares[0][4] = Piece(PieceType.KING, Color.BLACK)
        self.squares[0][5] = Piece(PieceType.BISHOP, Color.BLACK)
        self.squares[0][6] = Piece(PieceType.KNIGHT, Color.BLACK)
        self.squares[0][7] = Piece(PieceType.ROOK, Color.BLACK)
        
        for col in range(8):
            self.squares[1][col] = Piece(PieceType.PAWN, Color.BLACK)
        
        # White pieces
        for col in range(8):
            self.squares[6][col] = Piece(PieceType.PAWN, Color.WHITE)
        
        self.squares[7][0] = Piece(PieceType.ROOK, Color.WHITE)
        self.squares[7][1] = Piece(PieceType.KNIGHT, Color.WHITE)
        self.squares[7][2] = Piece(PieceType.BISHOP, Color.WHITE)
        self.squares[7][3] = Piece(PieceType.QUEEN, Color.WHITE)
        self.squares[7][4] = Piece(PieceType.KING, Color.WHITE)
        self.squares[7][5] = Piece(PieceType.BISHOP, Color.WHITE)
        self.squares[7][6] = Piece(PieceType.KNIGHT, Color.WHITE)
        self.squares[7][7] = Piece(PieceType.ROOK, Color.WHITE)
    
    def display(self):
        """Display the current board state"""
        # ANSI color codes for checkerboard
        LIGHT_SQUARE = "\033[47m"  # White background
        DARK_SQUARE = "\033[40m"   # Black background
        RESET = "\033[0m"
        
        print("\n  a b c d e f g h")
        print("  ---------------")
        for row in range(8):
            print(f"{8-row} ", end="")
            for col in range(8):
                piece = self.squares[row][col]
                symbol = str(piece) if piece else "."
                
                # Determine square color (light if row+col is even)
                if (row + col) % 2 == 0:
                    bg_color = LIGHT_SQUARE
                else:
                    bg_color = DARK_SQUARE
                
                print(f"{bg_color}{symbol} {RESET}", end="")
            print(f"{8-row}")
        print("  ---------------")
        print("  a b c d e f g h\n")
    
    def is_valid_position(self, row: int, col: int) -> bool:
        """Check if position is within board bounds"""
        return 0 <= row < 8 and 0 <= col < 8
    
    def get_piece(self, row: int, col: int) -> Optional[Piece]:
        """Get piece at position"""
        if self.is_valid_position(row, col):
            return self.squares[row][col]
        return None
    
    def set_piece(self, row: int, col: int, piece: Optional[Piece]):
        """Set piece at position"""
        if self.is_valid_position(row, col):
            self.squares[row][col] = piece
    
    def get_valid_moves(self, row: int, col: int) -> Set[Tuple[int, int]]:
        """Get all valid moves for a piece at given position"""
        piece = self.get_piece(row, col)
        if not piece:
            return set()
        
        valid_moves = set()
        
        if piece.type == PieceType.PAWN:
            valid_moves = self._get_pawn_moves(row, col, piece)
        elif piece.type == PieceType.ROOK:
            valid_moves = self._get_rook_moves(row, col, piece)
        elif piece.type == PieceType.KNIGHT:
            valid_moves = self._get_knight_moves(row, col, piece)
        elif piece.type == PieceType.BISHOP:
            valid_moves = self._get_bishop_moves(row, col, piece)
        elif piece.type == PieceType.QUEEN:
            valid_moves = self._get_queen_moves(row, col, piece)
        elif piece.type == PieceType.KING:
            valid_moves = self._get_king_moves(row, col, piece)
        
        # Filter out moves that leave king in check
        valid_moves = self._filter_illegal_moves(row, col, valid_moves, piece.color)
        return valid_moves
    
    def _get_pawn_moves(self, row: int, col: int, piece: Piece) -> Set[Tuple[int, int]]:
        """Get valid pawn moves"""
        moves = set()
        direction = -1 if piece.color == Color.WHITE else 1
        start_row = 6 if piece.color == Color.WHITE else 1
        
        # Forward move
        new_row = row + direction
        if self.is_valid_position(new_row, col) and not self.get_piece(new_row, col):
            moves.add((new_row, col))
            
            # Double move from start
            if row == start_row:
                new_row2 = row + 2 * direction
                if not self.get_piece(new_row2, col):
                    moves.add((new_row2, col))
        
        # Captures
        for dc in [-1, 1]:
            new_col = col + dc
            new_row = row + direction
            if self.is_valid_position(new_row, new_col):
                target = self.get_piece(new_row, new_col)
                if target and target.color != piece.color:
                    moves.add((new_row, new_col))
        
        return moves
    
    def _get_rook_moves(self, row: int, col: int, piece: Piece) -> Set[Tuple[int, int]]:
        """Get valid rook moves"""
        return self._get_sliding_moves(row, col, piece, [(0, 1), (0, -1), (1, 0), (-1, 0)])
    
    def _get_bishop_moves(self, row: int, col: int, piece: Piece) -> Set[Tuple[int, int]]:
        """Get valid bishop moves"""
        return self._get_sliding_moves(row, col, piece, [(1, 1), (1, -1), (-1, 1), (-1, -1)])
    
    def _get_queen_moves(self, row: int, col: int, piece: Piece) -> Set[Tuple[int, int]]:
        """Get valid queen moves"""
        rook_moves = self._get_sliding_moves(row, col, piece, [(0, 1), (0, -1), (1, 0), (-1, 0)])
        bishop_moves = self._get_sliding_moves(row, col, piece, [(1, 1), (1, -1), (-1, 1), (-1, -1)])
        return rook_moves | bishop_moves
    
    def _get_sliding_moves(self, row: int, col: int, piece: Piece, directions: List[Tuple[int, int]]) -> Set[Tuple[int, int]]:
        """Get sliding moves in given directions"""
        moves = set()
        for dr, dc in directions:
            new_row, new_col = row + dr, col + dc
            while self.is_valid_position(new_row, new_col):
                target = self.get_piece(new_row, new_col)
                if not target:
                    moves.add((new_row, new_col))
                else:
                    if target.color != piece.color:
                        moves.add((new_row, new_col))
                    break
                new_row += dr
                new_col += dc
        return moves
    
    def _get_knight_moves(self, row: int, col: int, piece: Piece) -> Set[Tuple[int, int]]:
        """Get valid knight moves"""
        moves = set()
        knight_moves = [(2, 1), (2, -1), (-2, 1), (-2, -1), (1, 2), (1, -2), (-1, 2), (-1, -2)]
        
        for dr, dc in knight_moves:
            new_row, new_col = row + dr, col + dc
            if self.is_valid_position(new_row, new_col):
                target = self.get_piece(new_row, new_col)
                if not target or target.color != piece.color:
                    moves.add((new_row, new_col))
        
        return moves
    
    def _get_king_moves(self, row: int, col: int, piece: Piece) -> Set[Tuple[int, int]]:
        """Get valid king moves"""
        moves = set()
        for dr in [-1, 0, 1]:
            for dc in [-1, 0, 1]:
                if dr == 0 and dc == 0:
                    continue
                new_row, new_col = row + dr, col + dc
                if self.is_valid_position(new_row, new_col):
                    target = self.get_piece(new_row, new_col)
                    if not target or target.color != piece.color:
                        moves.add((new_row, new_col))
        
        return moves
    
    def _filter_illegal_moves(self, from_row: int, from_col: int, moves: Set[Tuple[int, int]], color: Color) -> Set[Tuple[int, int]]:
        """Filter out moves that would leave king in check"""
        legal_moves = set()
        
        for to_row, to_col in moves:
            # Make the move
            board_copy = self._copy()
            board_copy._make_move(from_row, from_col, to_row, to_col)
            
            # Check if king is in check
            if not board_copy._is_in_check(color):
                legal_moves.add((to_row, to_col))
        
        return legal_moves
    
    def _copy(self):
        """Create a copy of the board"""
        new_board = Board.__new__(Board)
        new_board.squares = [row[:] for row in self.squares]
        new_board.move_history = self.move_history[:]
        new_board.white_king_pos = self.white_king_pos
        new_board.black_king_pos = self.black_king_pos
        return new_board
    
    def _make_move(self, from_row: int, from_col: int, to_row: int, to_col: int):
        """Make a move on the board (internal use)"""
        piece = self.get_piece(from_row, from_col)
        self.set_piece(to_row, to_col, piece)
        self.set_piece(from_row, from_col, None)
        
        # Update king position
        if piece and piece.type == PieceType.KING:
            if piece.color == Color.WHITE:
                self.white_king_pos = (to_row, to_col)
            else:
                self.black_king_pos = (to_row, to_col)
    
    def _is_in_check(self, color: Color) -> bool:
        """Check if a color's king is in check"""
        king_pos = self.white_king_pos if color == Color.WHITE else self.black_king_pos
        enemy_color = Color.BLACK if color == Color.WHITE else Color.WHITE
        
        # Check all enemy pieces for attacks on king
        for row in range(8):
            for col in range(8):
                piece = self.get_piece(row, col)
                if piece and piece.color == enemy_color:
                    enemy_moves = self._get_piece_moves_no_check(row, col, piece)
                    if king_pos in enemy_moves:
                        return True
        
        return False
    
    def _get_piece_moves_no_check(self, row: int, col: int, piece: Piece) -> Set[Tuple[int, int]]:
        """Get piece moves without checking for check (to avoid recursion)"""
        if piece.type == PieceType.PAWN:
            return self._get_pawn_moves(row, col, piece)
        elif piece.type == PieceType.ROOK:
            return self._get_rook_moves(row, col, piece)
        elif piece.type == PieceType.KNIGHT:
            return self._get_knight_moves(row, col, piece)
        elif piece.type == PieceType.BISHOP:
            return self._get_bishop_moves(row, col, piece)
        elif piece.type == PieceType.QUEEN:
            return self._get_queen_moves(row, col, piece)
        elif piece.type == PieceType.KING:
            return self._get_king_moves(row, col, piece)
        return set()
    
    def is_checkmate(self, color: Color) -> bool:
        """Check if a color is in checkmate"""
        if not self._is_in_check(color):
            return False
        
        # Check if any move can get out of check
        for row in range(8):
            for col in range(8):
                piece = self.get_piece(row, col)
                if piece and piece.color == color:
                    if self.get_valid_moves(row, col):
                        return False
        
        return True
    
    def is_stalemate(self, color: Color) -> bool:
        """Check if a color is in stalemate"""
        if self._is_in_check(color):
            return False
        
        # Check if any legal move exists
        for row in range(8):
            for col in range(8):
                piece = self.get_piece(row, col)
                if piece and piece.color == color:
                    if self.get_valid_moves(row, col):
                        return False
        
        return True
    
    def make_move(self, from_row: int, from_col: int, to_row: int, to_col: int) -> bool:
        """Make a move and update board state"""
        piece = self.get_piece(from_row, from_col)
        if not piece:
            return False
        
        valid_moves = self.get_valid_moves(from_row, from_col)
        if (to_row, to_col) not in valid_moves:
            return False
        
        # Make the move
        target = self.get_piece(to_row, to_col)
        self._make_move(from_row, from_col, to_row, to_col)
        piece.has_moved = True
        
        # Record move
        self.move_history.append({
            'from': (from_row, from_col),
            'to': (to_row, to_col),
            'piece': piece,
            'captured': target
        })
        
        return True


class Game:
    """Chess game manager"""
    
    def __init__(self):
        self.board = Board()
        self.current_player = Color.WHITE
        self.game_over = False
        self.winner = None
    
    def switch_player(self):
        """Switch to the other player"""
        self.current_player = Color.BLACK if self.current_player == Color.WHITE else Color.WHITE
    
    def parse_move(self, move_str: str) -> Optional[Tuple[int, int, int, int]]:
        """Parse algebraic notation move (e.g., 'e2e4')"""
        if len(move_str) != 4:
            return None
        
        from_col = ord(move_str[0].lower()) - ord('a')
        from_row = 8 - int(move_str[1])
        to_col = ord(move_str[2].lower()) - ord('a')
        to_row = 8 - int(move_str[3])
        
        if not all(self.board.is_valid_position(r, c) for r, c in [(from_row, from_col), (to_row, to_col)]):
            return None
        
        return (from_row, from_col, to_row, to_col)
    
    def play(self):
        """Main game loop"""
        print("Welcome to Python Chess!")
        print("Enter moves in algebraic notation (e.g., 'e2e4')")
        print("Type 'quit' to exit\n")
        
        while not self.game_over:
            self.board.display()
            
            player_color = "White" if self.current_player == Color.WHITE else "Black"
            print(f"{player_color}'s turn")
            
            # Check for check/checkmate/stalemate
            if self.board.is_checkmate(self.current_player):
                print(f"Checkmate! {('Black' if self.current_player == Color.WHITE else 'White')} wins!")
                self.game_over = True
                break
            
            if self.board.is_stalemate(self.current_player):
                print("Stalemate! Game is a draw!")
                self.game_over = True
                break
            
            if self.board._is_in_check(self.current_player):
                print("Check!")
            
            while True:
                try:
                    user_input = input("Enter move (or 'quit'): ").strip().lower()
                    
                    if user_input == 'quit':
                        print("Game ended.")
                        self.game_over = True
                        break
                    
                    move = self.parse_move(user_input)
                    if not move:
                        print("Invalid move format. Use format like 'e2e4'")
                        continue
                    
                    from_row, from_col, to_row, to_col = move
                    
                    if self.board.make_move(from_row, from_col, to_row, to_col):
                        self.switch_player()
                        break
                    else:
                        print("Illegal move. Try again.")
                
                except (ValueError, IndexError):
                    print("Invalid input. Use format like 'e2e4'")
        
        print("Thanks for playing!")


def main():
    """Entry point"""
    game = Game()
    game.play()


if __name__ == "__main__":
    main()
