"""
Script d'expérimentation pour analyser la complexité amortie
de l'insertion dans une table de hachage dynamique.
"""

import matplotlib.pyplot as plt
from hash_table import HashTable
from prenoms import generer_cles_prenoms


def experimenter_insertions(nombre_insertions=100000, initial_capacity=10, load_factor=0.75):
    """
    Effectue un grand nombre d'insertions et enregistre les coûts.

    Args:
        nombre_insertions: Nombre d'éléments à insérer
        initial_capacity: Capacité initiale de la table
        load_factor: Seuil de facteur de charge

    Returns:
        couts: Liste des coûts pour chaque insertion
        ht: La table de hachage finale
    """
    print(f"🚀 Début de l'expérimentation : {nombre_insertions} insertions")
    print(f"   Capacité initiale : {initial_capacity}")
    print(f"   Seuil de facteur de charge : {load_factor}")
    print()

    # Créer la table de hachage
    ht = HashTable(initial_capacity=initial_capacity, load_factor_threshold=load_factor)

    # Générer les clés (prénoms)
    print("📝 Génération des clés de prénoms...")
    cles = generer_cles_prenoms(nombre_insertions)
    print(f"   ✅ {len(cles)} clés générées")
    print(f"   Exemples : {cles[:5]}")
    print()

    # Liste pour stocker les coûts
    couts = []

    # Effectuer les insertions
    print("💾 Insertion en cours...")
    for i, cle in enumerate(cles):
        # Insérer et enregistrer le coût
        cout = ht.insert(cle, f"donnees_{cle}")
        couts.append(cout)

        # Afficher la progression tous les 10 000 éléments
        if (i + 1) % 10000 == 0:
            print(
                f"   Progression : {i + 1}/{nombre_insertions} insertions "
                f"(capacité actuelle : {ht.capacity}, redimensionnements : {ht.resize_count})"
            )

    print()
    print(f"✅ Expérimentation terminée !")
    print(f"   Nombre total d'insertions : {len(couts)}")
    print(f"   Nombre de redimensionnements : {ht.resize_count}")
    print(f"   Capacité finale : {ht.capacity}")
    print(f"   Facteur de charge final : {ht.get_load_factor():.2f}")
    print()

    return couts, ht


def calculer_statistiques(couts):
    """
    Calcule des statistiques sur les coûts d'insertion.

    Args:
        couts: Liste des coûts

    Returns:
        dict: Dictionnaire contenant les statistiques
    """
    total_operations = sum(couts)
    nombre_insertions = len(couts)
    cout_moyen = total_operations / nombre_insertions
    cout_max = max(couts)
    cout_min = min(couts)

    # Identifier les redimensionnements (coûts élevés)
    seuil_redim = 20  # Si coût > 20, c'est probablement un redimensionnement
    indices_redim = [i for i, cout in enumerate(couts) if cout > seuil_redim]
    couts_redim = [couts[i] for i in indices_redim]

    # Calculer le coût moyen des insertions normales
    couts_normaux = [c for c in couts if c <= seuil_redim]
    cout_moyen_normal = sum(couts_normaux) / len(couts_normaux) if couts_normaux else 0

    stats = {
        "total_operations": total_operations,
        "nombre_insertions": nombre_insertions,
        "cout_moyen": cout_moyen,
        "cout_max": cout_max,
        "cout_min": cout_min,
        "nombre_redimensionnements": len(indices_redim),
        "indices_redimensionnements": indices_redim,
        "couts_redimensionnements": couts_redim,
        "cout_moyen_normal": cout_moyen_normal,
    }

    return stats


def afficher_statistiques(stats):
    """
    Affiche les statistiques de manière lisible.
    """
    print("=" * 60)
    print("📊 STATISTIQUES DE L'EXPÉRIMENTATION")
    print("=" * 60)
    print(f"Nombre total d'insertions     : {stats['nombre_insertions']:,}")
    print(f"Nombre total d'opérations     : {stats['total_operations']:,}")
    print(f"Coût moyen par insertion      : {stats['cout_moyen']:.2f} opérations")
    print(f"Coût minimum                  : {stats['cout_min']}")
    print(f"Coût maximum                  : {stats['cout_max']}")
    print()
    print(f"Nombre de redimensionnements  : {stats['nombre_redimensionnements']}")
    print(f"Coût moyen insertion normale  : {stats['cout_moyen_normal']:.2f} opérations")
    print()

    if stats["indices_redimensionnements"]:
        print("🔥 Redimensionnements détectés aux insertions :")
        for i, (indice, cout) in enumerate(
            zip(stats["indices_redimensionnements"][:10], stats["couts_redimensionnements"][:10])
        ):
            print(f"   #{i+1}: Insertion n°{indice+1:,} → coût = {cout:,} opérations")
        if len(stats["indices_redimensionnements"]) > 10:
            print(f"   ... et {len(stats['indices_redimensionnements']) - 10} autres")
    print("=" * 60)
    print()


