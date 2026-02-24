class Board:
    def __init__(self):
        # Initialize a 3x3 board with empty spaces
        self.grid = [[' ' for _ in range(3)] for _ in range(3)]
    
    def display(self):
        """Display the current board state"""
        print("\n    1   2   3")  # Column labels
        print("  +---+---+---+")
        rows = ['A', 'B', 'C']
        for i, row in enumerate(self.grid):
            print(f"{rows[i]} | {' | '.join(row)} |")
            print("  +---+---+---+")
    
    def is_valid_move(self, position):
        """Check if a move is valid"""
        # Handle case where position might be empty or too short
        if not position or len(position) < 2:
            return False
            
        row_letter, col_number = position[0].upper(), position[1]
        
        # Convert letter to index (A=0, B=1, C=2)
        row_map = {'A': 0, 'B': 1, 'C': 2}
        if row_letter not in row_map:
            return False
            
        # Convert number to index (1=0, 2=1, 3=2)
        if not col_number.isdigit() or int(col_number) not in [1, 2, 3]:
            return False
            
        row_idx = row_map[row_letter]
        col_idx = int(col_number) - 1
        
        # Check if the position is empty
        return self.grid[row_idx][col_idx] == ' '
    
    def make_move(self, position, symbol):
        """Place a symbol on the board"""
        # Add validation before making move
        if not self.is_valid_move(position):
            return False
            
        row_letter, col_number = position[0].upper(), position[1]
        row_map = {'A': 0, 'B': 1, 'C': 2}
        row_idx = row_map[row_letter]
        col_idx = int(col_number) - 1
        
        self.grid[row_idx][col_idx] = symbol
        return True
    
    def is_full(self):
        """Check if the board is completely filled"""
        for row in self.grid:
            if ' ' in row:
                return False
        return True
    
    def get_empty_positions(self):
        """Get list of all empty positions"""
        empty_positions = []
        row_map = {0: 'A', 1: 'B', 2: 'C'}
        for i in range(3):
            for j in range(3):
                if self.grid[i][j] == ' ':
                    empty_positions.append(f"{row_map[i]}{j+1}")
        return empty_positions
    
    def check_win(self, symbol):
        """Check if the given symbol has won"""
        # Check all possible winning conditions
        
        # Check rows
        for i in range(3):
            if all(self.grid[i][j] == symbol for j in range(3)):
                return True
        
        # Check columns
        for j in range(3):
            if all(self.grid[i][j] == symbol for i in range(3)):
                return True
        
        # Check diagonals
        if all(self.grid[i][i] == symbol for i in range(3)):  # Top-left to bottom-right
            return True
        if all(self.grid[i][2-i] == symbol for i in range(3)):  # Top-right to bottom-left
            return True
        
        return False


class Player:
    def __init__(self, name, symbol, is_computer=False):
        self.name = name
        self.symbol = symbol  # 'X' or 'O'
        self.is_computer = is_computer
    
    def get_move(self, board):
        """Get move from human player or computer"""
        if self.is_computer:
            return self.get_computer_move(board)
        else:
            return self.get_human_move(board)
    
    def get_human_move(self, board):
        """Get move input from human player"""
        while True:
            move = input(f"{self.name} ({self.symbol}), enter your move (e.g., A1): ").strip().upper()
            if board.is_valid_move(move):
                return move
            else:
                print("Invalid move! Please try again. Use format like A1, B2, C3, etc.")
    
    def get_computer_move(self, board):
        """Simple computer AI - we'll improve this later"""
        import random
        empty_positions = board.get_empty_positions()
        
        # Simple strategy: pick center first, then random
        if "B2" in empty_positions:
            return "B2"
        else:
            return random.choice(empty_positions)


class Game:
    def __init__(self):
        self.board = Board()
        self.players = []
        self.current_player_index = 0
        self.scores = {'X': 0, 'O': 0, 'Draws': 0}
    
    def setup_game(self):
        """Set up the game mode and players"""
        print("=" * 50)
        print("      WELCOME TO TIC TAC TOE!")
        print("=" * 50)
        
        # Choose game mode
        while True:
            print("\nGame Modes:")
            print("1 - Player vs Player")
            print("2 - Player vs Computer")
            mode = input("\nChoose mode (1 or 2): ").strip()
            if mode in ['1', '2']:
                break
            print("❌ Please enter 1 or 2")
        
        # Get player names
        player1_name = input("\nEnter Player 1 name: ").strip() or "Player 1"
        self.players.append(Player(player1_name, 'X'))
        
        if mode == '1':
            player2_name = input("Enter Player 2 name: ").strip() or "Player 2"
            self.players.append(Player(player2_name, 'O'))
        else:
            self.players.append(Player("Computer", 'O', is_computer=True))
        
        print(f"\n✅ {self.players[0].name} is X")
        print(f"✅ {self.players[1].name} is O")
        input("\nPress Enter to start the game...")
    
    def switch_player(self):
        """Switch to the other player"""
        self.current_player_index = 1 - self.current_player_index
    
    def get_current_player(self):
        """Get the current player"""
        return self.players[self.current_player_index]
    
    def play_round(self):
        """Play one round of the game"""
        self.board = Board()  # Reset board for new round
        self.current_player_index = 0  # Player 1 starts
        
        print("\n" + "=" * 30)
        print("   NEW GAME STARTED!")
        print("=" * 30)
        
        while True:
            self.board.display()
            current_player = self.get_current_player()
            
            # Get and make move
            if current_player.is_computer:
                print(f"\n🤖 {current_player.name} is thinking...")
            
            move = current_player.get_move(self.board)
            self.board.make_move(move, current_player.symbol)
            
            # Check for win or draw
            if self.board.check_win(current_player.symbol):
                self.board.display()
                print(f"\n🎉 {current_player.name} wins!")
                self.scores[current_player.symbol] += 1
                break
            elif self.board.is_full():
                self.board.display()
                print("\n🤝 It's a draw!")
                self.scores['Draws'] += 1
                break
            
            self.switch_player()
    
    def display_scores(self):
        """Display the current scoreboard"""
        print("\n" + "=" * 20)
        print("    SCOREBOARD")
        print("=" * 20)
        print(f"🏆 {self.players[0].name} (X): {self.scores['X']} wins")
        print(f"🏆 {self.players[1].name} (O): {self.scores['O']} wins")
        print(f"🤝 Draws: {self.scores['Draws']}")
        print("=" * 20)
    
    def play_game(self):
        """Main game loop"""
        self.setup_game()
        
        while True:
            self.play_round()
            self.display_scores()
            
            # Ask to play again
            while True:
                play_again = input("\nPlay again? (y/n): ").strip().lower()
                if play_again in ['y', 'n', 'yes', 'no']:
                    break
                print("Please enter 'y' or 'n'")
            
            if play_again.startswith('n'):
                print("\n" + "=" * 50)
                print("    THANKS FOR PLAYING! GOODBYE!")
                print("=" * 50)
                break


# THIS IS THE KEY PART - CREATE AND START THE GAME
if __name__ == "__main__":
    game = Game()
    game.play_game()





