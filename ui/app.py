"""CustomTkinter interface for TicTacToe AI — Smart Game Studio."""
import winsound
from tkinter import messagebox

import customtkinter as ctk

from game.ai_player import AIPlayer
from game.game_logic import Game, winner, winning_line
from game.score_manager import ScoreManager
from ui.components import make_label
from ui.theme import THEMES


class SmartGameStudio(ctk.CTk):
    """Main window. Game rules and AI remain in the independent game package."""

    def __init__(self):
        super().__init__()
        self.title("TicTacToe AI — Smart Game Studio")
        self.geometry("980x760")
        self.minsize(760, 680)
        ctk.set_appearance_mode("dark")

        self.game = Game()
        self.scores = ScoreManager()
        self.difficulty = ctk.StringVar(self, value="UNBEATABLE")
        self.difficulty_display = ctk.StringVar(self, value="✓ UNBEATABLE")
        self.theme_name = ctk.StringVar(self, value="Dark")
        self.theme_display = ctk.StringVar(self, value="✓ Dark")
        self.sound = ctk.BooleanVar(self, value=False)
        self.pending_ai = None
        self.closed = False
        self._themed_labels = []
        self._surface_frames = []
        self._themed_buttons = []

        self.configure(fg_color=self.colors["bg"])
        self.protocol("WM_DELETE_WINDOW", self.close)
        self.grid_columnconfigure(0, weight=1)
        self.grid_rowconfigure(2, weight=1)
        self._build_header()
        self._build_player_row()
        self._build_game_area()
        self._build_controls()
        self.bind("<Configure>", self._resize_board, add="+")
        self.refresh()

    @property
    def colors(self):
        return THEMES[self.theme_name.get()]

    def _label(self, parent, text, size=14, weight="normal", color_key="text", **kwargs):
        label = make_label(parent, text, size, weight, text_color=self.colors[color_key], **kwargs)
        self._themed_labels.append((label, color_key))
        return label

    def _surface(self, parent, **kwargs):
        frame = ctk.CTkFrame(parent, fg_color=self.colors["panel"], **kwargs)
        self._surface_frames.append(frame)
        return frame

    def _build_header(self):
        header = ctk.CTkFrame(self, fg_color="transparent")
        header.grid(row=0, column=0, sticky="ew", padx=24, pady=(18, 10))
        header.grid_columnconfigure(1, weight=1)
        logo = self._label(header, "✦", 23, "bold", "accent")
        logo.grid(row=0, column=0, rowspan=2, padx=(0, 10))
        self.title_label = self._label(header, "TICTACTOE AI", 22, "bold")
        self.title_label.grid(row=0, column=1, sticky="w")
        self._label(header, "SMART GAME STUDIO  ·  CHALLENGE THE AI", 10, "bold", "muted").grid(row=1, column=1, sticky="w", pady=(2, 0))
        self.ai_status = self._label(header, "●  READY", 11, "bold", "accent")
        self.ai_status.grid(row=0, column=2, padx=14)

    def _build_player_row(self):
        row = ctk.CTkFrame(self, fg_color="transparent")
        row.grid(row=1, column=0, sticky="ew", padx=24, pady=(0, 8))
        row.grid_columnconfigure((0, 2), weight=1)
        self.human_card, self.human_symbol = self._player_card(row, "YOU", "X", 0)
        self.mode_label = self._label(row, "UNBEATABLE MODE", 10, "bold", "muted")
        self.mode_label.grid(row=0, column=1, padx=12)
        self.ai_card, self.ai_symbol = self._player_card(row, "AI OPPONENT", "O", 2)

    def _player_card(self, parent, name, symbol, column):
        card = self._surface(parent, corner_radius=14)
        card.grid(row=0, column=column, sticky="ew", padx=5)
        badge = self._label(card, symbol, 25, "bold", "x" if symbol == "X" else "o")
        badge.pack(side="left", padx=(14, 10), pady=8)
        self._label(card, name, 11, "bold").pack(side="left")
        return card, badge

    def _build_game_area(self):
        area = ctk.CTkFrame(self, fg_color="transparent")
        area.grid(row=2, column=0, sticky="nsew", padx=24, pady=4)
        area.grid_columnconfigure(0, weight=1)
        area.grid_rowconfigure(0, weight=1)

        self.board_frame = self._surface(area, corner_radius=20, width=420, height=420)
        self.board_frame.grid(row=0, column=0, sticky="", padx=(0, 14))
        self.board_frame.grid_propagate(False)
        for index in range(3):
            self.board_frame.grid_columnconfigure(index, weight=1, uniform="board-cell")
            self.board_frame.grid_rowconfigure(index, weight=1, uniform="board-cell")

        self.cells = []
        for index in range(9):
            # CTkButton.focus_set delegates to its internal text label. A truly
            # empty text value omits that label in some CTk releases, so use a
            # single blank character to keep normal focus handling safe.
            button = ctk.CTkButton(
                self.board_frame,
                text=" ",
                font=ctk.CTkFont(size=42, weight="bold"),
                corner_radius=13,
                fg_color=self.colors["cell"],
                hover_color=self.colors["hover"],
                text_color=self.colors["text"],
                cursor="hand2",
                command=lambda cell=index: self.human_move(cell),
            )
            button.grid(row=index // 3, column=index % 3, sticky="nsew", padx=6, pady=6)
            self.cells.append(button)

        self.info = ctk.CTkFrame(area, fg_color="transparent", width=205)
        self.info.grid(row=0, column=1, sticky="nsw")
        self.info.grid_propagate(False)
        self.stats_grid = ctk.CTkFrame(self.info, fg_color="transparent")
        self.stats_grid.pack(fill="x", pady=(8, 10))
        self.stats_grid.grid_columnconfigure((0, 1), weight=1, uniform="stat")
        self.stat_values = {}
        for position, (key, title, role) in enumerate((
            ("human_wins", "YOU", "x"), ("ai_wins", "AI", "o"),
            ("draws", "DRAWS", "muted"), ("total", "MATCHES", "accent"),
        )):
            tile = self._surface(self.stats_grid, corner_radius=12)
            tile.grid(row=position // 2, column=position % 2, sticky="ew", padx=4, pady=4)
            self._label(tile, title, 9, "bold", "muted").pack(anchor="w", padx=10, pady=(8, 1))
            value_label = self._label(tile, "0", 18, "bold", role)
            value_label.pack(anchor="w", padx=10, pady=(0, 8))
            self.stat_values[key] = value_label
        self.moves_label = self._label(self.info, "MOVES  0", 10, "bold", "muted")
        self.moves_label.pack(anchor="w", padx=4, pady=(0, 12))
        self._label(self.info, "RECENT MATCHES", 10, "bold", "muted").pack(anchor="w", padx=4, pady=(0, 5))
        self.history_label = self._label(self.info, "No matches yet", 10, color_key="muted", justify="left", wraplength=195)
        self.history_label.pack(anchor="w", padx=4)

    def _build_controls(self):
        controls = ctk.CTkFrame(self, fg_color="transparent")
        controls.grid(row=3, column=0, sticky="ew", padx=28, pady=(12, 20))
        controls.grid_columnconfigure(0, weight=1)
        self.difficulty_menu = ctk.CTkOptionMenu(
            controls,
            values=self._marked_values(("EASY", "MEDIUM", "UNBEATABLE"), "UNBEATABLE"),
            variable=self.difficulty_display,
            command=self.change_difficulty,
            width=145,
            height=36,
            font=ctk.CTkFont(size=11, weight="bold"),
            dropdown_font=ctk.CTkFont(size=12, weight="bold"),
            cursor="hand2",
        )
        self.difficulty_menu.grid(row=0, column=0, sticky="w", padx=(0, 7))
        self.theme_menu = ctk.CTkOptionMenu(
            controls,
            values=self._marked_values(tuple(THEMES), "Dark"),
            variable=self.theme_display,
            command=self.apply_theme,
            width=118,
            height=36,
            font=ctk.CTkFont(size=11, weight="bold"),
            dropdown_font=ctk.CTkFont(size=12, weight="bold"),
            cursor="hand2",
        )
        self.theme_menu.grid(row=0, column=1, padx=7)
        self.sound_switch = ctk.CTkSwitch(controls, text="Sound", variable=self.sound, width=80, height=36, cursor="hand2")
        self.sound_switch.grid(row=0, column=2, padx=7)
        self._button(controls, text="New game", command=self.new_game, width=98).grid(row=0, column=3, padx=7)
        self._button(controls, text="Restart", command=self.restart, width=88, secondary=True).grid(row=0, column=4, padx=7)
        self._button(controls, text="Reset scores", command=self.reset_scores, width=102, secondary=True).grid(row=0, column=5, padx=(7, 0))

    @staticmethod
    def _marked_values(options, selected):
        return [f"✓ {option}" if option == selected else option for option in options]

    def _button(self, parent, *, secondary=False, **kwargs):
        kwargs.setdefault("height", 36)
        color_key = "panel" if secondary else "accent"
        button = ctk.CTkButton(parent, **kwargs)
        self._style_action_button(button, color_key)
        self._themed_buttons.append((button, color_key))
        return button

    def _style_action_button(self, button, color_key):
        """Apply the shared enabled-button palette and pointer cursor."""
        colors = self.colors
        button.configure(
            fg_color=colors[color_key],
            hover_color=colors["hover"],
            text_color=colors["text"],
            cursor="hand2",
        )

    def _resize_board(self, event):
        if event.widget is not self or self.closed:
            return
        available_width = max(300, event.width - 330)
        available_height = max(300, event.height - 320)
        size = min(460, available_width, available_height)
        if int(self.board_frame.cget("width")) != size:
            self.board_frame.configure(width=size, height=size)
        panel_width = max(180, min(220, int(event.width * 0.22)))
        if int(self.info.cget("width")) != panel_width:
            self.info.configure(width=panel_width)
            self.history_label.configure(wraplength=panel_width - 12)

    def refresh(self):
        colors = self.colors
        winning_symbol = winner(self.game.board)
        winning_cells = winning_line(self.game.board, winning_symbol) if winning_symbol else ()
        for index, button in enumerate(self.cells):
            symbol = self.game.board[index]
            button.configure(
                text=symbol or " ",
                state="normal" if symbol is None and not self.game.finished and self.pending_ai is None else "disabled",
                fg_color=colors["win"] if index in (winning_cells or ()) else colors["cell"],
                hover_color=colors["hover"],
                text_color=colors["x"] if symbol == "X" else colors["o"] if symbol == "O" else colors["text"],
            )

        if self.game.finished:
            message = "YOU WIN" if winning_symbol == "X" else "AI WINS" if winning_symbol == "O" else "DRAW GAME"
            self.ai_status.configure(text=message, text_color=colors["accent"])
        else:
            self.ai_status.configure(
                text="AI THINKING" if self.game.current_player == "O" else "YOUR TURN",
                text_color=colors["accent"],
            )

        self.mode_label.configure(text=f"{self.difficulty.get()} MODE")
        scores = self.scores.data
        self.stat_values["human_wins"].configure(text=str(scores["human_wins"]))
        self.stat_values["ai_wins"].configure(text=str(scores["ai_wins"]))
        self.stat_values["draws"].configure(text=str(scores["draws"]))
        self.stat_values["total"].configure(text=str(self.scores.total_games))
        self.moves_label.configure(text=f"MOVES  {9 - len(self.game.board.legal_moves())}")
        recent = scores["history"][:4]
        self.history_label.configure(
            text="\n".join(f"{item['result'].upper()} | {item['difficulty']}" for item in recent)
            or "No matches yet"
        )

    def human_move(self, index):
        if self.closed or self.pending_ai is not None or self.game.finished:
            return
        self.game.play(index)
        self._play_sound(winsound.MB_OK)
        if self.game.finished:
            self._finish_match()
        else:
            self.pending_ai = self.after(180, self.ai_move)
        self.refresh()

    def ai_move(self):
        self.pending_ai = None
        if self.closed or self.game.finished or self.game.current_player != "O":
            return
        move = AIPlayer(self.difficulty.get()).choose_move(self.game.board)
        if move is not None:
            self.game.play(move)
            self._play_sound(winsound.MB_ICONASTERISK)
        if self.game.finished:
            self._finish_match()
        self.refresh()

    def _finish_match(self):
        result = winner(self.game.board)
        self.scores.record("human" if result == "X" else "ai" if result == "O" else "draw", self.difficulty.get(), 9 - len(self.game.board.legal_moves()))

    def new_game(self):
        self._cancel_ai()
        self.game.reset()
        self.refresh()

    def restart(self):
        self.new_game()

    def _cancel_ai(self):
        if self.pending_ai is not None:
            self.after_cancel(self.pending_ai)
            self.pending_ai = None

    def reset_scores(self):
        if messagebox.askyesno("Reset scores", "Clear the scoreboard and match history?"):
            self.scores.reset()
            self.refresh()

    def change_difficulty(self, _value):
        selected = _value.removeprefix("✓ ")
        self.difficulty.set(selected)
        self.difficulty_menu.configure(
            values=self._marked_values(("EASY", "MEDIUM", "UNBEATABLE"), selected)
        )
        self.difficulty_display.set(f"✓ {selected}")
        if len(self.game.board.legal_moves()) != 9:
            self.new_game()
        else:
            self.refresh()

    def apply_theme(self, _value=None):
        if _value is not None:
            selected = _value.removeprefix("✓ ")
            self.theme_name.set(selected)
            self.theme_menu.configure(values=self._marked_values(tuple(THEMES), selected))
            self.theme_display.set(f"✓ {selected}")
        colors = self.colors
        self.configure(fg_color=colors["bg"])
        for frame in self._surface_frames:
            frame.configure(fg_color=colors["panel"])
        for label, role in self._themed_labels:
            label.configure(text_color=colors[role])
        for button in self.cells:
            button.configure(fg_color=colors["cell"], hover_color=colors["hover"])
        for button, color_key in self._themed_buttons:
            self._style_action_button(button, color_key)
        self._style_theme_controls()
        self.refresh()

    def _style_theme_controls(self):
        """Apply only CTkOptionMenu and CTkSwitch-supported theme options."""
        colors = self.colors
        for menu in (self.difficulty_menu, self.theme_menu):
            menu.configure(
                fg_color=colors["panel"],
                button_color=colors["accent"],
                button_hover_color=colors["hover"],
                text_color=colors["text"],
                dropdown_fg_color=colors["panel"],
                dropdown_text_color=colors["text"],
                dropdown_hover_color=colors["hover"],
            )
        self.sound_switch.configure(
            text_color=colors["text"],
            fg_color=colors["cell"],
            progress_color=colors["accent"],
            button_color=colors["muted"],
            button_hover_color=colors["hover"],
        )

    def _play_sound(self, sound):
        if self.sound.get():
            winsound.MessageBeep(sound)

    def close(self):
        self.closed = True
        self._cancel_ai()
        self.destroy()


def run():
    SmartGameStudio().mainloop()
