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
        self.player2 = p.Player("Computer", in_computer=True)
        self.game.add_player(self.player1)
        self.game.add_player(self.player2)

        self.selected_card = None
        self.target_score = 50
        self.total_scores = [0, 0]
        self.round_over = False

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

        self.left_button = tk.Button(ctrl_frame, text="Play Left", bg="#2a9d8f", fg="white",
                                     command=lambda: self.play_card("left"), **btn_style)
        self.left_button.pack(side=tk.LEFT, padx=5)

        self.right_button = tk.Button(ctrl_frame, text="Play Right", bg="#2a9d8f", fg="white",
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
        self.total_scores = [0, 0]
        self.new_round()

    def new_round(self):
        self.game.start_game()
        self.selected_card = None
        self.round_over = False
        self.status_label.config(text="A new round has started. Your turn!")
        self.refresh_ui()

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
        is_double = (card.left == card.right)
        vertical = is_hand or is_double

        if vertical:
            w, h = half, half * 2
        else:
            w, h = half * 2, half

        cv = tk.Canvas(parent, width=w, height=h, bg=bg_color, highlightthickness=0)
        cv.create_rectangle(1, 1, w - 1, h - 1, outline=border_color, width=border_w)

        if vertical:
            cv.create_line(6, half, w - 6, half, fill="#333333", width=2)
            self._draw_pips(cv, 0, 0, half, card.left, "#1d3557", False)
            self._draw_pips(cv, 0, half, half, card.right, "#e63946", False)
        else:
            cv.create_line(half, 6, half, h - 6, fill="#333333", width=2)
            self._draw_pips(cv, 0, 0, half, card.left, "#1d3557", True)
            self._draw_pips(cv, half, 0, half, card.right, "#e63946", True)

        if is_hand:
            cv.config(cursor="hand2")
            cv.bind("<Button-1>", lambda e, c=card: self.select_card(c))

        return cv

    def refresh_ui(self):
        self.bot_label.config(text=f"Computer: {len(self.player2.hand)} tiles")
        self.bank_label.config(text=f"Bank: {len(self.game.dominoesbank)}")
        self.score_label.config(text=f"Score -> {self.player1.name}: {self.total_scores[0]} | {self.player2.name}: {self.total_scores[1]}")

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
        self._show_hidden_cards(self.bank_cards_frame, len(self.game.dominoesbank), vertical=True)

        # تحديث اللوحة
        for w in self.board_inner.winfo_children():
            w.destroy()
        for card in self.game.border.list:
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

    def _update_side_buttons(self):
        left_enabled = False
        right_enabled = False

        if self.selected_card and self.game.border.list:
            first_card = self.game.border.list[0]
            last_card = self.game.border.list[-1]

            left_value = first_card.left
            right_value = last_card.right

            left_enabled = (self.selected_card.left == left_value or
                            self.selected_card.right == left_value)
            right_enabled = (self.selected_card.left == right_value or
                             self.selected_card.right == right_value)

        if self.round_over or self.game.current_player_index != 0:
            left_enabled = False
            right_enabled = False

        self.left_button.config(state=tk.NORMAL if left_enabled else tk.DISABLED,
                                bg="#2a9d8f" if left_enabled else "#777777")
        self.right_button.config(state=tk.NORMAL if right_enabled else tk.DISABLED,
                                 bg="#2a9d8f" if right_enabled else "#777777")

    def select_card(self, card):
        if self.round_over or self.game.current_player_index != 0:
            return
        self.selected_card = card
        self.refresh_ui()

    def play_card(self, side):
        if self.round_over or self.game.current_player_index != 0:
            return
        if not self.selected_card:
            self.status_label.config(text="Select a tile first!")
            return

        if self.player1.put_card(self.selected_card, self.game.border, side=side):
            self.selected_card = None
            self.refresh_ui()
            if not self.check_round_end():
                self.game.next_turn()
                self.status_label.config(text="Computer turn...")
                self.root.after(700, self.bot_turn)
        else:
            self.status_label.config(text="Invalid move! The numbers do not match this side.")

    def draw_card(self):
        if self.round_over or self.game.current_player_index != 0:
            return
        if self.player1.has_card(self.game.border):
            self.status_label.config(text="You have a playable tile. You do not need to draw.")
            return
        if not self.game.dominoesbank:
            self.status_label.config(text="The bank is empty. No tile can be drawn.")
            return

        drawn = self.game.dominoesbank.pop()
        self.player1.add_card(drawn)
        self.status_label.config(text=f"You drew [{drawn.left}|{drawn.right}] from the bank.")
        self.refresh_ui()

    def pass_turn(self):
        if self.round_over or self.game.current_player_index != 0:
            return
        if self.player1.has_card(self.game.border) or len(self.game.dominoesbank) > 0:
            self.status_label.config(text="You cannot pass while a playable move or bank tiles are available.")
            return

        self.status_label.config(text="Turn passed to the computer...")
        if not self.check_round_end():
            self.game.next_turn()
            self.root.after(700, self.bot_turn)

    def bot_turn(self):
        if self.round_over or self.game.current_player_index != 1:
            return

        valid_cards = self.player2.has_card(self.game.border)
        if valid_cards:
            card = valid_cards[0]
            self.player2.put_card(card, self.game.border)
            self.status_label.config(text=f"Computer played [{card.left}|{card.right}]. Your turn!")
            self.refresh_ui()
            if not self.check_round_end():
                self.game.next_turn()
        elif len(self.game.dominoesbank) > 0:
            drawn = self.game.dominoesbank.pop()
            self.player2.add_card(drawn)
            self.status_label.config(text="Computer is drawing a tile...")
            self.refresh_ui()
            self.root.after(600, self.bot_turn)
        else:
            self.status_label.config(text="Computer has no valid move. Your turn!")
            if not self.check_round_end():
                self.game.next_turn()

    def check_round_end(self):
        p0_has = self.player1.has_card(self.game.border)
        p1_has = self.player2.has_card(self.game.border)
        bank_empty = (len(self.game.dominoesbank) == 0)

        if len(self.player1.hand) == 0 or len(self.player2.hand) == 0 or (not p0_has and not p1_has and bank_empty):
            self.round_over = True
            s0 = self.player1.calculate_score()
            s1 = self.player2.calculate_score()

            if s0 < s1:
                pts = s1 - s0
                self.total_scores[0] += pts
                msg = f"You won the round and earned {pts} points."
            elif s1 < s0:
                pts = s0 - s1
                self.total_scores[1] += pts
                msg = f"Computer won the round and earned {pts} points."
            else:
                msg = "The round ended in a tie!"

            self.refresh_ui()

            if self.total_scores[0] >= self.target_score:
                messagebox.showinfo("Congratulations!", f"You won the match! ({self.total_scores[0]} points)")
                self.reset_match()
            elif self.total_scores[1] >= self.target_score:
                messagebox.showinfo("Match Over", f"Computer won the match! ({self.total_scores[1]} points)")
                self.reset_match()
            else:
                messagebox.showinfo("Round Over", f"{msg}\nScore: {self.total_scores[0]} - {self.total_scores[1]}")
                self.new_round()
            return True
        return False