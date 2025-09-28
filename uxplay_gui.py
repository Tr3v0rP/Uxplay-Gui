
import tkinter as tk
from tkinter import scrolledtext
import subprocess
import threading

class UxPlayGUI:
    def __init__(self, master):
        self.master = master
        master.title("UxPlay GUI")

        self.start_button = tk.Button(master, text="Start Server", command=self.start_uxplay)
        self.start_button.pack()

        self.stop_button = tk.Button(master, text="Stop Server", command=self.stop_uxplay, state=tk.DISABLED)
        self.stop_button.pack()

        self.output_area = scrolledtext.ScrolledText(master, wrap=tk.WORD)
        self.output_area.pack()

        self.uxplay_process = None

    def start_uxplay(self):
        self.start_button.config(state=tk.DISABLED)
        self.stop_button.config(state=tk.NORMAL)
        self.output_area.delete(1.0, tk.END)
        self.output_area.insert(tk.INSERT, "Starting UxPlay server...\n")

        def run_uxplay():
            try:
                self.uxplay_process = subprocess.Popen(
                    ["uxplay"],
                    stdout=subprocess.PIPE,
                    stderr=subprocess.STDOUT,
                    universal_newlines=True,
                    bufsize=1
                )
                for line in self.uxplay_process.stdout:
                    self.output_area.insert(tk.INSERT, line)
                    self.output_area.see(tk.END)
                self.uxplay_process.wait()
            except FileNotFoundError:
                self.output_area.insert(tk.INSERT, "Error: 'uxplay' command not found.\n")
                self.output_area.insert(tk.INSERT, "Please make sure it is installed and in your PATH.\n")
            except Exception as e:
                self.output_area.insert(tk.INSERT, f"An error occurred: {e}\n")
            finally:
                self.start_button.config(state=tk.NORMAL)
                self.stop_button.config(state=tk.DISABLED)

        self.uxplay_thread = threading.Thread(target=run_uxplay)
        self.uxplay_thread.daemon = True
        self.uxplay_thread.start()

    def stop_uxplay(self):
        if self.uxplay_process:
            self.uxplay_process.terminate()
            self.output_area.insert(tk.INSERT, "\nStopping UxPlay server...\n")
        self.start_button.config(state=tk.NORMAL)
        self.stop_button.config(state=tk.DISABLED)

if __name__ == "__main__":
    root = tk.Tk()
    gui = UxPlayGUI(root)
    root.mainloop()
