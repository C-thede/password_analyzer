import tkinter as tk
from analyzer import PasswordAnalyzer
from validator import validate_password
from file_handling import save_result

app = tk.Tk()
app.title("Password Strength Analyzer")
app.geometry("400x400")
app.resizable(False, False)

tk.Label(app, text="Password Strength Analyzer", font=("Helvetica", 16, "bold")).pack(pady=15)
tk.Label(app, text="Enter the password you want checked:").pack()

entry = tk.Entry(app, show="*", width=35, font=("Helvetica", 12))
entry.pack(pady=8)

strength_var = tk.StringVar()
score_var = tk.StringVar()
details_var = tk.StringVar()
suggest_var = tk.StringVar()

tk.Label(app, textvariable=strength_var, font=("Helvetica", 14, "bold")).pack(pady=5)
tk.Label(app, textvariable=score_var).pack()
tk.Label(app, textvariable=details_var, justify="left", wraplength=350).pack(pady=5)
tk.Label(app, textvariable=suggest_var, justify="left", wraplength=350, fg="grey").pack(pady=5)

def analyze():
    is_valid, message = validate_password(entry.get())
    if not is_valid:
        strength_var.set(message)
        score_var.set("")
        details_var.set("")
        suggest_var.set("")
        return
    
    result = PasswordAnalyzer(entry.get()).check()

    strength_var.set(f"Stregnth :{result['strength_label']}")
    score_var.set(f"Score: {result['total_score']} / 100")
    details_var.set("\n".join(result["details"]))
    suggest_var.set("\n".join(f"→ {s}" for s in result["suggestions"]) if result["suggestions"] else "")
    save_result(result)
 
 
tk.Button(app, text="Analyze", command=analyze, width=15).pack(pady=10)
 
app.mainloop()