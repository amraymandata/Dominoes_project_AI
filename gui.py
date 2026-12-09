import tkinter as tk
from tkinter import messagebox
import game as g
import player as p


class DominoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("لعبة الدومينو - Dominoes")
        self.root.geometry("950x620")
        self.root.configure(bg="#1b4d3e")  # خلفية ترابيزة خضراء

        # تجهيز اللوجيك الخاص بك
        self.game = g.Game()
        self.player1 = p.Player("Amr")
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
        # الشريط العلوي: النقاط والسوق وورق الكمبيوتر
        top_frame = tk.Frame(self.root, bg="#143a2f", pady=10, padx=15)
        top_frame.pack(fill=tk.X)

        self.bot_label = tk.Label(top_frame, text="Computer: 7 قطع", font=("Arial", 12, "bold"), fg="white", bg="#143a2f")
        self.bot_label.pack(side=tk.LEFT)

        self.score_label = tk.Label(top_frame, text="النقاط -> Amr: 0 | Computer: 0", font=("Arial", 12, "bold"), fg="#a8dadc", bg="#143a2f")
        self.score_label.pack(side=tk.LEFT, expand=True)

        self.bank_label = tk.Label(top_frame, text="البنك (السوق): 14", font=("Arial", 12, "bold"), fg="#ffd166", bg="#143a2f")
        self.bank_label.pack(side=tk.RIGHT)

        # شريط الرسائل والحالة
        self.status_label = tk.Label(self.root, text="أهلاً بك في الدومينو!", font=("Arial", 13, "bold"), fg="white", bg="#1b4d3e", pady=8)
        self.status_label.pack()

        # منطقة اللوحة (Board) مع شريط تمرير أفقي
        board_container = tk.Frame(self.root, bg="#0f2e25", bd=3, relief=tk.SUNKEN)
        board_container.pack(fill=tk.BOTH, expand=True, padx=20, pady=10)

        self.board_canvas = tk.Canvas(board_container, bg="#0f2e25", highlightthickness=0)
        h_scroll = tk.Scrollbar(board_container, orient=tk.HORIZONTAL, command=self.board_canvas.xview)
        self.board_canvas.configure(xscrollcommand=h_scroll.set)

        h_scroll.pack(side=tk.BOTTOM, fill=tk.X)
        self.board_canvas.pack(side=tk.TOP, fill=tk.BOTH, expand=True)

        self.board_inner = tk.Frame(self.board_canvas, bg="#0f2e25")
        self.board_canvas.create_window((15, 85), window=self.board_inner, anchor="nw")
        self.board_inner.bind("<Configure>", lambda e: self.board_canvas.configure(scrollregion=self.board_canvas.bbox("all")))

        # أزرار التحكم
        ctrl_frame = tk.Frame(self.root, bg="#1b4d3e", pady=5)
        ctrl_frame.pack()

        btn_style = {"font": ("Arial", 11, "bold"), "padx": 12, "pady": 6, "cursor": "hand2"}

        tk.Button(ctrl_frame, text="⬅️ العب شمال", bg="#2a9d8f", fg="white", command=lambda: self.play_card("left"), **btn_style).pack(side=tk.LEFT, padx=5)
        tk.Button(ctrl_frame, text="العب يمين ➡️", bg="#2a9d8f", fg="white", command=lambda: self.play_card("right"), **btn_style).pack(side=tk.LEFT, padx=5)
        tk.Button(ctrl_frame, text="🎴 اسحب من البنك", bg="#e9c46a", fg="black", command=self.draw_card, **btn_style).pack(side=tk.LEFT, padx=5)
        tk.Button(ctrl_frame, text="⏭️ عدّي الدور", bg="#f4a261", fg="black", command=self.pass_turn, **btn_style).pack(side=tk.LEFT, padx=5)
        tk.Button(ctrl_frame, text="🔄 جيم جديد", bg="#e76f51", fg="white", command=self.reset_match, **btn_style).pack(side=tk.LEFT, padx=5)

        # منطقة ورق اللاعب (Hand)
        tk.Label(self.root, text="قطعك (اضغط على القطعة لتحديدها ثم اضغط العب يمين أو شمال):", font=("Arial", 11), fg="#d8f3dc", bg="#1b4d3e").pack(pady=(5, 0))

        self.hand_frame = tk.Frame(self.root, bg="#143a2f", pady=12, padx=10)
        self.hand_frame.pack(fill=tk.X, padx=20, pady=10)

    def reset_match(self):
        self.total_scores = [0, 0]
        self.new_round()

    def new_round(self):
        self.game.start_game()
        self.selected_card = None
        self.round_over = False
        self.status_label.config(text="جولة جديدة بدأت! دورك تلعب.")
        self.refresh_ui()

    def _create_card_widget(self, parent, card, is_hand=False):
        is_selected = (is_hand and self.selected_card == card)
        bg_color = "#ffd166" if is_selected else "#f8f9fa"
        border_color = "#e63946" if is_selected else "#333333"

        frame = tk.Frame(parent, bg=bg_color, highlightbackground=border_color, highlightthickness=3 if is_selected else 1, padx=6, pady=4)
        is_double = (card.left == card.right)

        if is_hand or is_double:
            # رسم القطعة بالطول
            lbl1 = tk.Label(frame, text=str(card.left), font=("Arial", 14, "bold"), bg=bg_color, fg="#1d3557", width=2)
            sep = tk.Frame(frame, height=2, bg="#333333")
            lbl2 = tk.Label(frame, text=str(card.right), font=("Arial", 14, "bold"), bg=bg_color, fg="#e63946", width=2)
            lbl1.pack()
            sep.pack(fill=tk.X, pady=2)
            lbl2.pack()
            widgets = (frame, lbl1, sep, lbl2)
        else:
            # رسم القطعة بالعرض على اللوحة
            lbl1 = tk.Label(frame, text=str(card.left), font=("Arial", 14, "bold"), bg=bg_color, fg="#1d3557", width=2)
            sep = tk.Frame(frame, width=2, bg="#333333")
            lbl2 = tk.Label(frame, text=str(card.right), font=("Arial", 14, "bold"), bg=bg_color, fg="#e63946", width=2)
            lbl1.pack(side=tk.LEFT)
            sep.pack(side=tk.LEFT, fill=tk.Y, padx=2)
            lbl2.pack(side=tk.LEFT)
            widgets = (frame, lbl1, sep, lbl2)

        if is_hand:
            frame.config(cursor="hand2")
            for w in widgets:
                w.bind("<Button-1>", lambda e, c=card: self.select_card(c))

        return frame

    def refresh_ui(self):
        self.bot_label.config(text=f"Computer: {len(self.player2.hand)} قطع")
        self.bank_label.config(text=f"البنك (السوق): {len(self.game.dominoesbank)}")
        self.score_label.config(text=f"النقاط -> {self.player1.name}: {self.total_scores[0]} | {self.player2.name}: {self.total_scores[1]}")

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

    def select_card(self, card):
        if self.round_over or self.game.current_player_index != 0:
            return
        self.selected_card = card
        self.refresh_ui()

    def play_card(self, side):
        if self.round_over or self.game.current_player_index != 0:
            return
        if not self.selected_card:
            self.status_label.config(text="اختار قطعة من إيدك الأول!")
            return

        if self.player1.put_card(self.selected_card, self.game.border, side=side):
            self.selected_card = None
            self.refresh_ui()
            if not self.check_round_end():
                self.game.next_turn()
                self.status_label.config(text="دور الكمبيوتر...")
                self.root.after(700, self.bot_turn)
        else:
            self.status_label.config(text="نقلة غير صحيحة! الرقم مش مطابق للطرف ده.")

    def draw_card(self):
        if self.round_over or self.game.current_player_index != 0:
            return
        if self.player1.has_card(self.game.border):
            self.status_label.config(text="معاك قطعة تنفع تتلعب، مش محتاج تسحب!")
            return
        if not self.game.dominoesbank:
            self.status_label.config(text="البنك فاضي! اضغط عدّي الدور.")
            return

        drawn = self.game.dominoesbank.pop()
        self.player1.add_card(drawn)
        self.status_label.config(text=f"سحبت [{drawn.left}|{drawn.right}] من البنك.")
        self.refresh_ui()

    def pass_turn(self):
        if self.round_over or self.game.current_player_index != 0:
            return
        if self.player1.has_card(self.game.border) or len(self.game.dominoesbank) > 0:
            self.status_label.config(text="مينفعش تعدي الدور وفيه لعب متاح أو ورق في البنك!")
            return

        self.status_label.config(text="عدّيت الدور للكمبيوتر...")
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
            self.status_label.config(text=f"الكمبيوتر لعب [{card.left}|{card.right}]. دورك!")
            self.refresh_ui()
            if not self.check_round_end():
                self.game.next_turn()
        elif len(self.game.dominoesbank) > 0:
            drawn = self.game.dominoesbank.pop()
            self.player2.add_card(drawn)
            self.status_label.config(text="الكمبيوتر بيسحب من البنك...")
            self.refresh_ui()
            self.root.after(600, self.bot_turn)
        else:
            self.status_label.config(text="الكمبيوتر معندوش لعب وعدّى الدور. دورك!")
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
                msg = f"كسبت الجولة! أخدت {pts} نقطة."
            elif s1 < s0:
                pts = s0 - s1
                self.total_scores[1] += pts
                msg = f"الكمبيوتر كسب الجولة وأخد {pts} نقطة."
            else:
                msg = "تعادل في الجولة!"

            self.refresh_ui()

            if self.total_scores[0] >= self.target_score:
                messagebox.showinfo("مبروك!", f"فزت بالمباراة كاملة! ({self.total_scores[0]} نقطة)")
                self.reset_match()
            elif self.total_scores[1] >= self.target_score:
                messagebox.showinfo("انتهت المباراة", f"الكمبيوتر فاز بالمباراة! ({self.total_scores[1]} نقطة)")
                self.reset_match()
            else:
                messagebox.showinfo("نهاية الجولة", f"{msg}\nالنتيجة: {self.total_scores[0]} - {self.total_scores[1]}")
                self.new_round()
            return True
        return False