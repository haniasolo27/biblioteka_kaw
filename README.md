# ☕ Biblioteka kaw

Projekt zaliczeniowy z przedmiotu „Projektowanie aplikacji webowych” (SWPS).

## 1. Biblioteka kaw: domowy katalog kaw i ustawień młynka

**Problem:** kupuję kawę, metodą prób i błędów szukam dla niej odpowiedniego ustawienia młynka,
nigdzie go nie zapisuję. Kupując kawę ponownie, trzeba rozpocząć cały proces od początku (czyli kilka pierwszych kaw jest do wylania). Dodatkowo, kazdy młynek i metoda parzenia wymagają swojego poziomu mielenia.

**Rozwiązanie:** aplikacja dla domowych miłośników kawy, w której zapisuję kawy, ich ceny
oraz – co najważniejsze – **sprawdzone ustawienie mielenia dla każdej metody parzenia**.
Ta sama kawa potrzebuje innego mielenia do espresso, a innego do dripa, a na różnych młynkach
skale są różne, dlatego ustawienie mielenia łączy kawę, metodę parzenia i młynek.

## Co przechowuje aplikacja

- **Palarnia:** nazwa, miasto, strona internetowa.
- **Kawa:** nazwa, palarnia, stopień palenia (jasna / średnia / ciemna), obróbka (np. myta, naturalna), opis smaku, oznaczenie „mam na półce” (czy kawa jest teraz w domu), oznaczenie „ulubiona” i moja notatka.
- **Kawa:** nazwa, palarnia, stopień palenia (jasna / średnia / ciemna), obróbka (np. myta, naturalna), opis smaku,
  **Przepis** oznaczenie „mam na półce” (czy kawa jest teraz w domu), oznaczenie „ulubiona” i moja notatka.
- **Nuta smakowa:** np. czekolada, orzechy, owoce cytrusowe, karmel.
- **Metoda parzenia:** np. espresso, drip (V60), aeropress, french press, kawiarka.
- **Młynek:** nazwa / model i zakres skali mielenia (np. 0–40).
- **Ustawienie mielenia:** dla konkretnej kawy, metody i młynka – ustawienie mielenia,
  ilość kawy (g), ilość wody (ml), czas parzenia, ocena i notatka
  (np. „trochę za kwaśna, następnym razem drobniej”).
- **Zakup:** która kawa, data zakupu, cena, waga opakowania, sklep.

## Powiązania

- Palarnia ma wiele kaw, a kawa pochodzi z jednej palarni.
- Kawa może mieć wiele nut smakowych, a nuta smakowa występuje w wielu kawach.
- Kawa może mieć wiele zakupów (ta sama kawa kupowana wielokrotnie, w różnych cenach).
- Kawa może mieć wiele ustawień mielenia (np. osobne dla espresso i dla dripa).
- Każde ustawienie mielenia dotyczy jednej kawy, jednej metody parzenia i jednego młynka.
- Kawa może pasować do wielu przepisów, a przepis może pasować do wielu kaw.
- Przepis korzysta z jednej metody parzenia, a jedna metoda może być używana w wielu przepisach.

## Planowane funkcje

- Dodawanie i edycja kaw, palarni, metod parzenia i młynków w panelu administracyjnym.
- Zapisywanie sprawdzonego ustawienia mielenia dla danej kawy, metody i młynka.
- Strona kawy pokazująca „jak ją mielić” dla każdej metody parzenia.
- Historia zakupów i zmian ceny danej kawy.
- Filtrowanie kaw po palarni, stopniu palenia, metodzie parzenia i nucie smakowej.
- Wyszukiwanie kaw po nazwie.
- Oznaczanie kawy jako „mam na półce” i szybki podgląd kaw, które są teraz w domu.
- Dodawanie kaw do ulubionych i własnych notatek do kawy.
- Przepisy na napoje kawowe i przypisywanie kaw do przepisów, do których najlepiej pasują.


## Technologie

- [Python](https://www.python.org/): język programowania
- [Django](https://www.djangoproject.com/): framework webowy (**od labu 3**)
- [git](https://git-scm.com/) i [GitHub](https://github.com/): kontrola wersji

## Uruchomienie

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```
