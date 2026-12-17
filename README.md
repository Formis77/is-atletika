# Atletické závody – informační systém

Webová aplikace pro evidenci atletů, závodů a jejich výsledků v běžeckých disciplínách (100 m až 1500 m)

## Role

- **Návštěvník** – kdokoli (rodiče, fanoušci), jen si prohlíží výsledky
- **Atlet** – člen oddílu, prohlíží si výsledky a může upravit své osobní údaje
- **Trenér** – zapisuje závody a výsledky
- **Administrátor** – spravuje atlety a celý systém

## Matice oprávnění

| Role          | Tabulka  | Vytvořit (C) | Číst (R) | Upravit (U) | Smazat (D) |
| ------------- | -------- | :----------: | :------: | :---------: | :--------: |
| Návštěvník    | atleti   |      –       |   ano    |      –      |     –      |
|               | zavody   |      –       |   ano    |      –      |     –      |
|               | vysledky |      –       |   ano    |      –      |     –      |
| Atlet         | atleti   |      –       |   ano    |  jen sebe   |     –      |
|               | zavody   |      –       |   ano    |      –      |     –      |
|               | vysledky |      –       |   ano    |      –      |     –      |
| Trenér        | atleti   |     ano      |   ano    |     ano     |     –      |
|               | zavody   |     ano      |   ano    |     ano     |    ano     |
|               | vysledky |     ano      |   ano    |     ano     |    ano     |
| Administrátor | vše      |     ano      |   ano    |     ano     |    ano     |

## Jak spustit

```
pip install -r requirements.txt
python init_db.py
python app.py
```
## Render

https://is-atletika.onrender.com/
