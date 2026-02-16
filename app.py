from flask import Flask, render_template, request, redirect, session, url_for
from techniques import MITRE_TECHNIQUES
from detection import detect_technique

app = Flask(__name__)
app.secret_key = "supersecretkey"  # Trocar em produção

# ===============================
# LOGIN SIMULADO (SOC)
# ===============================

USERS = {
    "socadmin": "mitre123"
}


@app.route("/", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if USERS.get(username) == password:
            session["user"] = username
            return redirect(url_for("dashboard"))
        else:
            return render_template("login.html", error="Invalid credentials")

    return render_template("login.html")


# ===============================
# DASHBOARD
# ===============================

@app.route("/dashboard")
def dashboard():
    if "user" not in session:
        return redirect(url_for("login"))

    techniques_list = []
    total_score = 0

    for tech_id, tech_data in MITRE_TECHNIQUES.items():
        detected = detect_technique(tech_id)

        technique_entry = {
            "id": tech_id,
            "name": tech_data["name"],
            "tactic": tech_data["tactic"],
            "severity": tech_data["severity"],
            "ckc_phase": tech_data["ckc_phase"],
            "detected": detected
        }

        techniques_list.append(technique_entry)

        # Score baseado na severidade das técnicas detectadas
        if detected:
            total_score += tech_data["severity"]

    return render_template(
        "dashboard.html",
        techniques=techniques_list,
        score=total_score,
        user=session["user"]
    )


# ===============================
# LOGOUT
# ===============================

@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("login"))


# ===============================
# RUN APP
# ===============================

if __name__ == "__main__":
    app.run(debug=True)
