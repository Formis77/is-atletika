import sqlite3
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
DATABAZE = Path(__file__).parent / "databaze.db"


def get_db():
    db = sqlite3.connect(DATABAZE)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA foreign_keys = ON")
    return db


@app.template_filter("cas")
def format_cas(setiny):
    sekundy = setiny / 100
    if sekundy < 60:
        return f"{sekundy:.2f} s"
    minuty = int(sekundy // 60)
    return f"{minuty}:{sekundy - minuty * 60:05.2f}"


@app.route("/")
def index():
    db = get_db()
    atleti = db.execute(
        """
        SELECT a.id, a.jmeno, a.rok_narozeni, a.pohlavi,
               COUNT(v.id) AS pocet_vysledku
        FROM atleti AS a
        LEFT JOIN vysledky AS v ON v.atlet_id = a.id
        GROUP BY a.id
        ORDER BY a.jmeno
        """
    ).fetchall()
    db.close()
    return render_template("index.html", atleti=atleti)


@app.route("/atlet/<int:atlet_id>")
def atlet(atlet_id):
    db = get_db()
    atlet = db.execute(
        "SELECT * FROM atleti WHERE id = ?", (atlet_id,)
    ).fetchone()

    if atlet is None:
        db.close()
        abort(404)

    vysledky = db.execute(
        """
        SELECT z.id AS zavod_id, z.nazev, z.misto, z.datum,
               v.disciplina, v.cas_setiny, v.umisteni
        FROM vysledky AS v
        JOIN zavody AS z ON z.id = v.zavod_id
        WHERE v.atlet_id = ?
        ORDER BY z.datum DESC
        """,
        (atlet_id,),
    ).fetchall()
    db.close()
    return render_template("atlet.html", atlet=atlet, vysledky=vysledky)


@app.route("/zavody")
def zavody():
    db = get_db()
    radky = db.execute(
        """
        SELECT z.id, z.nazev, z.misto, z.datum,
               COUNT(v.id) AS pocet_vysledku
        FROM zavody AS z
        LEFT JOIN vysledky AS v ON v.zavod_id = z.id
        GROUP BY z.id
        ORDER BY z.datum DESC
        """
    ).fetchall()
    db.close()
    return render_template("zavody.html", zavody=radky)


@app.route("/zavod/<int:zavod_id>")
def zavod(zavod_id):
    db = get_db()
    zavod = db.execute(
        "SELECT * FROM zavody WHERE id = ?", (zavod_id,)
    ).fetchone()

    if zavod is None:
        db.close()
        abort(404)

    vysledky = db.execute(
        """
        SELECT a.id AS atlet_id, a.jmeno,
               v.disciplina, v.cas_setiny, v.umisteni
        FROM vysledky AS v
        JOIN atleti AS a ON a.id = v.atlet_id
        WHERE v.zavod_id = ?
        ORDER BY v.disciplina, v.cas_setiny
        """,
        (zavod_id,),
    ).fetchall()
    db.close()
    return render_template("zavod.html", zavod=zavod, vysledky=vysledky)

@app.route("/atlet/novy", methods=["GET", "POST"])
def atlet_novy():
    chyba = None
    if request.method == "POST":
        jmeno = request.form["jmeno"]
        rok = request.form["rok_narozeni"]
        pohlavi = request.form["pohlavi"]
        db = get_db()
        try:
            db.execute(
                "INSERT INTO atleti (jmeno, rok_narozeni, pohlavi) VALUES (?, ?, ?)",
                (jmeno, rok, pohlavi),
            )
            db.commit()
            db.close()
            return redirect(url_for("index"))
        except sqlite3.IntegrityError:
            db.close()
            chyba = "Neplatne udaje"
    return render_template("atlet_novy.html", chyba=chyba)


if __name__ == "__main__":
    app.run(debug=True)
