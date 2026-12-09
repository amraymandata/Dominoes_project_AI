import tkinter as tk

PIPS = {
    0: [],
    1: [(1, 1)],
    2: [(0, 0), (2, 2)],
    3: [(0, 0), (1, 1), (2, 2)],
    4: [(0, 0), (0, 2), (2, 0), (2, 2)],
    5: [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)],
    6: [(0, 0), (0, 2), (1, 0), (1, 2), (2, 0), (2, 2)],
}


class GUI:
    # تاخد قايمة كروت اللاعب وقايمة كروت الترابيزة وعدد كروت الخصم
    def __init__(self, hand, board, opponent_count):
        self.hand = hand
        self.board = board
        self.opponent_count = opponent_count

        self.root = tk.Tk()
        self.root.title("Dominoes")
        self.root.configure(bg="#0b6e4f")
        self.build()
        self.refresh()

    # تبني أماكن الشاشة (إيد الخصم، الترابيزة، إيد اللاعب، الأزرار)
    def build(self):
        self.opponent_frame = tk.Frame(self.root, bg="#0b6e4f")
        self.opponent_frame.pack(pady=10)

        self.board_frame = tk.Frame(self.root, bg="#095a40", width=900, height=100)
        self.board_frame.pack(pady=10, padx=10, fill="x")

        self.hand_frame = tk.Frame(self.root, bg="#0b6e4f")
        self.hand_frame.pack(pady=10)

        buttons = tk.Frame(self.root, bg="#0b6e4f")
        buttons.pack(pady=10)
        tk.Button(buttons, text="اسحب من البنك", command=self.on_draw).pack(side="left", padx=10)
        tk.Button(buttons, text="باس", command=self.on_pass).pack(side="left", padx=5)

    # تمسح الكروت القديمة وترسم الكروت من جديد حسب القوايم
    def refresh(self):
        for frame in (self.opponent_frame, self.board_frame, self.hand_frame):
            for widget in frame.winfo_children():
                widget.destroy()

        for i in range(self.opponent_count):
            card = self.create_card(self.opponent_frame, 0, 0, vertical=True, face_up=False)
            card.pack(side="left", padx=3)

        for domino in self.board:
            card = self.create_card(self.board_frame, domino.up, domino.down, vertical=False)
            card.pack(side="left", padx=2, pady=10)

        for domino in self.hand:
            card = self.create_card(self.hand_frame, domino.up, domino.down, vertical=True)
            card.pack(side="left", padx=3)
            card.bind("<Button-1>", lambda event, d=domino: self.on_card_click(d))

    # ترجع كارت دومينو مرسوم (Canvas) فيه النقط
    def create_card(self, parent, up, down, vertical=True, face_up=True):
        if vertical:
            width, height = 40, 80
        else:
            width, height = 80, 40
        card = tk.Canvas(parent, width=width, height=height, bg="white" if face_up else "#444", highlightthickness=2, highlightbackground="black")

        if not face_up:
            return card

        if vertical:
            card.create_line(4, 40, 36, 40)
            self.draw_pips(card, 0, 0, up)
            self.draw_pips(card, 0, 40, down)
        else:
            card.create_line(40, 4, 40, 36)
            self.draw_pips(card, 0, 0, down)
            self.draw_pips(card, 40, 0, up)
        return card

    # ترسم نقط رقم واحد جوه مربع 40x40 بادئ من x, y
    def draw_pips(self, card, x, y, number):
        for row, col in PIPS[number]:
            cx = x + 10 * (col + 1)
            cy = y + 10 * (row + 1)
            card.create_oval(cx - 4, cy - 4, cx + 4, cy + 4, fill="black")

    # اللوجيك بتاعك: لما اللاعب يدوس على كارت (domino هو الكارت اللي اتداس عليه)
    def on_card_click(self, domino):
        pass

    # اللوجيك بتاعك: لما اللاعب يدوس اسحب من البنك
    def on_draw(self):
        pass

    # اللوجيك بتاعك: لما اللاعب يدوس باس
    def on_pass(self):
        pass

    # تشغل الشباك
    def run(self):
        self.root.mainloop()
