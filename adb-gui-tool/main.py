import tkinter as tk
import subprocess

class AdbTool(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.master = master
        self.pack(fill=tk.BOTH, expand=True)
        self.create_widgets()

    def run_command(self):
        command = self.command_entry.get()
        if not command:
            return

        self.output_text.delete("1.0", tk.END)
        try:
            # Ensure the command starts with "adb" for security/safety
            if not command.startswith("adb"):
                self.output_text.insert(tk.END, "Error: Command must start with 'adb'")
                return

            result = subprocess.run(command, shell=True, capture_output=True, text=True, check=True)
            self.output_text.insert(tk.END, result.stdout)
            self.output_text.insert(tk.END, result.stderr)

            # Add to history
            if command not in self.history_listbox.get(0, tk.END):
                self.history_listbox.insert(tk.END, command)

        except FileNotFoundError:
            self.output_text.insert(tk.END, "Error: 'adb' command not found. Make sure it's in your system's PATH.")
        except subprocess.CalledProcessError as e:
            self.output_text.insert(tk.END, e.stdout)
            self.output_text.insert(tk.END, e.stderr)
        except Exception as e:
            self.output_text.insert(tk.END, f"An error occurred: {e}")

    def edit_command(self):
        selected_index = self.history_listbox.curselection()
        if not selected_index:
            return

        command = self.history_listbox.get(selected_index)
        self.command_entry.delete(0, tk.END)
        self.command_entry.insert(0, command)

    def delete_command(self):
        selected_index = self.history_listbox.curselection()
        if not selected_index:
            return
        self.history_listbox.delete(selected_index)

    def on_drag_start(self, event):
        self.drag_start_index = self.history_listbox.nearest(event.y)

    def on_drag_motion(self, event):
        if self.drag_start_index is not None:
            current_index = self.history_listbox.nearest(event.y)
            if current_index != self.drag_start_index:
                # This is where you could add a visual indicator
                pass

    def on_drag_release(self, event):
        if self.drag_start_index is not None:
            start_index = self.drag_start_index
            end_index = self.history_listbox.nearest(event.y)
            self.drag_start_index = None

            if start_index != end_index:
                command = self.history_listbox.get(start_index)
                self.history_listbox.delete(start_index)
                self.history_listbox.insert(end_index, command)
                self.history_listbox.selection_set(end_index)

    def create_widgets(self):
        # Command input
        self.command_frame = tk.Frame(self)
        self.command_frame.pack(fill=tk.X, padx=5, pady=5)

        self.command_label = tk.Label(self.command_frame, text="Command:")
        self.command_label.pack(side=tk.LEFT)

        self.command_entry = tk.Entry(self.command_frame)
        self.command_entry.pack(fill=tk.X, expand=True, side=tk.LEFT, padx=5)

        self.run_button = tk.Button(self.command_frame, text="Run", command=self.run_command)
        self.run_button.pack(side=tk.LEFT)

        # History and controls
        self.history_frame = tk.Frame(self)
        self.history_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.history_listbox = tk.Listbox(self.history_frame)
        self.history_listbox.pack(fill=tk.BOTH, expand=True, side=tk.LEFT)
        self.history_listbox.bind("<Button-1>", self.on_drag_start)
        self.history_listbox.bind("<B1-Motion>", self.on_drag_motion)
        self.history_listbox.bind("<ButtonRelease-1>", self.on_drag_release)
        self.drag_start_index = None

        self.history_controls_frame = tk.Frame(self.history_frame)
        self.history_controls_frame.pack(side=tk.LEFT, padx=5)

        self.edit_button = tk.Button(self.history_controls_frame, text="Edit", command=self.edit_command)
        self.edit_button.pack(fill=tk.X, pady=2)

        self.delete_button = tk.Button(self.history_controls_frame, text="Delete", command=self.delete_command)
        self.delete_button.pack(fill=tk.X, pady=2)

        # Output
        self.output_frame = tk.Frame(self)
        self.output_frame.pack(fill=tk.BOTH, expand=True, padx=5, pady=5)

        self.output_label = tk.Label(self.output_frame, text="Output:")
        self.output_label.pack(anchor=tk.W)

        self.output_text = tk.Text(self.output_frame, height=10)
        self.output_text.pack(fill=tk.BOTH, expand=True)

        self.quit = tk.Button(self, text="QUIT", fg="red",
                              command=self.master.destroy)
        self.quit.pack(side="bottom", pady=5)

if __name__ == "__main__":
    root = tk.Tk()
    root.title("ADB GUI Tool")
    root.geometry("600x600")
    app = AdbTool(master=root)
    app.mainloop()
