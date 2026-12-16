DROP TABLE IF EXISTS vysledky;
DROP TABLE IF EXISTS zavody;
DROP TABLE IF EXISTS atleti;

CREATE TABLE atleti (
    id           INTEGER PRIMARY KEY,
    jmeno        TEXT    NOT NULL CHECK (length(trim(jmeno)) > 0),
    rok_narozeni INTEGER NOT NULL CHECK (rok_narozeni BETWEEN 1920 AND 2025),
    pohlavi      TEXT    NOT NULL CHECK (pohlavi IN ('M', 'Z'))
);

CREATE TABLE zavody (
    id    INTEGER PRIMARY KEY,
    nazev TEXT NOT NULL CHECK (length(trim(nazev)) > 0),
    misto TEXT NOT NULL CHECK (length(trim(misto)) > 0),
    datum TEXT NOT NULL CHECK (datum LIKE '____-__-__')
);

CREATE TABLE vysledky (
    id         INTEGER PRIMARY KEY,
    atlet_id   INTEGER NOT NULL REFERENCES atleti(id) ON DELETE CASCADE,
    zavod_id   INTEGER NOT NULL REFERENCES zavody(id) ON DELETE RESTRICT,
    disciplina TEXT    NOT NULL
        CHECK (disciplina IN ('100 m', '200 m', '400 m', '800 m', '1500 m')),
    cas_setiny INTEGER NOT NULL CHECK (cas_setiny > 0),
    umisteni   INTEGER CHECK (umisteni IS NULL OR umisteni >= 1),
    UNIQUE (atlet_id, zavod_id, disciplina)
);
