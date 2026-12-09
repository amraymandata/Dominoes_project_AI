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

    def start_game(self):
        # Initialize the game, shuffle dominoes, and distribute to players
        self.border = d.border()
        self.index_current_player = 0
        self.dominoes_bank = [d.domino(i, j) for i in range(7) for j in range(i, 7)]
        random.shuffle(self.dominoes_bank)
        for player in self.players:
            for i in range(7):
                #  مفروض تطلع بره 
                player.score = 0 
                player.add_to_hand(self.dominoes_bank.pop())

    def restart_round(self):
        self.border = d.border()
        self.dominoes_bank = [d.domino(i, j) for i in range(7) for j in range(i, 7)]
        random.shuffle(self.dominoes_bank)
        for player in self.players:
            player.hand = []
            for i in range(7):
                player.add_to_hand(self.dominoes_bank.pop())
    
    def update_score(self):
          self.players[self.index_current_player].score += self.players[self.index_current_player - 1].sum_of_hand() 
          self.players[self.index_current_player - 1 ].score += self.players[self.index_current_player].sum_of_hand()
    # def update_score(self): دى اوضح واحسا 
    # current_player = self.players[self.index_current_player]
    # previous_player = self.players[
    #     (self.index_current_player - 1) % len(self.players)
    # ]
    # current_points = current_player.sum_of_hand()
    # previous_points = previous_player.sum_of_hand()
    # current_player.score += previous_points
    # previous_player.score += current_points   
    
    # دى حاله واحده من حالات القفل لازم نعمل فى حسابنا البنك 
    def end_round(self):
        if len(self.players[self.index_current_player].hand) == 0:
            self.update_score()
            return True
        if self.border.left == self.border.right:

            check_counter = 0
            for domino in self.border.cards_on_border:
                if domino.up == self.border.left or domino.down == self.border.left:
                    check_counter += 1
            if check_counter == 7:
                self.update_score()
                return True
        return False
    
    def switch_player(self):
        self.index_current_player = self.index_current_player - 1
        # دى افضل  
#     self.index_current_player = (
#     self.index_current_player + 1
# ) % len(self.players)

    
    def end_game(self):
        for player in self.players:
            if player.score >= self.max_score:
                return True
        return False
   
    def Pull_cards(self,player):
        legal_moves = self.a.get_legal_moves(player.hand, self.border)
        while not legal_moves:
            if len(self.dominoes_bank) == 0:
                return False
            domino = self.dominoes_bank.pop()
            player.add_to_hand(domino)
            legal_moves = self.ai.get_legal_moves(player.hand, self.border)

        return True
        



        


