import tkinter as tk
from tkinter import messagebox
import game as g
import player as p


class DominoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Dominoes")
        self.root.geometry("950x700")
        self.root.configure(bg="#111d16")

        self.game = g.Game()
        self.player1 = p.Player("You")
        self.player2 = p.Player("Computer", is_computer=True)
        self.game.add_player(self.player1)
        self.game.add_player(self.player2)

        self.selected_card = None

        self._build_ui()
        self.new_round()

    def _draw_rounded_rect(self, cv, x1, y1, x2, y2, r, **kwargs):
        points = [
            x1 + r, y1,
            x2 - r, y1,
            x2, y1,
            x2, y1 + r,
            x2, y2 - r,
            x2, y2,
            x2 - r, y2,
            x1 + r, y2,
            x1, y2,
            x1, y2 - r,
            x1, y1 + r,
            x1, y1
        ]
        return cv.create_polygon(points, smooth=True, **kwargs)

    def _build_ui(self):
        top_frame = tk.Frame(self.root, bg="#0a120e", pady=10, padx=15)
        top_frame.pack(side=tk.TOP, fill=tk.X)

        self.bot_label = tk.Label(top_frame, text="Computer: 7 tiles", font=("Arial", 12, "bold"), fg="#f1f5f2", bg="#0a120e")
        self.bot_label.pack(side=tk.LEFT)

        self.bank_label = tk.Label(top_frame, text="Bank: 14", font=("Arial", 12, "bold"), fg="#e9c46a", bg="#0a120e")
        self.bank_label.pack(side=tk.LEFT, padx=20)

        info_frame = tk.Frame(top_frame, bg="#0a120e")
        info_frame.pack(side=tk.RIGHT)

        self.score_label = tk.Label(info_frame, text="Score -> Amr: 0 | Computer: 0", font=("Arial", 12, "bold"),
                                    fg="#a8dadc", bg="#0a120e", anchor="e")
        self.score_label.pack(anchor="e")

        self.status_label = tk.Label(info_frame, text="Welcome to Dominoes!", font=("Arial", 11, "bold"),
                                     fg="#e9c46a", bg="#0a120e", anchor="e")
        self.status_label.pack(anchor="e", pady=(4, 0))

        self.computer_cards_frame = tk.Frame(self.root, bg="#111d16")
        self.computer_cards_frame.pack(side=tk.TOP, pady=8)

        self.hand_frame = tk.Frame(self.root, bg="#0a120e", pady=10, padx=12,
                                   highlightbackground="#1e3327", highlightthickness=1)
        self.hand_frame.pack(side=tk.BOTTOM, pady=(4, 12))

        tk.Label(self.root, text="Your Hand", font=("Arial", 11, "bold"), fg="#d8f3dc", bg="#111d16").pack(side=tk.BOTTOM, pady=(5, 2))

        # أزرار التحكم بنفس المظهر المجسم في الصورة
        ctrl_frame = tk.Frame(self.root, bg="#111d16", pady=5)
        ctrl_frame.pack(side=tk.BOTTOM)

        btn_style = {
            "font": ("Arial", 11, "bold"),
            "padx": 16,
            "pady": 7,
            "cursor": "hand2",
            "bd": 0,
            "relief": tk.FLAT,
            "disabledforeground": "#73827a"
        }

        self.left_button = tk.Button(ctrl_frame, text="Play Left", bg="#2c3832", fg="white",
                                     activebackground="#238276", activeforeground="white",
                                     state=tk.DISABLED, command=lambda: self.play_card("left"), **btn_style)
        self.left_button.pack(side=tk.LEFT, padx=6)

        self.right_button = tk.Button(ctrl_frame, text="Play Right", bg="#2c3832", fg="white",
                                      activebackground="#238276", activeforeground="white",
                                      state=tk.DISABLED, command=lambda: self.play_card("right"), **btn_style)
        self.right_button.pack(side=tk.LEFT, padx=6)

        tk.Button(ctrl_frame, text="New Game", bg="#e65c3e", fg="white",
                  activebackground="#c94b30", activeforeground="white",
                  command=self.reset_match, **btn_style).pack(side=tk.LEFT, padx=6)

        middle_frame = tk.Frame(self.root, bg="#111d16")
        middle_frame.pack(side=tk.TOP, fill=tk.BOTH, expand=True, padx=20, pady=8)

        self.bank_cards_frame = tk.Frame(middle_frame, bg="#111d16")
        self.bank_cards_frame.pack(side=tk.RIGHT, fill=tk.Y, padx=(10, 0))

        # إطار خشبي دافئ حول طاولة اللعب الخضراء
        board_container = tk.Frame(middle_frame, bg="#6b4423", bd=2, relief=tk.SOLID,
                                   highlightbackground="#8a5a32", highlightthickness=1)
        board_container.pack(side=tk.LEFT, fill=tk.BOTH, expand=True)

        self.board_canvas = tk.Canvas(board_container, bg="#1e462d", highlightthickness=0)
        h_scroll = tk.Scrollbar(board_container, orient=tk.HORIZONTAL, command=self.board_canvas.xview,
                                bg="#163522", troughcolor="#14301f", activebackground="#2b5e3e")
        self.board_canvas.configure(xscrollcommand=h_scroll.set)

        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.board_canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.board_inner = tk.Frame(self.board_canvas, bg="#1e462d")
        self.board_canvas.create_window((15, 85), window=self.board_inner, anchor="nw")
        self.board_inner.bind("<Configure>", lambda e: self.board_canvas.configure(scrollregion=self.board_canvas.bbox("all")))

    def reset_match(self):
        self.new_round()

    def new_round(self):
        self.game.start_game()
        self.selected_card = None
        self.status_label.config(text="A new game has started.")
        self.refresh_ui()
        self._schedule_computer()

    def _draw_pips(self, cv, x0, y0, size, n, color, horizontal):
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
            cv.create_text(x0 + size / 2, y0 + size / 2, text=str(n), fill=color, font=("Arial", 14, "bold"))
            return
        r = max(3.2, size * 0.088)
        for row, col in layouts[n]:
            cx = x0 + size * (0.25 + 0.25 * col)
            cy = y0 + size * (0.25 + 0.25 * row)
            # لمعة خفيفة أسفل النقطة لتبدو محفورة داخل العاج
            cv.create_oval(cx - r, cy - r + 1, cx + r, cy + r + 1, fill="#fffdf7", outline="")
            cv.create_oval(cx - r, cy - r, cx + r, cy + r, fill=color, outline=color)

    def _create_card_widget(self, parent, card, is_hand=False):
        is_selected = (is_hand and self.selected_card == card)

        # ألوان العاج والظل والتحديد مطابقة للصورة
        base_edge = "#d9822b" if is_selected else "#b8ab8e"
        face_color = "#ffe89e" if is_selected else "#f5eedc"
        inner_highlight = "#fff7d6" if is_selected else "#fbf8f0"
        border_outline = "#e65c3e" if is_selected else "#7d7158"

        half = 44
        is_double = (card.up == card.down)
        vertical = is_hand or is_double

        if vertical:
            w, h = half, half * 2
        else:
            w, h = half * 2, half

        parent_bg = parent.cget("bg")
        cv = tk.Canvas(parent, width=w + 2, height=h + 4, bg=parent_bg, highlightthickness=0)

        # 1. ظل سفلي ناعم تحت القطعة
        self._draw_rounded_rect(cv, 2, 4, w + 1, h + 3, r=10, fill="#050907", outline="")
        # 2. سمك/حافة القطعة المجسمة (3D Edge)
        self._draw_rounded_rect(cv, 1, 2, w, h + 2, r=10, fill=base_edge, outline=border_outline, width=1)
        # 3. الوجه العاجي الرئيسي للقطعة
        self._draw_rounded_rect(cv, 1, 1, w, h - 1, r=10, fill=face_color, outline=inner_highlight, width=1)

        if vertical:
            # خط الفصل الأفقي المجسم
            cv.create_line(7, half, w - 6, half, fill="#222b38", width=2)
            cv.create_line(7, half + 1, w - 6, half + 1, fill="#ffffff", width=1)
            self._draw_pips(cv, 1, 0, half, card.up, "#1a2536", False)
            self._draw_pips(cv, 1, half, half, card.down, "#1a2536", False)
        else:
            # خط الفصل الرأسي المجسم على الطاولة
            cv.create_line(half, 7, half, h - 6, fill="#222b38", width=2)
            cv.create_line(half + 1, 7, half + 1, h - 6, fill="#ffffff", width=1)
            self._draw_pips(cv, 0, 0, half, card.down, "#1a2536", True)
            self._draw_pips(cv, half, 0, half, card.up, "#1a2536", True)

        if is_hand:
            cv.config(cursor="hand2")
            cv.bind("<Button-1>", lambda e, c=card: self.select_card(c))

        return cv

    def refresh_ui(self):
        bank_count = len(self.game.dominoes_bank)

        self.bot_label.config(text=f"Computer: {len(self.player2.hand)} tiles")
        self.bank_label.config(text=f"Bank: {bank_count}")
        self.score_label.config(text=f"Score -> {self.player1.name}: {self.player1.score} | {self.player2.name}: {self.player2.score}")

        for frame in (self.computer_cards_frame, self.bank_cards_frame):
            for w in frame.winfo_children():
                w.destroy()

        tk.Label(self.computer_cards_frame, text="Computer:", fg="#b7c996",
                 bg="#111d16", font=("Arial", 10, "bold")).pack(side=tk.LEFT, padx=6)
        self._show_hidden_cards(self.computer_cards_frame, len(self.player2.hand))

        # البنك بشكل رأسي
        tk.Label(self.bank_cards_frame, text="Bank:", fg="#b7c996",
                 bg="#111d16", font=("Arial", 10, "bold")).pack(side=tk.TOP, pady=(0, 4))
        self._show_hidden_cards(self.bank_cards_frame, bank_count, vertical=True)

        for w in self.board_inner.winfo_children():
            w.destroy()
        for card in self.game.border.cards_on_border:
            self._create_card_widget(self.board_inner, card, is_hand=False).pack(side=tk.LEFT, padx=2)

        for w in self.hand_frame.winfo_children():
            w.destroy()
        for card in self.player1.hand:
            self._create_card_widget(self.hand_frame, card, is_hand=True).pack(side=tk.LEFT, padx=4)

        self._update_side_buttons()

    def _show_hidden_cards(self, parent, count, vertical=False):
        parent_bg = parent.cget("bg")
        for i in range(count):
            if vertical:
                w, h = 42, 13
                cv = tk.Canvas(parent, width=w, height=h + 2, bg=parent_bg, highlightthickness=0)
                self._draw_rounded_rect(cv, 1, 2, w - 1, h + 1, r=4, fill="#9e9176", outline="#5c5342")
                self._draw_rounded_rect(cv, 1, 1, w - 1, h - 1, r=4, fill="#f2ead7", outline="#ded4bc")
                cv.create_line(6, (h - 1) / 2, w - 6, (h - 1) / 2, fill="#d8ccb4", width=1)
                cv.pack(side=tk.TOP, pady=0)
            else:
                w, h = 23, 40
                cv = tk.Canvas(parent, width=w + 2, height=h + 2, bg=parent_bg, highlightthickness=0)
                self._draw_rounded_rect(cv, 2, 3, w + 1, h + 1, r=5, fill="#070d0a", outline="")
                self._draw_rounded_rect(cv, 1, 2, w, h, r=5, fill="#b0a386", outline="#6e6450")
                self._draw_rounded_rect(cv, 1, 1, w, h - 1, r=5, fill="#f2ead7", outline="#faf6ec")
                # زخرفة هندسية خفيفة على ضهر القطعة زي الصورة
                cv.create_rectangle(4, 4, w - 3, h - 4, outline="#dfd5be", width=1)
                cx, cy = (w + 1) / 2, h / 2
                cv.create_polygon(cx, cy - 6, cx + 4, cy, cx, cy + 6, cx - 4, cy,
                                  fill="", outline="#d6cab0", width=1)
                cv.pack(side=tk.LEFT, padx=2)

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
        color = "#2a9d8f" if both_sides else "#2c3832"
        self.left_button.config(state=state, bg=color)
        self.right_button.config(state=state, bg=color)

    def select_card(self, card):
        if self.game.index_current_player != 0:
            return

        hand = self.player1.hand
        idx = hand.index(card)

        if not self.game.border.cards_on_border:
            self.game.play(idx)
            self._after_human_move()
            return

        sides = self._valid_sides(card)

        if not sides:
            self.status_label.config(text="This tile can't be played!")
            if not self.game.ai.get_legal_moves(hand, self.game.border):
                self.game.play()
                self._after_human_move()
            return

        if len(sides) == 2:
            self.selected_card = card
            self.refresh_ui()
            return

        side = next(iter(sides))
        self.game.play(idx, 1 if side == "left" else 2)
        self._after_human_move()

    def play_card(self, side):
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
            self.status_label.config(text="No playable tile - drawing from the bank...")
            self.root.after(700, self._auto_draw)
        else:
            self.status_label.config(text="Your turn!")

    def _auto_draw(self):
        if self.game.index_current_player != 0:
            return
        self.game.play()
        self.refresh_ui()
        if self._game_over():
            return
        self._schedule_computer()

    def computer_turn(self):
        if self.game.index_current_player == 0:
            return
        self.game.play()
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