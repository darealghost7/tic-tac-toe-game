class Board :
    # Initialize the board with empty spaces
    def __init__(self):
        self.board = ['' for _ in range(3)]


    # Display the current state of the board
    def display(self):
        print("\n 1 2 3")
        print(" +---+---+---+")
        row =  ['A', 'B', 'C']