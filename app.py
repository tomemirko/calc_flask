from flask import Flask, render_template, request,redirect, session, url_for

from calcolatrice import Calcolatrice


app = Flask(__name__)
app.secret_key = "corsoITScrometomebuleano"
calcolatrice = Calcolatrice()


@app.route("/")
def input_form():
    risultato = session.pop("risultato", None)
    return render_template("template.html", risultato=risultato)


@app.route("/index", methods=["POST"])
def index():
    try:
        a = float(request.form.get("a", ""))
        b = float(request.form.get("b", ""))
        operazione = request.form.get("operazione", "")

        operazioni = {
            "somma": calcolatrice.somma,
            "sottrazione": calcolatrice.sottrazione,
            "moltiplicazione": calcolatrice.moltiplicazione,
            "divisione": calcolatrice.divisione,
            "resto": calcolatrice.resto,
        }
        risultato = operazioni[operazione](a, b)
    except (KeyError, ValueError):
        return render_template(
            "template.html",
            risultato="Inserisci dati validi.",
        )
    except ZeroDivisionError:
        return render_template(
            "template.html",
            risultato="Impossibile dividere per zero.",
        )

    session["risultato"] = risultato
    return redirect(url_for("input_form"))


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=True)
