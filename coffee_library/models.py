from django.db import models


class Roastery(models.Model):
    name = models.CharField("Nazwa", max_length=200)
    city = models.CharField("Miasto", max_length=100, blank=True)
    website = models.URLField("Strona WWW", blank=True)

    #nazwa po polsku w adminie
    class Meta:
        verbose_name = "Palarnia"
        verbose_name_plural = "Palarnie"

    def __str__(self):
        return self.name


class Coffee(models.Model):
    ROAST_LEVEL_CHOICES = [
        ("light", "jasna"),
        ("medium", "średnia"),
        ("dark", "ciemna"),
    ]
    #utworzenie listy opcji
    PROCESS_CHOICES = [
        ("natural", "naturalna"),
        ("washed", "myta"),
        ("honey", "honey (miodowa)"),
        ("anaerobic", "anaerobowa (beztlenowa)"),
        ("carbonic", "maceracja węglowa"),
        ("wet_hulled", "mokro łuskana (giling basah)"),
        ("other", "inna"),
    ]
    ORIGIN_CHOICES = [
        ("blend", "mieszanka (blend)"),
        ("bolivia", "Boliwia"),
        ("brazil", "Brazylia"),
        ("burundi", "Burundi"),
        ("china", "Chiny"),
        ("dr_congo", "Demokratyczna Republika Konga"),
        ("ecuador", "Ekwador"),
        ("ethiopia", "Etiopia"),
        ("guatemala", "Gwatemala"),
        ("honduras", "Honduras"),
        ("india", "Indie"),
        ("indonesia", "Indonezja"),
        ("jamaica", "Jamajka"),
        ("yemen", "Jemen"),
        ("kenya", "Kenia"),
        ("colombia", "Kolumbia"),
        ("costa_rica", "Kostaryka"),
        ("mexico", "Meksyk"),
        ("nicaragua", "Nikaragua"),
        ("panama", "Panama"),
        ("papua_new_guinea", "Papua-Nowa Gwinea"),
        ("peru", "Peru"),
        ("rwanda", "Rwanda"),
        ("el_salvador", "Salwador"),
        ("tanzania", "Tanzania"),
        ("uganda", "Uganda"),
        ("vietnam", "Wietnam"),
        ("other", "inny"),
    ]

    name = models.CharField("Nazwa", max_length=200)
    roastery = models.ForeignKey(
        Roastery,
        on_delete=models.PROTECT,
        related_name="coffees",
        verbose_name="Palarnia",
    )
    #utworzenie pola na listę opcji
    roast_level = models.CharField("Stopień palenia", max_length=20, choices=ROAST_LEVEL_CHOICES)
    process = models.CharField("Obróbka", max_length=20, choices=PROCESS_CHOICES, blank=True)
    taste_description = models.TextField("Opis smaku", blank=True)
    origin_country = models.CharField("Pochodzenie ziaren", max_length=50, choices=ORIGIN_CHOICES, blank=True)
    shop_url = models.URLField("Link do sklepu", blank=True)
    on_shelf = models.BooleanField("Na półce", default=False)
    is_favorite = models.BooleanField("Ulubiona", default=False)
    my_note = models.TextField("Moja notatka", blank=True)

    class Meta:
        verbose_name = "Kawa"
        verbose_name_plural = "Kawy"

    def __str__(self):
        return f"{self.name} ({self.roastery})"