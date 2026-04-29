import subprocess
import re
import time
from tkinter import *

def run_tests():
    start_time = time.time()

    result = subprocess.run(
        ["python", "-m", "pytest", "-v"],
        capture_output=True,
        text=True
    )

    end_time = time.time()
    duration = round(end_time - start_time, 2)

    output = result.stdout + "\n" + result.stderr

    output_box.delete("1.0", END)

    # -------------------------
    # STEP 2: Structured output
    # -------------------------
    output_box.insert(END, "===== TEST RESULTS =====\n\n")

    lines = output.split("\n")
    for line in lines:
        if "PASSED" in line or "FAILED" in line:
            clean_line = re.sub(r"\s+", " ", line)
            output_box.insert(END, clean_line + "\n")

    # -------------------------
    # STEP 3: Summary stats
    # -------------------------
    passed = output.count("PASSED")
    failed = output.count("FAILED")
    total = passed + failed

    # -------------------------
    # STEP 4: Summary update
    # -------------------------
    summary_label.config(
        text=f"Total: {total} | Passed: {passed} | Failed: {failed} | Time: {duration}s"
    )

    if failed == 0:
        summary_label.config(fg="light green")
    else:
        summary_label.config(fg="red")

    # Full raw log (optional view)
    output_box.insert(END, "\n\n===== FULL LOG =====\n\n")
    output_box.insert(END, output)


# -------------------------
# STEP 5: UI (Professional)
# -------------------------
root = Tk()
root.title("Smart Test Dashboard (Industry Level)")
root.geometry("900x600")
root.config(bg="#0f1117")

title = Label(
    root,
    text="TEST AUTOMATION DASHBOARD",
    font=("Arial", 18, "bold"),
    bg="#0f1117",
    fg="white"
)
title.pack(pady=10)

Button(
    root,
    text="▶ RUN TESTS",
    command=run_tests,
    bg="#1f8b4c",
    fg="white",
    font=("Arial", 12, "bold"),
    width=20
).pack(pady=10)

summary_label = Label(
    root,
    text="Total: 0 | Passed: 0 | Failed: 0 | Time: 0s",
    font=("Arial", 12),
    bg="#0f1117",
    fg="white"
)
summary_label.pack(pady=5)

output_box = Text(
    root,
    height=25,
    width=110,
    bg="#111827",
    fg="#00ffcc",
    insertbackground="white"
)
output_box.pack(pady=10)

root.mainloop()