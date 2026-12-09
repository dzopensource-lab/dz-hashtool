#!/usr/bin/env python3
"""DZ HashTool GUI v1.1.0 - Copyright (c) 2026 Oussama Boudinar <lionweb01@gmail.com>"""
import tkinter as tk
from tkinter import ttk, filedialog, messagebox
import threading, time, json
from pathlib import Path
from hashtool import hash_file, hash_text, ALGOS, human_size

BG = "#0a0805"
BG2 = "#1a1a1a"
GOLD = "#d4af37"
TEXT = "#e8e8f0"
MUTED = "#a0a0b0"
GREEN = "#4caf50"
RED = "#e74c3c"
FONT = ("Segoe UI", 10)
FONT_B = ("Segoe UI", 10, "bold")
FONT_TITLE = ("Segoe UI", 14, "bold")
FONT_MONO = ("Consolas", 9)

def run_gui():
    root = tk.Tk()
    root.title("DZ HashTool v1.1.0")
    root.geometry("850x700")
    root.configure(bg=BG)
    header = tk.Frame(root, bg=BG)
    header.pack(fill="x", pady=12, padx=20)
    tk.Label(header, text="DZ HashTool", bg=BG, fg=GOLD, font=FONT_TITLE).pack(side="left")
    tk.Label(header, text="v1.1.0", bg=BG, fg=MUTED, font=FONT).pack(side="left", padx=10)
    mode_frame = tk.Frame(root, bg=BG)
    mode_frame.pack(fill="x", padx=20, pady=4)
    mode_var = tk.StringVar(value="file")
    for opt in ["file", "folder", "text"]:
        tk.Radiobutton(mode_frame, text=opt.capitalize(), variable=mode_var, value=opt, bg=BG, fg=TEXT, selectcolor=BG2, activebackground=BG, activeforeground=GOLD, font=FONT).pack(side="left", padx=5)
    path_frame = tk.Frame(root, bg=BG)
    path_frame.pack(fill="x", padx=20, pady=4)
    tk.Label(path_frame, text="Path:", bg=BG, fg=TEXT, font=FONT).pack(side="left")
    path_var = tk.StringVar()
    tk.Entry(path_frame, textvariable=path_var, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT, relief="flat").pack(side="left", fill="x", expand=True, padx=5, ipady=6)
    def browse_file():
        p = filedialog.askopenfilename(title="Select file")
        if p: path_var.set(p)
    def browse_folder():
        p = filedialog.askdirectory(title="Select folder")
        if p: path_var.set(p)
    tk.Button(path_frame, text="File", bg=GOLD, fg=BG, font=FONT_B, command=browse_file, relief="flat", padx=10, pady=5).pack(side="left", padx=2)
    tk.Button(path_frame, text="Folder", bg=GOLD, fg=BG, font=FONT_B, command=browse_folder, relief="flat", padx=10, pady=5).pack(side="left", padx=2)
    text_frame = tk.Frame(root, bg=BG)
    tk.Label(text_frame, text="Text:", bg=BG, fg=TEXT, font=FONT).pack(anchor="w")
    text_input = tk.Text(text_frame, height=3, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT, relief="flat")
    text_input.pack(fill="x", pady=4)
    opt_frame = tk.Frame(root, bg=BG)
    opt_frame.pack(fill="x", padx=20, pady=4)
    tk.Label(opt_frame, text="Algorithm:", bg=BG, fg=TEXT, font=FONT).pack(side="left")
    algo_var = tk.StringVar(value="sha256")
    ttk.Combobox(opt_frame, textvariable=algo_var, values=list(ALGOS.keys()), state="readonly", width=12, font=FONT).pack(side="left", padx=8)
    tk.Label(opt_frame, text="HMAC:", bg=BG, fg=MUTED, font=FONT).pack(side="left", padx=(15, 4))
    key_var = tk.StringVar()
    tk.Entry(opt_frame, textvariable=key_var, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT, width=15, relief="flat").pack(side="left", ipady=4)
    rec_var = tk.BooleanVar(value=True)
    tk.Checkbutton(opt_frame, text="Recursive", variable=rec_var, bg=BG, fg=TEXT, selectcolor=BG2, activebackground=BG, activeforeground=GOLD, font=FONT).pack(side="left", padx=15)
    progress = ttk.Progressbar(root, mode="indeterminate")
    result_frame = tk.Frame(root, bg=BG)
    result_frame.pack(fill="both", expand=True, padx=20, pady=8)
    tk.Label(result_frame, text="Results:", bg=BG, fg=GOLD, font=FONT_B).pack(anchor="w")
    result_text = tk.Text(result_frame, height=6, bg=BG2, fg=TEXT, font=FONT_MONO, relief="flat", wrap="word")
    tree_frame = tk.Frame(result_frame, bg=BG)
    cols = ("hash", "path", "size", "time")
    tree = ttk.Treeview(tree_frame, columns=cols, show="headings", height=8)
    tree.heading("hash", text="Hash")
    tree.heading("path", text="Path")
    tree.heading("size", text="Size")
    tree.heading("time", text="Time")
    tree.column("hash", width=300)
    tree.column("path", width=320)
    tree.column("size", width=80)
    tree.column("time", width=60)
    vsb = ttk.Scrollbar(tree_frame, orient="vertical", command=tree.yview)
    tree.configure(yscrollcommand=vsb.set)
    tree.pack(side="left", fill="both", expand=True)
    vsb.pack(side="right", fill="y")
    result_text.pack(fill="both", expand=True, pady=4)
    entries = []
    def show_result(is_tree):
        result_text.pack_forget()
        tree_frame.pack_forget()
        if is_tree:
            tree_frame.pack(fill="both", expand=True, pady=4)
        else:
            result_text.pack(fill="both", expand=True, pady=4)
    def on_mode_change(*a):
        m = mode_var.get()
        path_frame.pack_forget()
        text_frame.pack_forget()
        if m == "text":
            text_frame.pack(fill="x", padx=20, pady=4, before=opt_frame)
        else:
            path_frame.pack(fill="x", padx=20, pady=4, before=opt_frame)
        show_result(m == "folder")
    mode_var.trace_add("write", on_mode_change)
    def compute():
        progress.pack_forget()
        algo = algo_var.get()
        key = key_var.get() or None
        mode = mode_var.get()
        for item in tree.get_children():
            tree.delete(item)
        entries.clear()
        result_text.delete("1.0", "end")
        if mode == "text":
            txt = text_input.get("1.0", "end").rstrip("\n")
            if not txt:
                messagebox.showerror("Error", "Enter some text.")
                return
            result_text.insert("end", "Computing...\n")
            progress.pack(fill="x", padx=20, pady=4)
            progress.start(10)
            def worker():
                try:
                    h = hash_text(txt, algo, key)
                    result_text.delete("1.0", "end")
                    result_text.insert("end", "Algorithm : " + algo.upper() + "\n")
                    result_text.insert("end", "Target    : text (" + str(len(txt)) + " chars)\n\n")
                    result_text.insert("end", "Hash      :\n" + h + "\n")
                    entries.append({"algo": algo, "target": "text", "hash": h})
                except Exception as e:
                    result_text.delete("1.0", "end")
                    result_text.insert("end", "Error: " + str(e) + "\n")
                finally:
                    progress.stop()
                    progress.pack_forget()
            threading.Thread(target=worker, daemon=True).start()
            return
        target = path_var.get()
        if not target:
            messagebox.showerror("Error", "Select a path first.")
            return
        progress.pack(fill="x", padx=20, pady=4)
        progress.start(10)
        if mode == "file":
            result_text.insert("end", "Computing...\n")
            def worker():
                try:
                    t0 = time.time()
                    h = hash_file(target, algo, key)
                    el = time.time() - t0
                    sz = Path(target).stat().st_size
                    result_text.delete("1.0", "end")
                    result_text.insert("end", "Algorithm : " + algo.upper() + "\n")
                    result_text.insert("end", "Target    : " + Path(target).name + "\n")
                    result_text.insert("end", "Size      : " + human_size(sz) + "\n")
                    result_text.insert("end", "Time      : " + format(el, ".3f") + "s\n\n")
                    result_text.insert("end", "Hash      :\n" + h + "\n")
                    entries.append({"algo": algo, "target": str(target), "hash": h, "size": sz, "elapsed": round(el, 3)})
                except Exception as e:
                    result_text.delete("1.0", "end")
                    result_text.insert("end", "Error: " + str(e) + "\n")
                finally:
                    progress.stop()
                    progress.pack_forget()
            threading.Thread(target=worker, daemon=True).start()
            return
        def folder_worker():
            try:
                base = Path(target)
                pattern = "**/*" if rec_var.get() else "*"
                files = [f for f in base.glob(pattern) if f.is_file()]
                for f in files:
                    try:
                        t0 = time.time()
                        h = hash_file(f, algo, key)
                        el = time.time() - t0
                        sz = f.stat().st_size
                        entries.append({"algo": algo, "target": str(f), "hash": h, "size": sz, "elapsed": round(el, 3)})
                        tree.insert("", "end", values=(h, str(f), human_size(sz), format(el, ".2f") + "s"))
                    except Exception as e:
                        tree.insert("", "end", values=("ERROR", str(f) + " - " + str(e), "-", "-"))
            except Exception as e:
                messagebox.showerror("Error", str(e))
            finally:
                progress.stop()
                progress.pack_forget()
        threading.Thread(target=folder_worker, daemon=True).start()
    def copy_one():
        if mode_var.get() == "folder":
            sel = tree.selection()
            if sel:
                h = tree.item(sel[0])["values"][0]
                root.clipboard_clear()
                root.clipboard_append(str(h))
                messagebox.showinfo("Copied", "Hash copied.")
            else:
                messagebox.showinfo("Info", "Select a row first.")
            return
        if entries:
            root.clipboard_clear()
            root.clipboard_append(entries[0]["hash"])
            messagebox.showinfo("Copied", "Hash copied.")
        else:
            messagebox.showinfo("Info", "Compute first.")
    def copy_all():
        if not entries:
            messagebox.showinfo("Info", "Nothing to copy.")
            return
        lines = [e["hash"] + "  " + e["target"] for e in entries]
        root.clipboard_clear()
        root.clipboard_append("\n".join(lines))
        messagebox.showinfo("Copied", "Copied " + str(len(lines)) + " entries.")
    def save_results():
        if not entries:
            messagebox.showinfo("Info", "Compute first.")
            return
        path = filedialog.asksaveasfilename(defaultextension=".sha256", filetypes=[("Checksum", "*.sha256"), ("JSON", "*.json"), ("CSV", "*.csv"), ("Text", "*.txt")])
        if not path:
            return
        ext = Path(path).suffix.lower()
        with open(path, "w", encoding="utf-8") as f:
            if ext == ".json":
                json.dump(entries, f, indent=2)
            elif ext == ".csv":
                f.write("hash,target,size,elapsed\n")
                for e in entries:
                    f.write(e["hash"] + "," + e["target"] + "," + str(e.get("size", "")) + "," + str(e.get("elapsed", "")) + "\n")
            else:
                for e in entries:
                    f.write(e["hash"] + "  " + e["target"] + "\n")
        messagebox.showinfo("Saved", "Saved " + str(len(entries)) + " entries.")
    def compare():
        if mode_var.get() == "folder" or not entries:
            messagebox.showinfo("Info", "Compare works on single results.")
            return
        dlg = tk.Toplevel(root)
        dlg.title("Compare Hash")
        dlg.geometry("620x200")
        dlg.configure(bg=BG)
        tk.Label(dlg, text="Expected hash:", bg=BG, fg=TEXT, font=FONT).pack(pady=10)
        cmp_var = tk.StringVar()
        tk.Entry(dlg, textvariable=cmp_var, bg=BG2, fg=TEXT, insertbackground=GOLD, font=FONT_MONO, relief="flat", width=70).pack(padx=20, ipady=6)
        lbl = tk.Label(dlg, text="", bg=BG, fg=TEXT, font=FONT_B)
        lbl.pack(pady=10)
        def do_cmp():
            if cmp_var.get().strip().lower() == entries[0]["hash"].lower():
                lbl.config(text="MATCH", fg=GREEN)
            else:
                lbl.config(text="MISMATCH", fg=RED)
        tk.Button(dlg, text="Compare", bg=GOLD, fg=BG, font=FONT_B, command=do_cmp, relief="flat", padx=20, pady=5).pack()
    btn_frame = tk.Frame(root, bg=BG)
    btn_frame.pack(fill="x", padx=20, pady=4)
    tk.Button(btn_frame, text="Compute", bg=GOLD, fg=BG, font=FONT_B, command=compute, relief="flat", padx=20, pady=8).pack(side="left")
    tk.Button(btn_frame, text="Copy", bg=BG2, fg=TEXT, font=FONT, command=copy_one, relief="flat", padx=12, pady=8).pack(side="left", padx=4)
    tk.Button(btn_frame, text="Copy All", bg=BG2, fg=TEXT, font=FONT, command=copy_all, relief="flat", padx=12, pady=8).pack(side="left", padx=4)
    tk.Button(btn_frame, text="Compare", bg=BG2, fg=TEXT, font=FONT, command=compare, relief="flat", padx=12, pady=8).pack(side="left", padx=4)
    tk.Button(btn_frame, text="Save", bg=BG2, fg=TEXT, font=FONT, command=save_results, relief="flat", padx=12, pady=8).pack(side="left", padx=4)
    footer = tk.Frame(root, bg=BG)
    footer.pack(fill="x", side="bottom", pady=6)
    tk.Label(footer, text="(c) 2026 Oussama Boudinar - lionweb01@gmail.com", bg=BG, fg=MUTED, font=("Segoe UI", 8)).pack()
    tk.Label(footer, text="github.com/dzopensource-lab/dz-hashtool", bg=BG, fg=GOLD, font=("Segoe UI", 8, "underline")).pack()
    root.mainloop()

if __name__ == "__main__":
    run_gui()