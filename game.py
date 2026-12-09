import domino as d
import player as p
import random
import ai as a
class Game:
    def __init__(self):  
        self.players = []
        self.border = d.border()
        self.index_current_player = 0
        self.max_score = 101
        self.dominoes_bank = []
        self.ai = a.DominoAI()

    def add_player(self, player):
        self.players.append(player)

    def start_game(self): #بداية لعبة جديدة خالص
      self.border = d.border()

      self.index_current_player = 0

      self.dominoes_bank = [             
        d.domino(i, j)
        for i in range(7)        #بيكريت الدومنة
        for j in range(i, 7)
    ]
      random.shuffle(self.dominoes_bank)

      for player in self.players:    #بيinitialize لكل لاعب حاجاته
        player.hand = []
        player.score = 0

      for player in self.players:
        for i in range(7):
            player.add_to_hand(self.dominoes_bank.pop())      #توزيع الورق للاعبين

    def restart_round(self):        #راوند جديدة 
        self.border = d.border()
        self.index_current_player = 0
        self.dominoes_bank = [d.domino(i, j) for i in range(7) for j in range(i, 7)]
        random.shuffle(self.dominoes_bank)
        for player in self.players:
            player.hand = []
            for i in range(7):
                player.add_to_hand(self.dominoes_bank.pop())

    def update_score(self):    #السكور
     current_player = self.players[self.index_current_player]

     previous_player = self.players[
        (self.index_current_player - 1) % len(self.players)
    ]
     current_player.score += previous_player.sum_of_hand()


    def end_round(self):    #نهاية الراوند بس اللعبة لسة ماخلصتش
     current_player = self.players[self.index_current_player]
    # Case 1: A player finished all dominoes
     if len(current_player.hand) == 0:
        self.update_score()
        return True
    # Case 2: Bank is empty
     if len(self.dominoes_bank) == 0:
        # Check if all players have no legal moves
        for player in self.players:
            legal_moves = self.ai.get_legal_moves(
                player.hand, self.border
            )
            if legal_moves:
                return False
        # Game is blocked
        player1 = self.players[0]
        player2 = self.players[1]
        points1 = player1.sum_of_hand()
        points2 = player2.sum_of_hand()
        if points1 < points2:
            self.index_current_player = 0
            self.update_score()
        elif points2 < points1:
            self.index_current_player = 1
            self.update_score()
        return True
     return False
    
    def switch_player(self):      #تبديل الادوار
     self.index_current_player = (
        self.index_current_player + 1 ) % len(self.players)

    def end_game(self):     #اللعبة خلصت خالص
        for player in self.players:
            if player.score >= self.max_score:
                return True
        return False
   
    def Pull_cards(self,player):    #السحب من البنك
        legal_moves = self.ai.get_legal_moves(player.hand, self.border)
        while not legal_moves:
            if len(self.dominoes_bank) == 0:
                return False
            domino = self.dominoes_bank.pop()
            player.add_to_hand(domino)
            legal_moves = self.ai.get_legal_moves(player.hand, self.border)

        legal_moves = self.ai.get_legal_moves(
            player.hand, self.border
        )
        return True
    def play(self, card_index=None, choice=None):

     if not self.players:
        return

     if not self.border.cards_on_border and not any(player.hand for player in self.players):
        self.start_game()

     player = self.players[self.index_current_player]

    # 1. Get legal moves
     legal_moves = self.ai.get_legal_moves(player.hand, self.border)

    # 2. Draw cards if no legal moves
     if not legal_moves:
        has_move = self.Pull_cards(player)

        if has_move:
            legal_moves = self.ai.get_legal_moves(player.hand, self.border)

    # 3. If no moves, check round
     if not legal_moves:

        if self.end_round():

            if self.end_game():
                return

            self.restart_round()

        else:
            self.switch_player()

        return

    # 4. Choose move
     if player.is_computer:

        card, side = self.ai.choose_move(player.hand, self.border)

        if card is None:
            return

     else:

        if card_index is None or card_index < 0 or card_index >= len(player.hand):
            return

        card = player.hand[card_index]

        # First move
        if not self.border.cards_on_border:
            side = "first"

        else:

            if choice not in [1, 2]:
                return

            if choice == 1:
                side = "left"
            else:
                side = "right"

            # Check if selected card can be played on chosen side
            if (card, side) not in legal_moves:
                return

    # 5. Place domino on border
     if side == "first":

        self.border.cards_on_border.append(card)
        self.border.left = card.down
        self.border.right = card.up

     elif side == "left":

        if card.up != self.border.left:
            card.flip()

        self.border.add_left(card)

     elif side == "right":

        if card.down != self.border.right:
            card.flip()

        self.border.add_right(card)

    # 6. Remove card from hand
     player.hand.remove(card)

    # 7. Check if round ended
     if self.end_round():

        if self.end_game():
            return

        self.restart_round()

     else:
        self.switch_player()    



        


