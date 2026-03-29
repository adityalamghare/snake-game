from __future__ import annotations

import tkinter as tk

from game_logic import Direction, SnakeGame


CELL_SIZE = 24
GRID_WIDTH = 20
GRID_HEIGHT = 20
TICK_MS = 140


class SnakeApp:
    def __init__(self, root: tk.Tk) -> None:
        self.root = root
        self.root.title("Snake")
        self.root.resizable(False, False)
        self.game = SnakeGame(width=GRID_WIDTH, height=GRID_HEIGHT)
        self.paused = False

        self.score_var = tk.StringVar()
        self.status_var = tk.StringVar()

        frame = tk.Frame(root, padx=16, pady=16)
        frame.pack()

        header = tk.Frame(frame)
        header.pack(fill="x", pady=(0, 12))

        tk.Label(header, textvariable=self.score_var, font=("TkDefaultFont", 12, "bold")).pack(
            side="left"
        )
        tk.Label(header, textvariable=self.status_var).pack(side="right")

        self.canvas = tk.Canvas(
            frame,
            width=GRID_WIDTH * CELL_SIZE,
            height=GRID_HEIGHT * CELL_SIZE,
            bg="#f7f7f7",
            highlightthickness=1,
            highlightbackground="#cfcfcf",
        )
        self.canvas.pack()

        controls = tk.Frame(frame, pady=12)
        controls.pack(fill="x")

        tk.Button(controls, text="Pause", width=8, command=self.toggle_pause).pack(side="left")
        tk.Button(controls, text="Restart", width=8, command=self.restart).pack(side="left", padx=(8, 0))

        pad = tk.Frame(frame)
        pad.pack()
        tk.Button(pad, text="Up", width=8, command=lambda: self.handle_direction(Direction.UP)).grid(
            row=0, column=1, pady=2
        )
        tk.Button(pad, text="Left", width=8, command=lambda: self.handle_direction(Direction.LEFT)).grid(
            row=1, column=0, padx=2, pady=2
        )
        tk.Button(pad, text="Down", width=8, command=lambda: self.handle_direction(Direction.DOWN)).grid(
            row=1, column=1, padx=2, pady=2
        )
        tk.Button(
            pad, text="Right", width=8, command=lambda: self.handle_direction(Direction.RIGHT)
        ).grid(row=1, column=2, padx=2, pady=2)

        self.root.bind("<KeyPress>", self.on_key_press)
        self.update_labels()
        self.draw()
        self.schedule_tick()

    def schedule_tick(self) -> None:
        self.root.after(TICK_MS, self.tick)

    def tick(self) -> None:
        if not self.paused and not self.game.game_over:
            self.game.step()
            self.update_labels()
            self.draw()
        self.schedule_tick()

    def restart(self) -> None:
        self.game.reset()
        self.paused = False
        self.update_labels()
        self.draw()

    def toggle_pause(self) -> None:
        if self.game.game_over:
            return
        self.paused = not self.paused
        self.update_labels()

    def handle_direction(self, direction: Direction) -> None:
        self.game.set_direction(direction)

    def on_key_press(self, event: tk.Event) -> None:
        key = event.keysym.lower()
        direction_map = {
            "up": Direction.UP,
            "w": Direction.UP,
            "down": Direction.DOWN,
            "s": Direction.DOWN,
            "left": Direction.LEFT,
            "a": Direction.LEFT,
            "right": Direction.RIGHT,
            "d": Direction.RIGHT,
        }
        if key in direction_map:
            self.handle_direction(direction_map[key])
        elif key == "space":
            self.toggle_pause()
        elif key == "r":
            self.restart()

    def update_labels(self) -> None:
        self.score_var.set(f"Score: {self.game.score}")
        if self.game.won:
            self.status_var.set("You win! Press Restart.")
        elif self.game.game_over:
            self.status_var.set("Game over. Press Restart.")
        elif self.paused:
            self.status_var.set("Paused")
        else:
            self.status_var.set("Arrow keys / WASD to move")

    def draw(self) -> None:
        self.canvas.delete("all")
        self.draw_grid()
        self.draw_food()
        self.draw_snake()

    def draw_grid(self) -> None:
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                self.draw_cell(x, y, fill="#ffffff", outline="#e5e5e5")

    def draw_food(self) -> None:
        x, y = self.game.food
        self.draw_cell(x, y, fill="#d64545", outline="#d64545", padding=4)

    def draw_snake(self) -> None:
        for index, (x, y) in enumerate(self.game.snake):
            fill = "#2b7a3d" if index == 0 else "#3f9a54"
            self.draw_cell(x, y, fill=fill, outline=fill, padding=2)

    def draw_cell(
        self,
        grid_x: int,
        grid_y: int,
        *,
        fill: str,
        outline: str,
        padding: int = 0,
    ) -> None:
        x1 = grid_x * CELL_SIZE + padding
        y1 = grid_y * CELL_SIZE + padding
        x2 = (grid_x + 1) * CELL_SIZE - padding
        y2 = (grid_y + 1) * CELL_SIZE - padding
        self.canvas.create_rectangle(x1, y1, x2, y2, fill=fill, outline=outline)


def main() -> None:
    root = tk.Tk()
    SnakeApp(root)
    root.mainloop()


if __name__ == "__main__":
    main()
