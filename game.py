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
        legal_moves = self.a.get_legal_moves(player.hand, self.border)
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
        



        


