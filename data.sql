INSERT INTO atleti (id, jmeno, rok_narozeni, pohlavi) VALUES
    (1, 'Jakub Novotný',   2007, 'M'),
    (2, 'Tereza Králová',  2008, 'Z'),
    (3, 'Martin Procházka', 2006, 'M'),
    (4, 'Lucie Benešová',  2007, 'Z'),
    (5, 'Filip Kučera',    2008, 'M'),
    (6, 'Anna Veselá',     2009, 'Z');

INSERT INTO zavody (id, nazev, misto, datum) VALUES
    (1, 'Krajský přebor dorostu',   'Jihlava',              '2026-05-16'),
    (2, 'Velká cena Vysočiny',      'Žďár nad Sázavou',     '2026-06-06'),
    (3, 'Mistrovství ČR dorostu',   'Praha',                '2026-06-27'),
    (4, 'Memoriál J. Odložila',     'Praha',                '2026-08-12'),
    (5, 'Podzimní běžecký mítink',  'Havlíčkův Brod',       '2026-09-19');

INSERT INTO vysledky (id, atlet_id, zavod_id, disciplina, cas_setiny, umisteni) VALUES
    (1,  1, 1, '400 m',  5124, 1),
    (2,  3, 1, '400 m',  5198, 2),
    (3,  5, 1, '400 m',  5410, 4),
    (4,  2, 1, '200 m',  2589, 2),
    (5,  4, 1, '800 m', 13502, 1),
    (6,  1, 2, '200 m',  2295, 2),
    (7,  3, 2, '200 m',  2271, 1),
    (8,  6, 2, '100 m',  1288, 3),
    (9,  2, 2, '400 m',  5933, 1),
    (10, 1, 3, '400 m',  5061, 5),
    (11, 4, 3, '1500 m', 28411, NULL),
    (12, 3, 4, '400 m',  5105, 3),
    (13, 5, 5, '800 m', 12234, 2),
    (14, 6, 5, '100 m',  1271, 1),
    (15, 2, 5, '200 m',  2561, 1);
