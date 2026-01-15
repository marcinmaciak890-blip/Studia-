def oblicz_rabat(aplikacja_mobilna: bool, wartosc_zamowienia: float, newsletter: bool) -> float:
    """
    Zwraca rabat w procentach (np. 12.5 oznacza 12,5%)
    """
    rabat = 0.0

    if aplikacja_mobilna:
        rabat += 2.5

    if newsletter:
        rabat += 5.0

    if 500 <= wartosc_zamowienia <= 1000:
        rabat += 5.0
    elif wartosc_zamowienia > 1000:
        rabat += 10.0

    # Maksymalny rabat
    if rabat > 15.0:
        rabat = 15.0

    return rabat


def main():
    aplikacja = input("Czy zakup przez aplikację mobilną? (Tak/Nie): ").strip().lower() == "tak"
    wartosc = float(input("Podaj wartość zamówienia: "))
    newsletter = input("Czy użyto kodu z newslettera? (Tak/Nie): ").strip().lower() == "tak"

    rabat = oblicz_rabat(aplikacja, wartosc, newsletter)
    kwota_po_rabacie = wartosc * (1 - rabat / 100)

    print(f"Przyznany rabat: {rabat:.1f}%")
    print(f"Kwota do zapłaty: {kwota_po_rabacie:.2f} zł")


# =========================
# TESTY POPRAWNOŚCI
# =========================
def testy():
    # brak rabatu
    assert oblicz_rabat(False, 100, False) == 0.0

    # tylko aplikacja mobilna
    assert oblicz_rabat(True, 100, False) == 2.5

    # tylko newsletter
    assert oblicz_rabat(False, 100, True) == 5.0

    # wartość 500–1000
    assert oblicz_rabat(False, 500, False) == 5.0
    assert oblicz_rabat(False, 1000, False) == 5.0

    # powyżej 1000
    assert oblicz_rabat(False, 1500, False) == 10.0

    # sumowanie rabatów
    assert oblicz_rabat(True, 600, True) == 12.5

    # maksymalny rabat 15%
    assert oblicz_rabat(True, 2000, True) == 15.0

    print("Wszystkie testy zaliczone!")


if __name__ == "__main__":
    testy()
    main()
