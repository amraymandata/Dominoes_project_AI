import tkinter as tk
from tkinter import messagebox
import game as g
import player as p


class DominoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Dominoes")
        self.root.geometry("950x700")
        self.root.configure(bg="#20070A")  # خلفية ترابيزة خضراء

        # تجهيز اللوجيك الخاص بك
        self.game = g.Game()
        self.player1 = p.Player("You")
        self.player2 = p.Player("Computer", is_computer=True)
        self.game.add_player(self.player1)
        self.game.add_player(self.player2)

        self.selected_card = None

        self._build_ui()
        self.new_round()

    def _build_ui(self):
        # الشريط العلوي: عدد ورق الكمبيوتر والسوق على الشمال، والاسكور والرسالة على اليمين
        top_frame = tk.Frame(self.root, bg="#060e0b", pady=10, padx=15)
        top_frame.pack(side=tk.TOP, fill=tk.X)

        self.bot_label = tk.Label(top_frame, text="Computer: 7 tiles", font=("Arial", 12, "bold"), fg="white", bg="#060e0b")
        self.bot_label.pack(side=tk.LEFT)

        self.bank_label = tk.Label(top_frame, text="Bank: 14", font=("Arial", 12, "bold"), fg="#ffd166", bg="#060e0b")
        self.bank_label.pack(side=tk.LEFT, padx=20)

        # الاسكور + الجملة اللي تحته في اليمين فوق
        info_frame = tk.Frame(top_frame, bg="#060e0b")
        info_frame.pack(side=tk.RIGHT)

        self.score_label = tk.Label(info_frame, text="Score -> Amr: 0 | Computer: 0", font=("Arial", 12, "bold"),
                                    fg="#a8dadc", bg="#060e0b", anchor="e")
        self.score_label.pack(anchor="e")

        self.status_label = tk.Label(info_frame, text="Welcome to Dominoes!", font=("Arial", 11, "bold"),
                                     fg="white", bg="#060e0b", anchor="e")
        self.status_label.pack(anchor="e", pady=(4, 0))

        # ورق الكمبيوتر في السنتر فوق (من غير fill عشان يتوسّط)
        self.computer_cards_frame = tk.Frame(self.root, bg="#20070A")
        self.computer_cards_frame.pack(side=tk.TOP, pady=8)

        # الأجزاء السفلية بتتحزم الأول عشان تفضل ظاهرة دايماً
        # ورق اللاعب في السنتر تحت (من غير fill عشان يتوسّط)
        self.hand_frame = tk.Frame(self.root, bg="#060e0b", pady=12, padx=10)
        self.hand_frame.pack(side=tk.BOTTOM, pady=10)

        tk.Label(self.root, text="Your Hand", font=("Arial", 11, "bold"), fg="#d8f3dc", bg="#20070A").pack(side=tk.BOTTOM, pady=(5, 0))

        # أزرار التحكم
        ctrl_frame = tk.Frame(self.root, bg="#20070A", pady=5)
        ctrl_frame.pack(side=tk.BOTTOM)

        btn_style = {"font": ("Arial", 11, "bold"), "padx": 12, "pady": 6, "cursor": "hand2"}

        self.left_button = tk.Button(ctrl_frame, text="Play Left", bg="#777777", fg="white", state=tk.DISABLED,
                                     command=lambda: self.play_card("left"), **btn_style)
        self.left_button.pack(side=tk.LEFT, padx=5)

        self.right_button = tk.Button(ctrl_frame, text="Play Right", bg="#777777", fg="white", state=tk.DISABLED,
                                      command=lambda: self.play_card("right"), **btn_style)
        self.right_button.pack(side=tk.LEFT, padx=5)

        tk.Button(ctrl_frame, text="New Game", bg="#e76f51", fg="white",
                  command=self.reset_match, **btn_style).pack(side=tk.LEFT, padx=5)

        # الوسط: اللوحة + ورق البنك بشكل رأسي في اليمين
        middle_frame = tk.Frame(self.root, bg="#20070A")
        middle_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.bank_cards_frame = tk.Frame(middle_frame, bg="#20070A")
        self.bank_cards_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))

        # Board area (Board) مع شريط تمرير أفقي
        board_container = tk.Frame(middle_frame, bg="#614D37", bd=3, relief=tk.SUNKEN)
        board_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.board_canvas = tk.Canvas(board_container, bg="#614D37", highlightthickness=0)
        h_scroll = tk.Scrollbar(board_container, orient=tk.HORIZONTAL, command=self.board_canvas.xview)
        self.board_canvas.configure(xscrollcommand=h_scroll.set)

        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.board_canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.board_inner = tk.Frame(self.board_canvas, bg="#614D37")
        self.board_canvas.create_window((15, 85), window=self.board_inner, anchor="nw")
        self.board_inner.bind("<Configure>", lambda e: self.board_canvas.configure(scrollregion=self.board_canvas.bbox("all")))

    def reset_match(self):
        self.new_round()

    def new_round(self):
        self.game.start_game()   # بتصفّر الاسكور وتوزّع الورق من الأول
        self.selected_card = None
        self.status_label.config(text="A new game has started.")
        self.refresh_ui()
        self._schedule_computer()

    # ---------- رسم النقط على القطعة ----------
    def _draw_pips(self, cv, x0, y0, size, n, color, horizontal):
        # مواضع النقط على شبكة 3x3 (صف، عمود)
        if horizontal:
            six = [(0, 0), (0, 1), (0, 2), (2, 0), (2, 1), (2, 2)]
        else:
            six = [(0, 0), (1, 0), (2, 0), (0, 2), (1, 2), (2, 2)]
        layouts = {
            0: [],
            1: [(1, 1)],
            2: [(0, 0), (2, 2)],
            3: [(0, 0), (1, 1), (2, 2)],
            4: [(0, 0), (0, 2), (2, 0), (2, 2)],
            5: [(0, 0), (0, 2), (1, 1), (2, 0), (2, 2)],
            6: six,
        }
        if n not in layouts:
            # احتياطي لو في رقم أكبر من 6
            cv.create_text(x0 + size / 2, y0 + size / 2, text=str(n), fill=color, font=("Arial", 14, "bold"))
            return
        r = max(3, size * 0.09)
        for row, col in layouts[n]:
            cx = x0 + size * (0.25 + 0.25 * col)
            cy = y0 + size * (0.25 + 0.25 * row)
            cv.create_oval(cx - r, cy - r, cx + r, cy + r, fill=color, outline=color)

    def _create_card_widget(self, parent, card, is_hand=False):
        is_selected = (is_hand and self.selected_card == card)
        bg_color = "#ffd166" if is_selected else "#f8f9fa"
        border_color = "#e63946" if is_selected else "#333333"
        border_w = 3 if is_selected else 1

        half = 44  # حجم نص القطعة
        is_double = (card.up == card.down)
        vertical = is_hand or is_double

        if vertical:
            w, h = half, half * 2
        else:
            w, h = half * 2, half

        cv = tk.Canvas(parent, width=w, height=h, bg=bg_color, highlightthickness=0)
        cv.create_rectangle(1, 1, w - 1, h - 1, outline=border_color, width=border_w)

        if vertical:
            # فوق = up ، تحت = down
            cv.create_line(6, half, w - 6, half, fill="#333333", width=2)
            self._draw_pips(cv, 0, 0, half, card.up, "#1d3557", False)
            self._draw_pips(cv, 0, half, half, card.down, "#e63946", False)
        else:
            # على اللوحة: الشمال = down ، اليمين = up (زي ما play بتحطها)
            cv.create_line(half, 6, half, h - 6, fill="#333333", width=2)
            self._draw_pips(cv, 0, 0, half, card.down, "#1d3557", True)
            self._draw_pips(cv, half, 0, half, card.up, "#e63946", True)

        if is_hand:
            cv.config(cursor="hand2")
            cv.bind("<Button-1>", lambda e, c=card: self.select_card(c))

        return cv

    def refresh_ui(self):
        bank_count = len(self.game.dominoes_bank)

        self.bot_label.config(text=f"Computer: {len(self.player2.hand)} tiles")
        self.bank_label.config(text=f"Bank: {bank_count}")
        self.score_label.config(text=f"Score -> {self.player1.name}: {self.player1.score} | {self.player2.name}: {self.player2.score}")

        # Show the backs of the computer's tiles and bank tiles.
        for frame in (self.computer_cards_frame, self.bank_cards_frame):
            for w in frame.winfo_children():
                w.destroy()

        tk.Label(self.computer_cards_frame, text="Computer:", fg="white",
                 bg="#491017", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=4)
        self._show_hidden_cards(self.computer_cards_frame, len(self.player2.hand))

        # البنك بشكل رأسي
        tk.Label(self.bank_cards_frame, text="Bank:", fg="white",
                 bg="#491017", font=("Arial", 10, "bold")).pack(side=tk.TOP, pady=(0, 4))
        self._show_hidden_cards(self.bank_cards_frame, bank_count, vertical=True)

        # تحديث اللوحة
        for w in self.board_inner.winfo_children():
            w.destroy()
        for card in self.game.border.cards_on_border:
            self._create_card_widget(self.board_inner, card, is_hand=False).pack(side=tk.LEFT, padx=3)

        # تحديث يد اللاعب
        for w in self.hand_frame.winfo_children():
            w.destroy()
        for card in self.player1.hand:
            self._create_card_widget(self.hand_frame, card, is_hand=True).pack(side=tk.LEFT, padx=5)

        self._update_side_buttons()

    def _show_hidden_cards(self, parent, count, vertical=False):
        for i in range(count):
            if vertical:
                card_back = tk.Frame(parent, bg="#DDE2E7", width=40, height=12,
                                     highlightbackground="#dce6f1", highlightthickness=1)
                card_back.pack(side=tk.TOP, pady=1)
            else:
                card_back = tk.Frame(parent, bg="#DDE2E7", width=22, height=38,
                                     highlightbackground="#dce6f1", highlightthickness=1)
                card_back.pack(side=tk.LEFT, padx=2)
            card_back.pack_propagate(False)

    # ---------- الربط مع game.play ----------
    def _valid_sides(self, card):
        """بترجّع الجهات اللي الكارد دي تنفع فيها: {"left"} أو {"right"} أو الاتنين."""
        legal = self.game.ai.get_legal_moves(self.player1.hand, self.game.border)
        return {side for c, side in legal if c == card}

    def _update_side_buttons(self):
        both_sides = False
        if self.selected_card and self.game.index_current_player == 0:
            sides = self._valid_sides(self.selected_card)
            both_sides = ("left" in sides and "right" in sides)

        state = tk.NORMAL if both_sides else tk.DISABLED
        color = "#2a9d8f" if both_sides else "#777777"
        self.left_button.config(state=state, bg=color)
        self.right_button.config(state=state, bg=color)

    def select_card(self, card):
        if self.game.index_current_player != 0:
            return

        hand = self.player1.hand
        idx = hand.index(card)

        # أول حركة في الراوند: اللوحة فاضية
        if not self.game.border.cards_on_border:
            self.game.play(idx)
            self._after_human_move()
            return

        sides = self._valid_sides(card)

        if not sides:
            self.status_label.config(text="This tile can't be played!")
            # لو معاك ولا كارت ينفع، play بتسحب من البنك أو بتعدي الدور
            if not self.game.ai.get_legal_moves(hand, self.game.border):
                self.game.play()
                self._after_human_move()
            return

        if len(sides) == 2:
            # ينفع من الجنبين: نفعّل الزراريين ونستنى الاختيار
            self.selected_card = card
            self.refresh_ui()
            return

        side = next(iter(sides))
        self.game.play(idx, 1 if side == "left" else 2)
        self._after_human_move()

    def play_card(self, side):
        # بتتنادى من زرار Left / Right
        if not self.selected_card or self.game.index_current_player != 0:
            return
        idx = self.player1.hand.index(self.selected_card)
        self.game.play(idx, 1 if side == "left" else 2)
        self._after_human_move()

    def _after_human_move(self):
        self.selected_card = None
        self.refresh_ui()
        if self._game_over():
            return
        self._schedule_computer()

    def _schedule_computer(self):
        if self.game.index_current_player != 0:
            self.status_label.config(text="Computer turn...")
            self.root.after(700, self.computer_turn)
        elif not self.game.ai.get_legal_moves(self.player1.hand, self.game.border):
            # مفيش ولا كارت ينفع: نسحب من البنك أو نعدي الدور تلقائي
            self.status_label.config(text="No playable tile - drawing from the bank...")
            self.root.after(700, self._auto_draw)
        else:
            self.status_label.config(text="Your turn!")

    def _auto_draw(self):
        if self.game.index_current_player != 0:
            return
        self.game.play()          # بتسحب لحد ما يطلع كارت ينفع، أو بتعدي الدور
        self.refresh_ui()
        if self._game_over():
            return
        self._schedule_computer()

    def computer_turn(self):
        if self.game.index_current_player == 0:
            return
        self.game.play()          # الكمبيوتر بيلعب لوحده جوه play
        self.refresh_ui()
        if self._game_over():
            return
        self._schedule_computer()

    def _game_over(self):
        """لو اللعبة خلصت (حد وصل لـ max_score) نعرض الفايز ونبدأ لعبة جديدة."""
        if not self.game.end_game():
            return False

        s1, s2 = self.player1.score, self.player2.score
        if s1 > s2:
            messagebox.showinfo("Congratulations!", f"You won the match! ({s1} - {s2})")
        elif s2 > s1:
            messagebox.showinfo("Match Over", f"Computer won the match! ({s2} - {s1})")
        else:
            messagebox.showinfo("Match Over", f"The match ended in a tie! ({s1} - {s2})")

        self.new_round()
        return True