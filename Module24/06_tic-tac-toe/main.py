# TODO здесь писать код
class Cell:
    def __init__(self, number):
        self.number = number
        self.occupied = False
        self.value = ' '

    def __str__(self):
        return self.value if self.occupied else str(self.number)


class Board:
    def __init__(self):
        self.cells = [Cell(i) for i in range(1, 10)]

    def display(self):
        for i in range(0, 9, 3):
            print(f" {self.cells[i]} | {self.cells[i+1]} | {self.cells[i+2]} ")
            if i < 6:
                print("---|---|---")

    def update_cell(self, cell_number, symbol):
        cell = self.cells[cell_number - 1]
        if not cell.occupied:
            cell.value = symbol
            cell.occupied = True
            return True
        return False

    def reset(self):
        for cell in self.cells:
            cell.occupied = False
            cell.value = ' '

    def is_full(self):
        return all(cell.occupied for cell in self.cells)

    def check_winner(self, symbol):
        combos = [
            (0,1,2), (3,4,5), (6,7,8),
            (0,3,6), (1,4,7), (2,5,8),
            (0,4,8), (2,4,6)
        ]
        for a, b, c in combos:
            if (self.cells[a].value == symbol and
                self.cells[b].value == symbol and
                self.cells[c].value == symbol):
                return True
        return False


class Player:
    def __init__(self, name, symbol):
        self.name = name
        self.symbol = symbol

    def make_move(self, board: Board):
        while True:
            try:
                move = int(input(f"{self.name} ({self.symbol}), выберите номер клетки (1-9): "))
                if move < 1 or move > 9:
                    print("Неверный номер клетки. Введите число от 1 до 9.")
                    continue
                elif not board.update_cell(move, self.symbol):
                    print("Эта клетка занята. Выберите другую.")
                    continue
                break
            except ValueError:
                print("Введите корректное число.")


class Game:
    def __init__(self):
        self.board = Board()
        self.players = []
        self.score = {}

    def play_turn(self, player):
        self.board.display()
        player.make_move(self.board)
        if self.board.check_winner(player.symbol):
            self.board.display()
            print(f"Поздравляем! Игрок {player.name} ({player.symbol}) выиграл!")
            self.score[player.name] += 1
            return True
        elif self.board.is_full():
            self.board.display()
            print("Ничья!")
            return True
        return False

    def play_game(self):
        self.board.reset()
        print("\nНовая игра начинается!")
        turn = 0
        while True:
            current_player = self.players[turn % 2]
            if self.play_turn(current_player):
                break
            turn += 1

    def start(self):
        print("Добро пожаловать в игру Крестики-нолики!")
        name1 = input("Введите имя первого игрока (Х): ")
        name2 = input("Введите имя второго игрока (O): ")
        self.players = [Player(name1, 'X'), Player(name2, 'O')]
        self.score = {name1: 0, name2: 0}

        while True:
            self.play_game()
            print(f"Счёт: {self.players[0].name} {self.score[self.players[0].name]} : {self.score[self.players[1].name]} {self.players[1].name}")
            again = input("Хотите сыграть ещё раз? (да/нет): ").strip().lower()
            if again != 'да':
                print("Спасибо за игру!")
                break
    pass


if __name__ == "__main__":
    Game().start()