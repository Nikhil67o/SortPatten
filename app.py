from flask import Flask, request, render_template_string
import random
from itertools import combinations

app = Flask(__name__)

# ---------------- HOME PAGE ----------------
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        amt120 = int(request.form["amt120"])
        amt90 = int(request.form["amt90"])

        patterns120 = generate_output_120(amt120).split("\n")
        patterns90 = generate_output_90(amt90).split("\n")

        # Randomize pattern order every time
        random.shuffle(patterns120)
        random.shuffle(patterns90)

        # Create batches
        batches = make_batches(patterns120, patterns90)

        output = ""
        for person, data in batches.items():
            output += f"\n===== {person} =====\n\n"
            output += "\n".join(data)
            output += "\n"

        return render_template_string("""
        <h2>Generated Patterns for 10 People</h2>
        <pre style="white-space: pre-wrap;">{{ output }}</pre>
        <a href="/">⬅ Back</a>
        """, output=output)

    return render_template_string("""
    <h2>Enter Amounts</h2>
    <form method="post">
        <label>Amount for 120 Pattern</label><br>
        <input type="number" name="amt120" required><br><br>

        <label>Amount for 90 Pattern</label><br>
        <input type="number" name="amt90" required><br><br>

        <button type="submit">Generate Patterns</button>
    </form>
    """)

# ---------------- LOGIC ----------------
def split_amount(total):
    parts = []
    while total > 0:
        if total <= 300:
            parts.append(total)
            break
        v = random.randint(1, 300)
        parts.append(v)
        total -= v
    return parts

def generate_output_120(total):
    digits = [0,1,2,3,4,5,6,7,8,9]
    lines = []

    for c in combinations(digits, 3):
        c_sorted = sorted(c, key=lambda x: 10 if x == 0 else x)
        parts = split_amount(total)
        lines.append(f"{''.join(map(str,c_sorted))} -> {parts} = {sum(parts)}")

    return "\n".join(lines)

def generate_output_90(total):
    digits = [0,1,2,3,4,5,6,7,8,9]
    unique = {}
    lines = []

    for d in digits:
        for s in digits:
            if d != s:
                combo = sorted([d, d, s], key=lambda x: 10 if x == 0 else x)
                unique["".join(map(str, combo))] = split_amount(total)

    for k, v in unique.items():
        lines.append(f"{k} -> {v} = {sum(v)}")

    return "\n".join(lines)

def make_batches(list120, list90):
    batches = {}
    for i in range(10):
        batch = list120[i*12:(i+1)*12] + list90[i*9:(i+1)*9]
        batches[f"Person {i+1}"] = batch
    return batches

# ---------------- RUN APP ----------------
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)
