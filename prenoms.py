# Liste de prénoms français pour nos tests
PRENOMS_FRANCAIS = [
    # Prénoms masculins
    "Lucas",
    "Nathan",
    "Léo",
    "Gabriel",
    "Raphaël",
    "Arthur",
    "Louis",
    "Jules",
    "Hugo",
    "Noah",
    "Ethan",
    "Maël",
    "Tom",
    "Théo",
    "Antoine",
    "Paul",
    "Adam",
    "Maxime",
    "Pierre",
    "Alexandre",
    "Thomas",
    "Nicolas",
    "Victor",
    "Romain",
    "Baptiste",
    "Julien",
    "Benjamin",
    "Samuel",
    "Mathis",
    "Clément",
    "Léon",
    "Gabin",
    # Prénoms féminins
    "Emma",
    "Léa",
    "Chloé",
    "Manon",
    "Inès",
    "Jade",
    "Louise",
    "Camille",
    "Sarah",
    "Lola",
    "Zoé",
    "Alice",
    "Lilou",
    "Eva",
    "Juliette",
    "Rose",
    "Anna",
    "Lina",
    "Clara",
    "Marie",
    "Lucie",
    "Sofia",
    "Charlotte",
    "Mathilde",
    "Nina",
    "Océane",
    "Margaux",
    "Julie",
    "Laura",
    "Anaïs",
    "Elise",
    "Célia",
    # Prénoms mixtes/anciens
    "Camille",
    "Eden",
    "Charlie",
    "Alex",
    "Morgan",
    "Sacha",
    "Lou",
    "Ange",
    "Henri",
    "Félix",
    "Oscar",
    "Martin",
    "Jean",
    "François",
    "Michel",
    "Jacques",
    "Sophie",
    "Isabelle",
    "Catherine",
    "Martine",
    "Nathalie",
    "Brigitte",
    "Sylvie",
    "Monique",
]


def generer_cles_prenoms(nombre_cles):
    """
    Génère un nombre donné de clés basées sur des prénoms.

    Args:
        nombre_cles: Nombre de clés uniques à générer

    Returns:
        Liste de clés sous forme "Prénom_N"
    """
    cles = []
    index = 1

    while len(cles) < nombre_cles:
        for prenom in PRENOMS_FRANCAIS:
            if len(cles) >= nombre_cles:
                break
            cles.append(f"{prenom}_{index}")
        index += 1

    return cles


if __name__ == "__main__":
    # Test rapide
    print(f"Nombre de prénoms de base : {len(PRENOMS_FRANCAIS)}")
    print(f"Exemples de prénoms : {PRENOMS_FRANCAIS[:10]}")

    # Générer 20 clés pour voir
    print("\n--- Génération de 20 clés ---")
    cles = generer_cles_prenoms(20)
    for i, cle in enumerate(cles, 1):
        print(f"{i}. {cle}")

    # Générer beaucoup de clés
    print("\n--- Génération massive ---")
    cles_massives = generer_cles_prenoms(10000)
    print(f"Nombre de clés générées : {len(cles_massives)}")
    print(f"Premières clés : {cles_massives[:5]}")
    print(f"Dernières clés : {cles_massives[-5:]}")
