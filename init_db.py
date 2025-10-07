import sqlite3

DB_Film = "Movies.db"

movies = [
    ("The Shawshank Redemption", "Drama", "Frank Darabont", 1994),
    ("The Godfather", "Crime", "Francis Ford Coppola", 1972),
    ("The Dark Knight", "Action", "Christopher Nolan", 2008),
    ("Pulp Fiction", "Crime", "Quentin Tarantino", 1994),
    ("Forrest Gump", "Drama", "Robert Zemeckis", 1994),
    ("Inception", "Sci-Fi", "Christopher Nolan", 2010),
    ("Fight Club", "Drama", "David Fincher", 1999),
    ("The Matrix", "Sci-Fi", "Lana Wachowski, Lilly Wachowski", 1999),
    ("Goodfellas", "Crime", "Martin Scorsese", 1990),
    ("The Lord of the Rings: The Return of the King", "Fantasy", "Peter Jackson", 2003),
    ("Star Wars: Episode V - The Empire Strikes Back", "Sci-Fi", "Irvin Kershner", 1980),
    ("Interstellar", "Sci-Fi", "Christopher Nolan", 2014),
    ("Parasite", "Thriller", "Bong Joon-ho", 2019),
    ("Gladiator", "Action", "Ridley Scott", 2000),
    ("Jurassic Park", "Adventure", "Steven Spielberg", 1993),
    ("The Lion King", "Animation", "Roger Allers, Rob Minkoff", 1994),
    ("Saving Private Ryan", "War", "Steven Spielberg", 1998),
    ("The Green Mile", "Drama", "Frank Darabont", 1999),
    ("Braveheart", "Historical", "Mel Gibson", 1995),
    ("The Silence of the Lambs", "Thriller", "Jonathan Demme", 1991),
    ("Se7en", "Thriller", "David Fincher", 1995),
    ("Avengers: Endgame", "Action", "Anthony Russo, Joe Russo", 2019),
    ("Titanic", "Romance", "James Cameron", 1997),
    ("Avatar", "Sci-Fi", "James Cameron", 2009),
    ("Casablanca", "Romance", "Michael Curtiz", 1942),
    ("The Departed", "Crime", "Martin Scorsese", 2006),
    ("Whiplash", "Drama", "Damien Chazelle", 2014),
    ("The Prestige", "Mystery", "Christopher Nolan", 2006),
    ("The Usual Suspects", "Crime", "Bryan Singer", 1995),
    ("The Social Network", "Drama", "David Fincher", 2010),
    ("La La Land", "Musical", "Damien Chazelle", 2016),
    ("Shutter Island", "Thriller", "Martin Scorsese", 2010),
    ("The Wolf of Wall Street", "Biography", "Martin Scorsese", 2013),
    ("Django Unchained", "Western", "Quentin Tarantino", 2012),
    ("Inglourious Basterds", "War", "Quentin Tarantino", 2009),
    ("Mad Max: Fury Road", "Action", "George Miller", 2015),
    ("The Revenant", "Adventure", "Alejandro González Iñárritu", 2015),
    ("Her", "Sci-Fi", "Spike Jonze", 2013),
    ("The Truman Show", "Drama", "Peter Weir", 1998),
    ("Amélie", "Romance", "Jean-Pierre Jeunet", 2001),
    ("City of God", "Crime", "Fernando Meirelles", 2002),
    ("Oldboy", "Thriller", "Park Chan-wook", 2003),
    ("The Pianist", "Biography", "Roman Polanski", 2002),
    ("Schindler's List", "Biography", "Steven Spielberg", 1993),
    ("The Grand Budapest Hotel", "Comedy", "Wes Anderson", 2014),
    ("The Big Lebowski", "Comedy", "Joel Coen, Ethan Coen", 1998),
    ("No Country for Old Men", "Thriller", "Ethan Coen, Joel Coen", 2007),
    ("Fargo", "Crime", "Joel Coen, Ethan Coen", 1996),
    ("Blade Runner", "Sci-Fi", "Ridley Scott", 1982),
    ("Blade Runner 2049", "Sci-Fi", "Denis Villeneuve", 2017),
    ("Dune", "Sci-Fi", "Denis Villeneuve", 2021),
    ("Arrival", "Sci-Fi", "Denis Villeneuve", 2016),
    ("The Sixth Sense", "Thriller", "M. Night Shyamalan", 1999),
    ("Unbreakable", "Thriller", "M. Night Shyamalan", 2000),
    ("Split", "Thriller", "M. Night Shyamalan", 2016),
    ("Joker", "Drama", "Todd Phillips", 2019),
    ("The Batman", "Action", "Matt Reeves", 2022),
    ("Iron Man", "Action", "Jon Favreau", 2008),
    ("The Avengers", "Action", "Joss Whedon", 2012),
    ("Guardians of the Galaxy", "Action", "James Gunn", 2014),
    ("Doctor Strange", "Action", "Scott Derrickson", 2016),
    ("Black Panther", "Action", "Ryan Coogler", 2018),
    ("Spider-Man: No Way Home", "Action", "Jon Watts", 2021),
    ("Captain America: The Winter Soldier", "Action", "Anthony Russo, Joe Russo", 2014),
    ("Deadpool", "Comedy", "Tim Miller", 2016),
    ("Logan", "Action", "James Mangold", 2017),
    ("The Hunger Games", "Adventure", "Gary Ross", 2012),
    ("Catching Fire", "Adventure", "Francis Lawrence", 2013),
    ("Mockingjay Part 1", "Adventure", "Francis Lawrence", 2014),
    ("Mockingjay Part 2", "Adventure", "Francis Lawrence", 2015),
    ("Harry Potter and the Sorcerer's Stone", "Fantasy", "Chris Columbus", 2001),
    ("Harry Potter and the Chamber of Secrets", "Fantasy", "Chris Columbus", 2002),
    ("Harry Potter and the Prisoner of Azkaban", "Fantasy", "Alfonso Cuarón", 2004),
    ("Harry Potter and the Goblet of Fire", "Fantasy", "Mike Newell", 2005),
    ("Harry Potter and the Order of the Phoenix", "Fantasy", "David Yates", 2007),
    ("Harry Potter and the Half-Blood Prince", "Fantasy", "David Yates", 2009),
    ("Harry Potter and the Deathly Hallows Part 1", "Fantasy", "David Yates", 2010),
    ("Harry Potter and the Deathly Hallows Part 2", "Fantasy", "David Yates", 2011),
    ("Fantastic Beasts and Where to Find Them", "Fantasy", "David Yates", 2016),
    ("Fantastic Beasts: The Crimes of Grindelwald", "Fantasy", "David Yates", 2018),
    ("Fantastic Beasts: The Secrets of Dumbledore", "Fantasy", "David Yates", 2022),
    ("The Hobbit: An Unexpected Journey", "Fantasy", "Peter Jackson", 2012),
    ("The Hobbit: The Desolation of Smaug", "Fantasy", "Peter Jackson", 2013),
    ("The Hobbit: The Battle of the Five Armies", "Fantasy", "Peter Jackson", 2014),
    ("The Lord of the Rings: The Fellowship of the Ring", "Fantasy", "Peter Jackson", 2001),
    ("The Lord of the Rings: The Two Towers", "Fantasy", "Peter Jackson", 2002),
    ("Frozen", "Animation", "Chris Buck, Jennifer Lee", 2013),
    ("Frozen II", "Animation", "Chris Buck, Jennifer Lee", 2019),
    ("Moana", "Animation", "Ron Clements, John Musker", 2016),
    ("Zootopia", "Animation", "Byron Howard, Rich Moore", 2016),
    ("Encanto", "Animation", "Jared Bush, Byron Howard", 2021),
    ("Toy Story", "Animation", "John Lasseter", 1995),
    ("Toy Story 2", "Animation", "John Lasseter", 1999),
    ("Toy Story 3", "Animation", "Lee Unkrich", 2010),
    ("Toy Story 4", "Animation", "Josh Cooley", 2019),
    ("Finding Nemo", "Animation", "Andrew Stanton", 2003),
    ("Finding Dory", "Animation", "Andrew Stanton", 2016),
    ("Up", "Animation", "Pete Docter, Bob Peterson", 2009),
    ("Coco", "Animation", "Lee Unkrich, Adrian Molina", 2017),
    ("Inside Out", "Animation", "Pete Docter", 2015),
]

conn = sqlite3.connect(DB_Film)
cur = conn.cursor()

# Opret tabel hvis den ikke findes
cur.execute("""
CREATE TABLE IF NOT EXISTS movies (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT NOT NULL,
    genre TEXT NOT NULL,
    director TEXT NOT NULL,
    year INTEGER NOT NULL,
    UNIQUE(title, year) ON CONFLICT IGNORE
)
""")

# Indsæt film (ignorer dubletter)
cur.executemany(
    "INSERT OR IGNORE INTO movies (title, genre, director, year) VALUES (?, ?, ?, ?)",
    movies
)

conn.commit()
conn.close()

print("✅ Database er klar – film tilføjet uden dubletter!")
