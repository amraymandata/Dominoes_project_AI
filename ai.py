class DominoAI:

    def get_legal_moves(self, hand, border):    #نشوف ايه اللعب اللي ممكن الكمبيوتر نفسه يلعبها
        moves = []

        if border.left == -1 and border.right == -1:
            for card in hand:
                moves.append((card, "first"))
            return moves

        for card in hand:
            if card.up == border.left or card.down == border.left:
                moves.append((card, "left"))

            if card.down == border.right or card.up == border.right:
                moves.append((card, "right"))

        return moves

    def new_ends(self, card, side, border):    #شكل اللعب المتاح لي على الارض

        new_left = border.left
        new_right = border.right

        if side == "first":
            new_left = card.down
            new_right = card.up

        elif side == "left":
            if card.up == border.left:
                new_left = card.down
            else:
                new_left = card.up

        elif side == "right":
            if card.down == border.right:
                new_right = card.up
            else:
                new_right = card.down

        return new_left, new_right

    def unseen_matching_count(self, number, hand, border):      #
        known = set()     #بنجمع الورق اللي احنا عارفينه

        for card in hand:
            known.add(tuple(sorted((card.up, card.down))))      #بنضيف الورق اللي عارفينه

        for card in border.cards_on_border:
            known.add(tuple(sorted((card.up, card.down))))

        count = 0
        for first in range(7):
            for second in range(first, 7):
                pair = (first, second)
                if pair not in known and number in pair:         #بنشوف الورق لو مش عارفينه بنزود كاونتر
                    count += 1

        return count

    def evaluate_move(self, card, side, hand, border):       #بيدي قيم لللعب الحلو عشان يعرف ايه احلى لعبة يلعبها 
        new_left, new_right = self.new_ends(card, side, border)

        remaining_hand = []

        for remain in hand:      
            if remain is not card:
             remaining_hand.append(remain)     #بنحدث الورق اللي ف ايد الكمبيوتر بعد ما بيلعب اللعبة

        future_moves = 0         #بيعمل حساب اللعب اللي اقدر العبه بعد كدة
        for other in remaining_hand:
            can_play_left = (
                other.up == new_left or other.down == new_left
            )
            can_play_right = (
                other.up == new_right or other.down == new_right
            )
            if can_play_left or can_play_right:
                future_moves += 1

        points = card.up + card.down          

        left_risk = self.unseen_matching_count(new_left, hand, border)
        right_risk = self.unseen_matching_count(new_right, hand, border)
        opponent_risk = left_risk + right_risk

        score = (points * 2) + (future_moves * 4) - (opponent_risk * 1.5)       #بيحسب سكور وهمي لكل لعبة يقدر يلعبها

        return score

    def choose_move(self, hand, border):         #بيختار لعبة فعلية يلعبها
        moves = self.get_legal_moves(hand, border)

        if not moves:
            return False

        best_card = None
        best_side = None
        best_score = float("-inf")

        for card, side in moves:
            score = self.evaluate_move(card, side, hand, border)

            if score > best_score:
                best_score = score
                best_card = card
                best_side = side

        if best_side == "left" and best_card.down == border.left:
            best_card.flip()

        elif best_side == "right" and best_card.up == border.right:
            best_card.flip()

        return best_card, best_side
