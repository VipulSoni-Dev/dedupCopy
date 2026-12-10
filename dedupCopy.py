# import tkinter as tk

# #main window
# root  = tk.Tk()

# root.title("dedupCopy")
# root.geometry("400x300")

# label = tk.Label(root, text="Copy files without duplicates:")
# label.pack(pady=20)



# root.mainloop()


import hashlib
import os
import queue
import shutil
import sys
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk


def resource_path(relative_path):
    base_path = getattr(sys, "_MEIPASS", os.path.dirname(os.path.abspath(__file__)))
    return os.path.join(base_path, relative_path)


class DedupCopyApp:

    def __init__(self, root):
        self.root = root
        self.root.title("dedupCopy")
        self.root.geometry("460x430")
        self.root.resizable(False, False)

        # Dark theme colors to match your wireframe
        self.bg_color = "#1e1e1e"
        self.fg_color = "#e0e0e0"
        self.entry_bg = "#2d2d2d"
        self.btn_bg = "#333333"
        self.border_color = "#555555"
        self.ui_queue = queue.Queue()

        self.root.configure(bg=self.bg_color)
        self.setup_styles()
        self.build_ui()
        self.root.after(100, self.process_ui_queue)

    def setup_styles(self):
        style = ttk.Style()
        style.theme_use("clam")
        style.configure(
            "Custom.Horizontal.TProgressbar",
            troughcolor=self.entry_bg,
            background="#4caf50",
            bordercolor=self.border_color,
            lightcolor="#4caf50",
            darkcolor="#4caf50",
        )

    def build_ui(self):
        main_frame = tk.Frame(self.root, bg=self.bg_color, padx=25, pady=20)
        main_frame.pack(fill="both", expand=True)

        # Subtitle
        tk.Label(
            main_frame,
            text="Copy files without duplicates",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 11),
        ).pack(anchor="w", pady=(0, 20))

        # Source Folder
        tk.Label(
            main_frame,
            text="Source folder",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).pack(anchor="w")
        src_frame = tk.Frame(main_frame, bg=self.bg_color)
        src_frame.pack(fill="x", pady=(5, 15))

        self.src_var = tk.StringVar()
        tk.Entry(
            src_frame,
            textvariable=self.src_var,
            bg=self.entry_bg,
            fg=self.fg_color,
            insertbackground=self.fg_color,
            relief="solid",
            bd=1,
            font=("Consolas", 10),
        ).pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 10))
        tk.Button(
            src_frame,
            text="Browse",
            command=self.browse_source,
            bg=self.btn_bg,
            fg=self.fg_color,
            relief="solid",
            bd=1,
            width=10,
            font=("Consolas", 10),
            cursor="hand2",
        ).pack(side="right", ipady=2)

        # Destination Folder
        tk.Label(
            main_frame,
            text="Destination folder",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).pack(anchor="w")
        dst_frame = tk.Frame(main_frame, bg=self.bg_color)
        dst_frame.pack(fill="x", pady=(5, 20))

        self.dst_var = tk.StringVar()
        tk.Entry(
            dst_frame,
            textvariable=self.dst_var,
            bg=self.entry_bg,
            fg=self.fg_color,
            insertbackground=self.fg_color,
            relief="solid",
            bd=1,
            font=("Consolas", 10),
        ).pack(side="left", fill="x", expand=True, ipady=5, padx=(0, 10))
        tk.Button(
            dst_frame,
            text="Browse",
            command=self.browse_dest,
            bg=self.btn_bg,
            fg=self.fg_color,
            relief="solid",
            bd=1,
            width=10,
            font=("Consolas", 10),
            cursor="hand2",
        ).pack(side="right", ipady=2)

        # Scan & Copy Button
        self.start_btn = tk.Button(
            main_frame,
            text="Scan & Copy",
            command=self.start_process,
            bg=self.btn_bg,
            fg=self.fg_color,
            relief="solid",
            bd=1,
            width=18,
            font=("Consolas", 10, "bold"),
            cursor="hand2",
        )
        self.start_btn.pack(pady=(0, 20), ipady=5)

        # Status Label
        self.status_var = tk.StringVar(value="Status: Ready")
        tk.Label(
            main_frame,
            textvariable=self.status_var,
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).pack(anchor="w", pady=(0, 8))

        # Stats Box
        stats_box = tk.Frame(
            main_frame,
            bg=self.bg_color,
            highlightbackground=self.border_color,
            highlightthickness=1,
            padx=15,
            pady=12,
        )
        stats_box.pack(fill="x", pady=(0, 18))
        stats_box.columnconfigure(1, weight=1)
        stats_box.columnconfigure(3, weight=1)

        self.scanned_var = tk.StringVar(value="0")
        self.skipped_var = tk.StringVar(value="0")
        self.copied_var = tk.StringVar(value="0")
        self.errors_var = tk.StringVar(value="0")

        # Row 0 of Stats
        tk.Label(
            stats_box,
            text="Files scanned:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=0, column=0, sticky="w", pady=2)
        tk.Label(
            stats_box,
            textvariable=self.scanned_var,
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=0, column=1, sticky="w", padx=(10, 20), pady=2)

        tk.Label(
            stats_box,
            text="Duplicates skipped:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=0, column=2, sticky="w", pady=2)
        tk.Label(
            stats_box,
            textvariable=self.skipped_var,
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=0, column=3, sticky="e", pady=2)

        # Row 1 of Stats
        tk.Label(
            stats_box,
            text="Files copied:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=1, column=0, sticky="w", pady=2)
        tk.Label(
            stats_box,
            textvariable=self.copied_var,
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=1, column=1, sticky="w", padx=(10, 20), pady=2)

        tk.Label(
            stats_box,
            text="Errors:",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=1, column=2, sticky="w", pady=2)
        tk.Label(
            stats_box,
            textvariable=self.errors_var,
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).grid(row=1, column=3, sticky="e", pady=2)

        # Progress Bar Row
        prog_frame = tk.Frame(main_frame, bg=self.bg_color)
        prog_frame.pack(fill="x")

        tk.Label(
            prog_frame,
            text="Progress",
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
        ).pack(side="left", padx=(0, 10))
        self.progress = ttk.Progressbar(
            prog_frame,
            style="Custom.Horizontal.TProgressbar",
            orient="horizontal",
            mode="determinate",
        )
        self.progress.pack(side="left", fill="x", expand=True, padx=(0, 10))

        self.pct_var = tk.StringVar(value="0%")
        tk.Label(
            prog_frame,
            textvariable=self.pct_var,
            bg=self.bg_color,
            fg=self.fg_color,
            font=("Consolas", 10),
            width=4,
            anchor="e",
        ).pack(side="right")

    def browse_source(self):
        folder = filedialog.askdirectory()
        if folder:
            self.src_var.set(folder)

    def browse_dest(self):
        folder = filedialog.askdirectory()
        if folder:
            self.dst_var.set(folder)

    def get_file_hash(self, filepath):
        hasher = hashlib.sha256()
        with open(filepath, "rb") as f:
            while chunk := f.read(65536):
                hasher.update(chunk)
        return hasher.hexdigest()

    def start_process(self):
        src = self.src_var.get().strip()
        dst = self.dst_var.get().strip()

        if not src or not os.path.isdir(src):
            messagebox.showerror("Error", "Please select a valid source folder.")
            return
        if not dst:
            messagebox.showerror("Error", "Please select a destination folder.")
            return
        if os.path.abspath(src) == os.path.abspath(dst):
            messagebox.showerror(
                "Error", "Source and destination folders cannot be the same."
            )
            return

        src_abs = os.path.normcase(os.path.abspath(src))
        dst_abs = os.path.normcase(os.path.abspath(dst))
        try:
            common_path = os.path.commonpath((src_abs, dst_abs))
        except ValueError:
            common_path = None
        if common_path in (src_abs, dst_abs):
            messagebox.showerror(
                "Error", "Source and destination folders cannot contain each other."
            )
            return

        # Reset UI
        self.start_btn.config(state="disabled")
        self.scanned_var.set("0")
        self.skipped_var.set("0")
        self.copied_var.set("0")
        self.errors_var.set("0")
        self.progress["value"] = 0
        self.pct_var.set("0%")
        self.status_var.set("Status: Gathering files...")

        # Run in background thread so UI doesn't freeze
        threading.Thread(
            target=self.run_dedup_copy, args=(src, dst), daemon=True
        ).start()

    def process_ui_queue(self):
        while True:
            try:
                event = self.ui_queue.get_nowait()
            except queue.Empty:
                break

            if event[0] == "progress":
                _, filename, scanned, skipped, copied, errors, percent = event
                self.status_var.set(f"Status: Processing {filename[:28]}...")
                self.scanned_var.set(str(scanned))
                self.skipped_var.set(str(skipped))
                self.copied_var.set(str(copied))
                self.errors_var.set(str(errors))
                self.progress["value"] = percent
                self.pct_var.set(f"{percent}%")
            elif event[0] == "complete":
                _, status, scanned, skipped, copied, errors = event
                self.status_var.set(status)
                self.scanned_var.set(str(scanned))
                self.skipped_var.set(str(skipped))
                self.copied_var.set(str(copied))
                self.errors_var.set(str(errors))
                if scanned:
                    self.progress["value"] = 100
                    self.pct_var.set("100%")
                self.start_btn.config(state="normal")

        self.root.after(100, self.process_ui_queue)

    def run_dedup_copy(self, src, dst):
        scanned = skipped = copied = errors = 0
        try:
            os.makedirs(dst, exist_ok=True)
        except OSError as exc:
            self.ui_queue.put(
                ("complete", f"Status: Failed to create destination: {exc}", 0, 0, 0, 1)
            )
            return

        def raise_walk_error(error):
            raise error

        all_files = []
        try:
            for root_dir, _, files in os.walk(src, onerror=raise_walk_error):
                for file in files:
                    all_files.append(os.path.join(root_dir, file))
        except OSError as exc:
            self.ui_queue.put(
                ("complete", f"Status: Failed to scan source: {exc}", 0, 0, 0, 1)
            )
            return

        total_files = len(all_files)
        if total_files == 0:
            self.ui_queue.put(
                ("complete", "Status: Done (No files found)", 0, 0, 0, 0)
            )
            return

        seen_hashes = set()
        try:
            for root_dir, _, files in os.walk(dst, onerror=raise_walk_error):
                for file in files:
                    filepath = os.path.join(root_dir, file)
                    try:
                        seen_hashes.add(self.get_file_hash(filepath))
                    except OSError:
                        errors += 1
        except OSError as exc:
            self.ui_queue.put(
                ("complete", f"Status: Failed to scan destination: {exc}", 0, 0, 0, 1)
            )
            return

        for idx, filepath in enumerate(all_files, start=1):
            scanned += 1
            try:
                file_hash = self.get_file_hash(filepath)
            except OSError:
                errors += 1
            else:
                if file_hash in seen_hashes:
                    skipped += 1
                else:
                    relative_path = os.path.relpath(filepath, src)
                    destination_path = os.path.join(dst, relative_path)
                    try:
                        os.makedirs(os.path.dirname(destination_path), exist_ok=True)
                        shutil.copy2(filepath, destination_path)
                    except OSError:
                        errors += 1
                    else:
                        seen_hashes.add(file_hash)
                        copied += 1

            percent = int(idx * 100 / total_files)
            self.ui_queue.put(
                (
                    "progress",
                    os.path.basename(filepath),
                    scanned,
                    skipped,
                    copied,
                    errors,
                    percent,
                ),
            )

        if errors:
            status = f"Status: Done with {errors} error(s)"
        else:
            status = "Status: Done"
        self.ui_queue.put(
            ("complete", status, scanned, skipped, copied, errors)
        )


if __name__ == "__main__":
    root = tk.Tk()
    icon = tk.PhotoImage(file=resource_path(os.path.join("assets", "dedupcopy.png")))
    root.iconphoto(True, icon)
    app = DedupCopyApp(root)
    app.root.mainloop()