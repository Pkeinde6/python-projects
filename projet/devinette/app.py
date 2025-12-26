from flask import Flask, render_template, request, session, redirect, url_for
import random

app = Flask(__name__)
app.secret_key = "secret_key_devine"

mot = "devine"
indices = {
    0: "C'est un verbe.",
    1: "Synonyme de 'trouve'.",
    2: "Il est conjugué à l'impératif.",
    3: "Il commence par la lettre 'd'.",
    4: "Il contient 6 lettres.",
    5: "On l'utilise dans les jeux de mots ou d'enquêtes."
}

@app.route("/", methods=["GET", "POST"])
def index():
    # Initialisation de la session
    if "vie" not in session:
        session["vie"] = 7
        session["trouve"] = []
        session["lettres"] = []
        session["indices_utilises"] = []
        session["chance"] = 2

    message = ""

    if request.method == "POST":
        action = request.form.get("action")

        # Demande d'indice
        if action == "indice":
            if session["vie"] > 1 and len(session["indices_utilises"]) < len(indices):
                i = len(session["indices_utilises"])
                session["indices_utilises"].append(i)
                session["vie"] -= 1
                message = f"💡 Indice : {indices[i]}"
            elif session["vie"] <= 1:
                message = "❌ Vous n'avez pas assez de vies pour demander un indice."
            else:
                message = "🔍 Tous les indices ont été utilisés."

        # Proposition d'une lettre
        else:
            lettre = action.lower().strip()
            if not lettre.isalpha() or len(lettre) != 1:
                message = "❌ Entrez une seule lettre valide."
            elif lettre in session["lettres"]:
                if session["chance"] > 0:
                    session["chance"] -= 1
                    message = f"⚠️ Lettre déjà utilisée. Chance restante : {session['chance']}"
                else:
                    session["vie"] -= 1
                    message = f"😓 Toujours la même lettre... -1 vie ({session['vie']} restantes)."
            else:
                session["lettres"].append(lettre)
                if lettre in mot:
                    session["trouve"].append(lettre)
                    message = "✅ Bonne lettre !"
                else:
                    session["vie"] -= 1
                    message = f"❌ Mauvaise lettre. Vies restantes : {session['vie']}"

    # Vérifier victoire ou défaite
    mot_affiche = ' '.join([l if l in session["trouve"] else '_' for l in mot])
    gagne = all(l in session["trouve"] for l in mot)
    perdu = session["vie"] <= 0

    return render_template(
        "index.html",
        mot_affiche=mot_affiche,
        vie=session["vie"],
        lettres=session["lettres"],
        indices_utilises=[indices[i] for i in session["indices_utilises"]],
        message=message,
        gagne=gagne,
        perdu=perdu,
        mot=mot
    )

@app.route("/reset")
def reset():
    session.clear()
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(debug=True)
