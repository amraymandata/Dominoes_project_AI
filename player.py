import ai as a

class Player:
    def __init__(self, name, is_computer=False):
        self.name = name
        self.hand = []
        self.score = 0
        is_computer = False 
        # self.is_computer = is_computer
    def add_to_hand(self, domino): #توزيع الورق 
        self.hand.append(domino)

    def check_borderSides(self, card, border): #هانلعب ف انهي حتة (طريقة اللعب)
       if border.left == -1 and border.right == -1:
           return True
       
    def sum_of_hand(self): #حساب السكور النهائي
        return sum(domino.up + domino.down for domino in self.hand)        


        