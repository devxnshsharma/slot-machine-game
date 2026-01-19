"""UI Components for the slot machine game.

Production-grade GUI with proper threading and error handling.
"""

import tkinter as tk
from tkinter import messagebox
from typing import Callable, Optional
from src.utils.logger import get_logger
from src.utils.exceptions import GameException, ValidationError
from src.config.settings import GameConfig


logger = get_logger(__name__)


class SlotMachineGUI:
    """Main GUI application for slot machine game.
    
    Attributes:
        root: Tkinter root window.
        config: Game configuration.
        on_spin_requested: Callback for spin requests.
    """
    
    def __init__(
        self,
        root: tk.Tk,
        config: GameConfig,
        on_spin_requested: Optional[Callable] = None,
        on_game_over: Optional[Callable] = None,
    ):
        """Initialize the GUI.
        
        Args:
            root: Tkinter root window.
            config: GameConfig instance.
            on_spin_requested: Callback when spin button is clicked.
            on_game_over: Callback when game is over.
        """
        self.root = root
        self.config = config
        self.on_spin_requested = on_spin_requested
        self.on_game_over = on_game_over
        self.is_spinning = False
        
        self._setup_window()
        self._create_widgets()
        
        logger.info("GUI initialized")
    
    def _setup_window(self) -> None:
        """Configure window properties."""
        self.root.title("🎰 Slot Machine - Production Edition")
        self.root.geometry(f"{self.config.WINDOW_WIDTH}x{self.config.WINDOW_HEIGHT}")
        self.root.configure(bg=self.config.PRIMARY_COLOR)
        self.root.resizable(False, False)
        
        # Bring window to front
        self.root.lift()
        self.root.attributes('-topmost', True)
        self.root.after_idle(self.root.attributes, '-topmost', False)
        
        # Handle window close
        self.root.protocol("WM_DELETE_WINDOW", self._on_closing)
    
    def _create_widgets(self) -> None:
        """Create and layout GUI widgets."""
        # Title
        title_frame = tk.Frame(self.root, bg=self.config.PRIMARY_COLOR)
        title_frame.pack(pady=20)
        
        title_label = tk.Label(
            title_frame,
            text="🎰 Super Slots 🎰",
            font=("Arial", 28, "bold"),
            bg=self.config.PRIMARY_COLOR,
            fg=self.config.WARNING_COLOR,
        )
        title_label.pack()
        
        # Balance Display
        self.balance_label = tk.Label(
            self.root,
            text="Balance: ₹100",
            font=("Arial", 14, "bold"),
            bg=self.config.PRIMARY_COLOR,
            fg="white",
        )
        self.balance_label.pack(pady=10)
        
        # Slots Display Frame
        self.slots_frame = tk.Frame(self.root, bg=self.config.PRIMARY_COLOR)
        self.slots_frame.pack(pady=20)
        
        self.slot_labels = []
        for i in range(3):
            lbl = tk.Label(
                self.slots_frame,
                text="❓",
                font=("Segoe UI Emoji", 50),
                bg="#ecf0f1",
                width=3,
                relief="sunken",
                bd=3,
            )
            lbl.grid(row=0, column=i, padx=10)
            self.slot_labels.append(lbl)
        
        # Betting Frame
        bet_frame = tk.Frame(self.root, bg=self.config.PRIMARY_COLOR)
        bet_frame.pack(pady=15)
        
        tk.Label(
            bet_frame,
            text="Bet Amount: ₹",
            bg=self.config.PRIMARY_COLOR,
            fg="white",
            font=("Arial", 12),
        ).pack(side=tk.LEFT, padx=5)
        
        self.bet_entry = tk.Entry(
            bet_frame,
            font=("Arial", 12),
            width=5,
            justify="center",
        )
        self.bet_entry.insert(0, "10")
        self.bet_entry.pack(side=tk.LEFT, padx=5)
        
        # Add min/max hint
        hint_label = tk.Label(
            self.root,
            text=f"Min: ₹{self.config.MIN_BET} | Max: ₹{self.config.MAX_BET}",
            bg=self.config.PRIMARY_COLOR,
            fg="#bdc3c7",
            font=("Arial", 10),
        )
        hint_label.pack()
        
        # Spin Button
        self.spin_btn = tk.Button(
            self.root,
            text="SPIN! 🎯",
            font=("Arial", 16, "bold"),
            bg=self.config.ACCENT_COLOR,
            fg="white",
            command=self._on_spin_clicked,
            padx=30,
            pady=8,
            activebackground="#c0392b",
        )
        self.spin_btn.pack(pady=20)
        
        # Status Label
        self.status_label = tk.Label(
            self.root,
            text="Good Luck!",
            font=("Arial", 12, "italic"),
            bg=self.config.PRIMARY_COLOR,
            fg="#bdc3c7",
        )
        self.status_label.pack(pady=10)
        
        # Stats Frame
        stats_frame = tk.Frame(self.root, bg=self.config.PRIMARY_COLOR)
        stats_frame.pack(pady=10)
        
        self.stats_label = tk.Label(
            stats_frame,
            text="Spins: 0 | Wins: ₹0",
            font=("Arial", 10),
            bg=self.config.PRIMARY_COLOR,
            fg="#95a5a6",
        )
        self.stats_label.pack()
    
    def _on_spin_clicked(self) -> None:
        """Handle spin button click."""
        if self.is_spinning:
            messagebox.showwarning("Wait", "Spin in progress...")
            return
        
        try:
            bet_str = self.bet_entry.get().strip()
            
            if not bet_str:
                messagebox.showerror("Error", "Please enter a bet amount")
                self.bet_entry.focus()
                return
            
            bet = int(bet_str)
            
            if self.on_spin_requested:
                self.is_spinning = True
                self._disable_controls()
                self.on_spin_requested(bet)
        
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid number")
            self.bet_entry.focus()
        
        except GameException as e:
            messagebox.showerror("Game Error", str(e))
            self.is_spinning = False
            self._enable_controls()
        
        except Exception as e:
            logger.error(f"Unexpected error in spin: {e}")
            messagebox.showerror("Error", "An unexpected error occurred")
            self.is_spinning = False
            self._enable_controls()
    
    def update_balance(self, balance: int) -> None:
        """Update balance display.
        
        Args:
            balance: New balance amount.
        """
        self.balance_label.config(text=f"Balance: ₹{balance}")
        self.root.update_idletasks()
    
    def update_slots(self, symbols: list) -> None:
        """Update slot display.
        
        Args:
            symbols: List of 3 symbols.
        """
        for i, symbol in enumerate(symbols):
            self.slot_labels[i].config(text=symbol)
        self.root.update_idletasks()
    
    def update_status(self, message: str, color: str = "#bdc3c7") -> None:
        """Update status message.
        
        Args:
            message: Status message.
            color: Text color.
        """
        self.status_label.config(text=message, fg=color)
        self.root.update_idletasks()
    
    def update_stats(self, stats: dict) -> None:
        """Update statistics display.
        
        Args:
            stats: Dictionary with game stats.
        """
        text = (
            f"Spins: {stats['total_spins']} | "
            f"Wins: ₹{stats['total_winnings']} | "
            f"Win Rate: {stats['win_rate']:.1f}%"
        )
        self.stats_label.config(text=text)
        self.root.update_idletasks()
    
    def _disable_controls(self) -> None:
        """Disable user controls during spin."""
        self.spin_btn.config(state="disabled", bg="#95a5a6")
        self.bet_entry.config(state="disabled")
    
    def _enable_controls(self) -> None:
        """Enable user controls after spin."""
        self.spin_btn.config(state="normal", bg=self.config.ACCENT_COLOR)
        self.bet_entry.config(state="normal")
        self.bet_entry.focus()
    
    def show_spin_animation(self, duration_iterations: int = 15) -> None:
        """Animate slot spinning.
        
        Args:
            duration_iterations: Number of animation frames.
        """
        # This is now handled by the game controller
        pass
    
    def show_result(self, is_winner: bool, winnings: int = 0) -> None:
        """Show spin result.
        
        Args:
            is_winner: Whether spin was a win.
            winnings: Winnings amount.
        """
        if is_winner:
            self.update_status(
                f"🎉 JACKPOT! You won ₹{winnings}!",
                self.config.SUCCESS_COLOR,
            )
            messagebox.showinfo("Winner!", f"🎉 You won ₹{winnings}!")
        else:
            self.update_status(
                "No luck this time. Try again!",
                self.config.ERROR_COLOR,
            )
    
    def show_game_over(self) -> None:
        """Show game over screen."""
        self.update_status("Game Over - No Balance!", self.config.ERROR_COLOR)
        messagebox.showinfo(
            "Game Over",
            "You have run out of money!\n\nThanks for playing!",
        )
        
        if self.on_game_over:
            self.on_game_over()
    
    def _on_closing(self) -> None:
        """Handle window close event."""
        if messagebox.askokcancel("Exit", "Do you want to exit the game?"):
            logger.info("Application closing")
            self.root.destroy()
    
    def run(self) -> None:
        """Start the GUI main loop."""
        logger.info("Starting GUI main loop")
        self.root.mainloop()
