import domino as d
import gui

hand = [d.domino(6, 6), d.domino(3, 5), d.domino(0, 2), d.domino(1, 4), d.domino(2, 2), d.domino(0, 0), d.domino(5, 6)]
board = [d.domino(1, 3), d.domino(3, 4), d.domino(4, 4)]

window = gui.GUI(hand, board, opponent_count=7)
window.run()
