import tkinter as tk

WIDTH = 1000
HEIGHT = 650

NUM_DISKS = 10
DISK_HEIGHT = 24

ANIMATION_STEPS = 8
FRAME_DELAY = 12


class TowersOfHanoi:

    def __init__(self, root):

        self.root = root
        self.root.title("Towers of Hanoi - 10 Disks Animation")
        self.root.geometry("1000x720")
        self.root.resizable(False, False)
        self.root.configure(bg="#20242c")

        self.canvas = tk.Canvas(
            root,
            width=WIDTH,
            height=HEIGHT,
            bg="#20242c",
            highlightthickness=0
        )
        self.canvas.pack()

        self.rod_x = [200, 500, 800]
        self.rod_names = ["LEFT", "MIDDLE", "RIGHT"]
        self.base_y = 520

        self.rods = [[], [], []]
        self.disks = {}

        self.moves = []
        self.move_index = 0
        self.move_count = 0

        self.paused = False
        self.finished = False
        self.after_id = None

        self.colors = [
            "#ff595e",
            "#ff924c",
            "#ffca3a",
            "#c5ca30",
            "#8ac926",
            "#52b788",
            "#00b4d8",
            "#1982c4",
            "#4361ee",
            "#9d4edd"
        ]

        self.canvas.create_text(
            WIDTH // 2,
            40,
            text="TOWERS OF HANOI",
            fill="white",
            font=("Arial", 30, "bold")
        )

        self.canvas.create_text(
            WIDTH // 2,
            85,
            text="10 DISKS AUTOMATIC ANIMATION",
            fill="#00ffcc",
            font=("Arial", 16, "bold")
        )

        self.status = self.canvas.create_text(
            WIDTH // 2,
            570,
            text="GET READY...",
            fill="#00ffcc",
            font=("Arial", 17, "bold")
        )

        self.counter = self.canvas.create_text(
            WIDTH // 2,
            605,
            text="Moves: 0 / 1023",
            fill="white",
            font=("Arial", 14, "bold")
        )

        self.draw_rods()
        self.create_disks()

        controls = tk.Frame(root, bg="#20242c")
        controls.pack(pady=5)

        self.play_button = tk.Button(
            controls,
            text="Pause",
            command=self.toggle_pause,
            bg="#1982c4",
            fg="white",
            font=("Arial", 12, "bold"),
            width=12
        )
        self.play_button.pack(side="left", padx=10)

        tk.Button(
            controls,
            text="Restart",
            command=self.restart,
            bg="#ff595e",
            fg="white",
            font=("Arial", 12, "bold"),
            width=12
        ).pack(side="left", padx=10)

        self.root.after(1000, self.start_game)

    def draw_rods(self):

        self.canvas.create_rectangle(
            70, self.base_y,
            930, self.base_y + 15,
            fill="#d6a15e",
            outline=""
        )

        for x, name in zip(self.rod_x, self.rod_names):

            self.canvas.create_rectangle(
                x - 7, 180,
                x + 7, self.base_y,
                fill="#eeeeee",
                outline=""
            )

            self.canvas.create_text(
                x, 555,
                text=name,
                fill="white",
                font=("Arial", 16, "bold")
            )

    def create_disks(self):

        for i in range(NUM_DISKS, 0, -1):

            width = 55 + i * 20

            x = self.rod_x[0]

            y = self.base_y - (
                len(self.rods[0]) * DISK_HEIGHT
            )

            disk = self.canvas.create_rectangle(
                x - width / 2,
                y - DISK_HEIGHT,
                x + width / 2,
                y,
                fill=self.colors[i - 1],
                outline="white",
                width=2
            )

            self.rods[0].append(i)
            self.disks[i] = disk

    def solve(self, n, source, destination, auxiliary):

        if n == 1:

            self.moves.append((source, destination))
            return

        self.solve(n - 1, source, auxiliary, destination)

        self.moves.append((source, destination))

        self.solve(n - 1, auxiliary, destination, source)

    def start_game(self):

        self.moves = []

        self.solve(
            NUM_DISKS,
            0,
            2,
            1
        )

        self.move_index = 0
        self.move_count = 0
        self.finished = False

        self.animate_next_move()

    def animate_disk(self, disk, destination, callback):

        disk_id = self.disks[disk]

        coords = self.canvas.coords(disk_id)

        start_x = (coords[0] + coords[2]) / 2
        start_y = (coords[1] + coords[3]) / 2

        destination_x = self.rod_x[destination]

        lift_y = 145

        target_y = self.base_y - (
            (len(self.rods[destination]) + 1) * DISK_HEIGHT
        ) + DISK_HEIGHT / 2

        phases = [
            (start_x, start_y, start_x, lift_y),
            (start_x, lift_y, destination_x, lift_y),
            (destination_x, lift_y, destination_x, target_y)
        ]

        phase_index = 0
        frame_index = 0

        def animate():

            nonlocal phase_index, frame_index

            if self.paused:

                self.after_id = self.root.after(50, animate)
                return

            if phase_index >= len(phases):

                self.rods[destination].append(disk)
                callback()
                return

            x1, y1, x2, y2 = phases[phase_index]

            progress = (frame_index + 1) / ANIMATION_STEPS

            current_x = x1 + (x2 - x1) * progress
            current_y = y1 + (y2 - y1) * progress

            width = 55 + disk * 20

            self.canvas.coords(
                disk_id,
                current_x - width / 2,
                current_y - DISK_HEIGHT / 2,
                current_x + width / 2,
                current_y + DISK_HEIGHT / 2
            )

            frame_index += 1

            if frame_index >= ANIMATION_STEPS:

                phase_index += 1
                frame_index = 0

            self.after_id = self.root.after(
                FRAME_DELAY,
                animate
            )

        animate()

    def animate_next_move(self):

        if self.move_index >= len(self.moves):

            self.finished = True

            self.canvas.itemconfig(
                self.status,
                text="CONGRATULATIONS! YOU WON!"
            )

            self.play_button.config(
                text="Completed",
                state="disabled"
            )

            return

        source, destination = self.moves[self.move_index]

        disk = self.rods[source].pop()

        self.canvas.itemconfig(
            self.status,
            text=f"Moving Disk {disk}: {self.rod_names[source]} to {self.rod_names[destination]}"
        )

        def completed():

            self.move_count += 1
            self.move_index += 1

            self.canvas.itemconfig(
                self.counter,
                text=f"Moves: {self.move_count} / 1023"
            )

            self.after_id = self.root.after(
                5,
                self.animate_next_move
            )

        self.animate_disk(
            disk,
            destination,
            completed
        )

    def toggle_pause(self):

        if self.finished:
            return

        self.paused = not self.paused

        if self.paused:

            self.play_button.config(text="Play")

            self.canvas.itemconfig(
                self.status,
                text="ANIMATION PAUSED"
            )

        else:

            self.play_button.config(text="Pause")

            self.canvas.itemconfig(
                self.status,
                text="ANIMATION PLAYING"
            )

    def restart(self):

        if self.after_id is not None:

            self.root.after_cancel(self.after_id)
            self.after_id = None

        self.paused = False
        self.finished = False

        self.play_button.config(
            text="Pause",
            state="normal"
        )

        self.canvas.delete("all")

        self.rods = [[], [], []]
        self.disks = {}

        self.move_count = 0
        self.move_index = 0

        self.canvas.create_text(
            WIDTH // 2, 40,
            text="TOWERS OF HANOI",
            fill="white",
            font=("Arial", 30, "bold")
        )

        self.canvas.create_text(
            WIDTH // 2, 85,
            text="10 DISKS AUTOMATIC ANIMATION",
            fill="#00ffcc",
            font=("Arial", 16, "bold")
        )

        self.status = self.canvas.create_text(
            WIDTH // 2, 570,
            text="RESTARTING...",
            fill="#00ffcc",
            font=("Arial", 17, "bold")
        )

        self.counter = self.canvas.create_text(
            WIDTH // 2, 605,
            text="Moves: 0 / 1023",
            fill="white",
            font=("Arial", 14, "bold")
        )

        self.draw_rods()
        self.create_disks()

        self.root.after(1000, self.start_game)


root = tk.Tk()
game = TowersOfHanoi(root)
root.mainloop()
