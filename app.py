from flask import Flask, request, render_template, g, redirect, url_for
import sqlite3

# Kolonner vi vil hente fra databasen
COLUMNS = ["title", "genre", "director", "year"]

# Opretter et Flask-app objekt
app = Flask(__name__)

# Navnet på databasen
DB_Film = "Movies.db"

# Funktion til at oprette forbindelse til databasen
def get_db_films():
    if "db" not in g:  
        g.db = sqlite3.connect(DB_Film)  
        g.db.row_factory = sqlite3.Row   
    return g.db

# Sørger for at lukke databasen når app-contexten afsluttes (f.eks. efter en request)
@app.teardown_appcontext
def close_db(exception):
    db = g.pop("db", None)  
    if db is not None:
        db.close()  # 

# Route til at vise filmoversigten (/movies)
@app.route("/movies")
def movies_page():
    search_query = request.args.get("search", "").strip().lower() 
    db = get_db_films()  
    with db:
        if search_query: 
            where_clause = " OR ".join([f"LOWER({col}) LIKE ?" for col in COLUMNS])
            params = [f"%{search_query}%" for _ in COLUMNS]  
            cur = db.execute(
                f"SELECT {', '.join(COLUMNS)} FROM movies WHERE {where_clause}",
                params
            )
            data = cur.fetchall()  # Henter alle resultater
        else:
            data = []  # Hvis ingen søgning → tom liste 

    # Konverterer rækkerne til dictionaries så de kan sendes til templaten
    movies = [dict(u) for u in data]
    return render_template(
        "films.html",
        title="Filmoversigt",
        movies=movies,
        search=search_query
    )

# Route til at tilføje en ny film (kun POST-anmodninger)
@app.route("/add", methods=["POST"])
def add_movie():
    db = get_db_films()  
    # Henter input fra formularen
    title = request.form["title"]
    genre = request.form["genre"]
    director = request.form["director"]
    year = request.form["year"]

    # Indsætter en ny række i databasen
    db.execute(
        "INSERT INTO movies (title, genre, director, year) VALUES (?, ?, ?, ?)",
        (title, genre, director, year),
    )
    db.commit()  # Gem ændringer
    return redirect(url_for("movies_page"))  # Redirect tilbage til filmoversigten

@app.route("/")      
def index():            
    return render_template("index.html", title="Forside")

@app.route("/docs")
def docs():
    return render_template("docs.html", title="Dokumentation")

# Starter Flask serveren hvis scriptet køres direkte
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=8080, debug=True)
