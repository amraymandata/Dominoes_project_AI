class Player:
    def __init__(self, name, is_computer=False):
        self.name = name
        self.hand = []
        self.score = 0
        is_computer = False
    def add_to_hand(self, domino):
        self.hand.append(domino)

    def put_card(self, card, border):
        if((card.up == border.left and card.down == border.right) or (card.down == border.left and card.up == border.right)):
            #game
            side =input("choose a side to put the card on (left or right): ")
            if(side == "left"):
                border.add_left(card)
            elif(side == "right"):
                border.add_right(card)
            self.hand.remove(card)
        