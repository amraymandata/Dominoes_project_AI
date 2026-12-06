class domino :
    def __init__(self, up,down):
        self.up = up
        self.down = down
    def flip(self):
        self.up, self.down = self.down, self.up

class border:
    def __init__(self):
        self.left = -1
        self.right = -1
        self.dominoes = []
        
    def add_left(self,card):
        self.dominoes.insert(0, card)

    def add_right(self,card):
        self.dominoes.append(card)
    