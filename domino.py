
#up == right , down == left
class domino :
    def __init__(self, up,down):
        self.up = up
        self.down = down
    def flip(self):
        self.up, self.down = self.down, self.up

class border:   #الارض
    def __init__(self):
        self.left = -1
        self.right = -1
        self.cards_on_border = []
        
    def add_left(self,card):  #اكشن اللعب نفسه 
        self.cards_on_border.insert(0, card)
        self.left = self.cards_on_border[0].down

    def add_right(self,card):   #اكشن اللعب نفسه 
        self.cards_on_border.append(card)
        self.right = self.cards_on_border[-1].up
    