def visualiser_resultats(couts, stats, nombre_insertions):
    """
    Crée des graphiques pour visualiser les résultats.
    """
    print("📈 Création des graphiques...")

    # Créer une figure avec 3 sous-graphiques
    fig, axes = plt.subplots(3, 1, figsize=(14, 12))
    fig.suptitle(f"Analyse de la Complexité Amortie - {nombre_insertions:,} Insertions", fontsize=16, fontweight="bold")

    # ===== Graphique 1 : Tous les coûts =====
    ax1 = axes[0]
    ax1.plot(range(1, len(couts) + 1), couts, linewidth=0.5, color="steelblue", alpha=0.7)
    ax1.set_xlabel("Numéro de l'insertion", fontsize=11)
    ax1.set_ylabel("Coût (nombre d'opérations)", fontsize=11)
    ax1.set_title("Coût de chaque insertion", fontsize=13, fontweight="bold")
    ax1.grid(True, alpha=0.3)

    # Marquer les redimensionnements en rouge
    if stats["indices_redimensionnements"]:
        ax1.scatter(
            [i + 1 for i in stats["indices_redimensionnements"]],
            stats["couts_redimensionnements"],
            color="red",
            s=50,
            alpha=0.8,
            label=f'Redimensionnements (n={stats["nombre_redimensionnements"]})',
            zorder=5,
        )
        ax1.legend(loc="upper left", fontsize=10)

    # Ligne horizontale pour le coût moyen
    ax1.axhline(
        y=stats["cout_moyen"],
        color="green",
        linestyle="--",
        linewidth=2,
        alpha=0.7,
        label=f'Coût moyen = {stats["cout_moyen"]:.2f}',
    )
    ax1.legend(loc="upper left", fontsize=10)

    # ===== Graphique 2 : Zoom sur les premiers 10 000 =====
    ax2 = axes[1]
    zoom_size = min(10000, len(couts))
    ax2.plot(range(1, zoom_size + 1), couts[:zoom_size], linewidth=1, color="steelblue")
    ax2.set_xlabel("Numéro de l'insertion", fontsize=11)
    ax2.set_ylabel("Coût (nombre d'opérations)", fontsize=11)
    ax2.set_title(f"Zoom sur les {zoom_size:,} premières insertions", fontsize=13, fontweight="bold")
    ax2.grid(True, alpha=0.3)

    # Marquer les redimensionnements dans le zoom
    redim_zoom = [
        (i, c) for i, c in zip(stats["indices_redimensionnements"], stats["couts_redimensionnements"]) if i < zoom_size
    ]
    if redim_zoom:
        ax2.scatter([i + 1 for i, c in redim_zoom], [c for i, c in redim_zoom], color="red", s=80, alpha=0.8, zorder=5)

    # ===== Graphique 3 : Distribution des coûts (histogramme) =====
    ax3 = axes[2]
    # Séparer les coûts normaux des redimensionnements
    couts_normaux = [c for c in couts if c <= 20]

    ax3.hist(couts_normaux, bins=50, color="steelblue", alpha=0.7, edgecolor="black")
    ax3.set_xlabel("Coût (nombre d'opérations)", fontsize=11)
    ax3.set_ylabel("Fréquence", fontsize=11)
    ax3.set_title("Distribution des coûts (insertions normales uniquement)", fontsize=13, fontweight="bold")
    ax3.grid(True, alpha=0.3, axis="y")
    ax3.axvline(
        x=stats["cout_moyen_normal"],
        color="green",
        linestyle="--",
        linewidth=2,
        label=f'Moyenne = {stats["cout_moyen_normal"]:.2f}',
    )
    ax3.legend(fontsize=10)

    plt.tight_layout()

    # Sauvegarder le graphique
    filename = f"complexite_amortie_{nombre_insertions}.png"
    plt.savefig(filename, dpi=150, bbox_inches="tight")
    print(f"   ✅ Graphique sauvegardé : {filename}")

    plt.show()
    print()


def main():
    """
    Fonction principale qui orchestre l'expérimentation.
    """
    # Paramètres de l'expérimentation
    NOMBRE_INSERTIONS = 100000  # Vous pouvez changer ce nombre
    INITIAL_CAPACITY = 10
    LOAD_FACTOR = 0.75

    print()
    print("=" * 60)
    print("  EXPÉRIMENTATION : COMPLEXITÉ AMORTIE")
    print("  Table de Hachage Dynamique avec Prénoms")
    print("=" * 60)
    print()

    # Étape 1 : Expérimentation
    couts, ht = experimenter_insertions(
        nombre_insertions=NOMBRE_INSERTIONS, initial_capacity=INITIAL_CAPACITY, load_factor=LOAD_FACTOR
    )

    # Étape 2 : Calcul des statistiques
    stats = calculer_statistiques(couts)

    # Étape 3 : Affichage des statistiques
    afficher_statistiques(stats)

    # Étape 4 : Visualisation
    visualiser_resultats(couts, stats, NOMBRE_INSERTIONS)

    print("🎉 Expérimentation terminée avec succès !")


if __name__ == "__main__":
    main()
