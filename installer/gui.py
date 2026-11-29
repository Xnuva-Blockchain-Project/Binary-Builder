# SPDX-License-Identifier: MIT
"""Local desktop installer frontend; requires Python 3 and Tk."""
import queue
import threading
import tkinter as tk
from tkinter import filedialog, messagebox, ttk
from pathlib import Path
from .core import install

def main():
    root=tk.Tk()
    root.title("XNUVA Application Installer — experimental")
    root.columnconfigure(1,weight=1)
    archive=tk.StringVar()
    sha=tk.StringVar()
    version=tk.StringVar()
    closed=tk.BooleanVar()
    status=tk.StringVar(value="Choose a trusted release archive.")
    results=queue.Queue()
    ttk.Label(root,text="Aurzola Core · Linux x86-64").grid(row=0,column=0,columnspan=3,padx=12,pady=12)
    for row,label,var in [(1,"Release archive",archive),(2,"Trusted SHA-256",sha),(3,"Release version",version)]:
        ttk.Label(root,text=label).grid(row=row,column=0,sticky="w",padx=8,pady=4)
        ttk.Entry(root,textvariable=var,width=50).grid(row=row,column=1,sticky="ew",padx=8)
    ttk.Button(root,text="Browse",command=lambda:archive.set(filedialog.askopenfilename(filetypes=[("Release archive","*.tar.gz")]))).grid(row=1,column=2,padx=8)
    ttk.Checkbutton(root,text="I have closed the wallet and daemon and backed up my wallet.",variable=closed).grid(row=4,column=0,columnspan=3,padx=8,pady=8,sticky="w")
    ttk.Label(root,text="Only application files are installed. Wallet data is not migrated.\nVerify the checksum using an independently trusted release source.").grid(row=5,column=0,columnspan=3,padx=8,pady=8,sticky="w")
    ttk.Label(root,textvariable=status,wraplength=500).grid(row=7,column=0,columnspan=3,padx=8,pady=8)
    def begin():
        if not closed.get():
            messagebox.showerror("Installation","Close and back up the wallet first.")
            return
        args=("aurzola",Path(archive.get()),sha.get().strip(),version.get().strip())
        if not messagebox.askyesno("Confirm installation","Install this verified release? The installer does not launch the wallet."):
            return
        button.state(["disabled"])
        root.protocol("WM_DELETE_WINDOW",lambda:None)
        status.set("Verifying and installing…")
        def run():
            try:
                result=install(*args,closed=True)
                results.put((True,result["active"]))
            except Exception as e:
                results.put((False,str(e)))
        threading.Thread(target=run,daemon=False).start()
        root.after(100,poll)
    def poll():
        try:
            ok,msg=results.get_nowait()
        except queue.Empty:
            root.after(100,poll)
            return
        button.state(["!disabled"])
        root.protocol("WM_DELETE_WINDOW",root.destroy)
        status.set("Installed. Launch from your application menu." if ok else "Installation stopped.")
        (messagebox.showinfo if ok else messagebox.showerror)("Installation",msg)
    button=ttk.Button(root,text="Install / Upgrade",command=begin)
    button.grid(row=6,column=0,columnspan=3,pady=10)
    root.mainloop()

if __name__=="__main__":
    main()
