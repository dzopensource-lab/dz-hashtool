#!/usr/bin/env python3
"""DZ HashTool GUI - Tkinter interface.
Copyright (c) 2026 Oussama Boudinar <lionweb01@gmail.com>
GitHub: https://github.com/dzopensource-lab/dz-hashtool
License: MIT"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading, time
from pathlib import Path
from hashtool import hash_file, hash_text, ALGOS, human_size

BG = "#0a0805"
BG2 = "#1a1a1a"
GOLD = "#d4af37"
TEXT = "#e8e8f0"
MUTED = "#a0a0b0"
FONT = ("Segoe UI", 10)
FONT_B = ("Segoe UI", 10, "bold")
FONT_TITLE = ("Segoe UI", 14, "bold")
FONT_MONO = ("Consolas", 9)

def run_gui():
    root = tk.Tk()
    root.title("DZ HashTool")
    root.geometry("720x600")
    root.configure(bg=BG)
    header = tk.Frame(root, bg=BG)
    header.pack(fill="x", pady=15, padx=20)
    tk.Label(header, text="DZ HashTool", bg=BG, fg=GOLD, font=FONT_TITLE).pack(side="left")
    tk.Label(header, text="v1.0.0", bg=BG, fg=MUTED, font=FONT).pack(side="left", padx=10)
    mode_frame = tk.Frame(root, bg=BG)
    mode_frame.pack(fill="x", padx=20, pady=5)
    mode_var = tk.StringVar(value="file")
    tk.Radiobutton(mode_frame, text="File", variable=mode_var, value="file", bg=BG, fg=TEXT, selectcolor=BG2, activebackground=BG, activeforeground=GOLD, font=FONT).pack(side="left")
    tk.Radiobutton(mode_frame, text="Text", variable=mode_var, value="text", bg=BG, fg=TEXT, selectcolor=BG2, activebackground=BG, activeforeground=GOLD, font=FONT).pack(side="left", padx=10)
    file_frame = tk.Frame(root, bg=BG)
    file_frame.pack(fill="x", padx=20, pady=5)
    tk.Label(file_frame, text="Path:", bg=BG, fg=TEXT, font=FONT).pack(side="left")
    path_var = tk.StringVar()
    tk.Entry(file_frame, textvariable=path_var, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT, relief="flat").pack(side="left", fill="x", expand=True, padx=5, ipady=6)
    def browse():
        p = filedialog.askopenfilename(title="Select file")
        if p: path_var.set(p)
    tk.Button(file_frame, text="Browse", bg=GOLD, fg=BG, font=FONT_B, command=browse, relief="flat", padx=15, pady=5).pack(side="left")
    text_frame = tk.Frame(root, bg=BG)
    tk.Label(text_frame, text="Text:", bg=BG, fg=TEXT, font=FONT).pack(anchor="w")
    text_input = tk.Text(text_frame, height=4, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT, relief="flat")
    text_input.pack(fill="x", pady=5)
    algo_frame = tk.Frame(root, bg=BG)
    algo_frame.pack(fill="x", padx=20, pady=10)
    tk.Label(algo_frame, text="Algorithm:", bg=BG, fg=TEXT, font=FONT).pack(side="left")
    algo_var = tk.StringVar(value="sha256")
    ttk.Combobox(algo_frame, textvariable=algo_var, values=list(ALGOS.keys()), state="readonly", width=12, font=FONT).pack(side="left", padx=10)
    tk.Label(algo_frame, text="HMAC key (opt):", bg=BG, fg=MUTED, font=FONT).pack(side="left", padx=(20,5))
    key_var = tk.StringVar()
    tk.Entry(algo_frame, textvariable=key_var, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT, width=18, relief="flat").pack(side="left", ipady=4)
    def on_mode_change(*a):
        if mode_var.get() == "text":
            file_frame.pack_forget()
            text_frame.pack(fill="x", padx=20, pady=5, before=algo_frame)
        else:
            text_frame.pack_forget()
            file_frame.pack(fill="x", padx=20, pady=5, before=algo_frame)
    mode_var.trace_add("write", on_mode_change)
    btn_frame = tk.Frame(root, bg=BG)
    btn_frame.pack(fill="x", padx=20, pady=10)
    result_frame = tk.Frame(root, bg=BG)
    result_frame.pack(fill="both", expand=True, padx=20, pady=10)
    tk.Label(result_frame, text="Result:", bg=BG, fg=GOLD, font=FONT_B).pack(anchor="w")
    result_text = tk.Text(result_frame, height=8, bg=BG2, fg=TEXT, font=FONT_MONO, relief="flat", wrap="word")
    result_text.pack(fill="both", expand=True, pady=5)
    current = {"hash": ""}
    def compute():
        algo = algo_var.get()
        key = key_var.get() or None
        mode = mode_var.get()
        target = path_var.get()
        if mode == "file" and not target:
            messagebox.showerror("Error", "Select a file first.")
            return
        if mode == "text" and not text_input.get("1.0", "end").strip():
            messagebox.showerror("Error", "Enter some text.")
            return
        result_text.delete("1.0", "end")
        result_text.insert("end", "Computing...\n")
        def worker():
            try:
                t0 = time.time()
                if mode == "file":
                    h = hash_file(target, algo, key)
                    size = Path(target).stat().st_size
                    el = time.time() - t0
                    result_text.delete("1.0", "end")
                    result_text.insert("end", "Algorithm : " + algo.upper() + "\n")
                    result_text.insert("end", "Target    : " + Path(target).name + "\n")
                    result_text.insert("end", "Size      : " + human_size(size) + "\n")
                    result_text.insert("end", "Time      : %.3fs\n\n" % el)
                    result_text.insert("end", "Hash      :\n" + h + "\n")
                else:
                    txt = text_input.get("1.0", "end").rstrip("\n")
                    h = hash_text(txt, algo, key)
                    result_text.delete("1.0", "end")
                    result_text.insert("end", "Algorithm : " + algo.upper() + "\n")
                    result_text.insert("end", "Target    : text (" + str(len(txt)) + " chars)\n\n")
                    result_text.insert("end", "Hash      :\n" + h + "\n")
                current["hash"] = h
            except Exception as e:
                result_text.delete("1.0", "end")
                result_text.insert("end", "Error: " + str(e) + "\n")
        threading.Thread(target=worker, daemon=True).start()
    def copy_hash():
        if current["hash"]:
            root.clipboard_clear()
            root.clipboard_append(current["hash"])
            messagebox.showinfo("Copied", "Hash copied to clipboard.")
        else:
            messagebox.showinfo("Info", "Compute a hash first.")
    def compare():
        if not current["hash"]:
            messagebox.showinfo("Info", "Compute a hash first.")
            return
        dlg = tk.Toplevel(root)
        dlg.title("Compare")
        dlg.geometry("550x180")
        dlg.configure(bg=BG)
        tk.Label(dlg, text="Expected hash:", bg=BG, fg=TEXT, font=FONT).pack(pady=10)
        cmp_var = tk.StringVar()
        tk.Entry(dlg, textvariable=cmp_var, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT_MONO, relief="flat", width=60).pack(padx=20, ipady=6)
        lbl = tk.Label(dlg, text="", bg=BG, fg=TEXT, font=FONT_B)
        lbl.pack(pady=10)
        def do_cmp():
            if cmp_var.get().strip().lower() == current["hash"].lower():
                lbl.config(text="MATCH", fg="#4caf50")
            else:
                lbl.config(text="MISMATCH", fg="#e74c3c")
        tk.Button(dlg, text="Compare", bg=GOLD, fg=BG, font=FONT_B, command=do_cmp, relief="flat", padx=20, pady=5).pack()
    tk.Button(btn_frame, text="Compute", bg=GOLD, fg=BG, font=FONT_B, command=compute, relief="flat", padx=25, pady=8).pack(side="left")
    tk.Button(btn_frame, text="Copy Hash", bg=BG2, fg=TEXT, font=FONT, command=copy_hash, relief="flat", padx=15, pady=8).pack(side="left", padx=8)
    tk.Button(btn_frame, text="Compare", bg=BG2, fg=TEXT, font=FONT, command=compare, relief="flat", padx=15, pady=8).pack(side="left", padx=8)
    footer = tk.Frame(root, bg=BG)
    footer.pack(fill="x", side="bottom", pady=8)
    tk.Label(footer, text="(c) 2026 Oussama Boudinar - lionweb01@gmail.com", bg=BG, fg=MUTED, font=("Segoe UI", 8)).pack()
    tk.Label(footer, text="github.com/dzopensource-lab/dz-hashtool", bg=BG, fg=GOLD, font=("Segoe UI", 8, "underline")).pack()
    root.bind("<Return>", lambda e: compute())
    root.mainloop()

if __name__ == "__main__":
    run_gui()