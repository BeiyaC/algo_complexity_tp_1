# Rapport d'Analyse - Complexité Amortie de la Table de Hachage

## Installation

Pour pouvoir run le code il faudra utiliser UV qui est un package manager que j'apprécie bien. 

- uv sync
- uv run python3 hash_table.py      Pour la première partie
- uv run python3 experimentation.py         Pour la seconde de l'expérimentation sur 100 000 elements

## 1. Observation du graphique

Le graphique montre clairement deux types de comportements très différents. La grande majorité des insertions coûtent entre 3 et 5 opérations, ce qui se traduit par une ligne bleue quasi-horizontale près de zéro. Par contre, on observe des pics spectaculaires qui montent jusqu'à 491 527 opérations pour le dernier.

Ces pics correspondent aux redimensionnements et suivent une progression géométrique : le premier apparaît à l'insertion n°8 avec un coût de 66 opérations, puis à n°16 (128 op.), n°31 (247 op.), etc. L'écart entre chaque pic double systématiquement, ce qui explique pourquoi ils deviennent de plus en plus espacés et de plus en plus hauts.

Entre les pics, les périodes de faible coût dominent largement. Sur 100 000 insertions, 99 986 sont normales et seulement 14 sont coûteuses. L'histogramme confirme cette distribution : environ 60% des insertions coûtent exactement 3 opérations (bucket vide), 31% en coûtent 4 (une collision), et le reste entre 5 et 8 opérations.

## 2. Complexité pire cas

Le pire cas survient lors d'un redimensionnement. À ce moment-là, il faut créer un nouveau tableau de taille doublée, puis parcourir tous les éléments de l'ancien tableau pour les ré-hacher et les réinsérer dans le nouveau. Si on a N éléments, chaque élément nécessite environ 5 opérations (accès à l'ancien bucket, calcul du hash, accès au nouveau bucket, insertion), plus la création du nouveau tableau.

Le dernier redimensionnement dans mon expérience illustre bien ce coût : avec environ 61 000 éléments à réinsérer, le coût total atteint près de 500 000 opérations. C'est clairement un coût linéaire O(N) proportionnel au nombre d'éléments déjà présents.

C'est pour ça qu'une seule insertion peut théoriquement coûter très cher : si elle déclenche un redimensionnement, elle "paie" pour tout le travail de réorganisation de la structure.

## 3. Complexité amortie

Malgré ces pics énormes, la complexité amortie reste O(1) parce que les redimensionnements sont exponentiellement espacés. Avec 100 000 insertions, il n'y en a eu que 14. Le coût moyen par insertion est de 13,37 opérations, ce qui reste constant même si on augmente significativement le nombre d'insertions.

L'intuition avec la méthode des crédits : chaque insertion normale "met de côté" quelques opérations supplémentaires. Quand un redimensionnement arrive, toutes ces insertions normales précédentes ont accumulé assez de crédits pour payer le coût élevé. Par exemple, entre le redimensionnement de 20 480 à 40 960 éléments, on fait environ 20 000 insertions normales à 3-4 opérations chacune. Le prochain redimensionnement coûtera certes 120 000 opérations, mais réparti sur ces 20 000 insertions, ça n'ajoute que 6 opérations par insertion en moyenne.

Le fait de doubler la capacité à chaque fois est crucial : ça garantit que le nombre de redimensionnements croît en log₂(N), ce qui reste négligeable face aux N insertions normales.

## 4. Impact des paramètres

Le seuil de facteur de charge influence directement la fréquence des redimensionnements. Avec un seuil de 0.5 au lieu de 0.75, on redimensionnerait plus souvent (donc plus de pics), mais les insertions normales seraient légèrement plus rapides car il y aurait moins de collisions. À l'inverse, un seuil de 0.9 réduirait le nombre de redimensionnements mais augmenterait les collisions, rendant les insertions normales plus coûteuses.

Pour le facteur de redimensionnement, tripler au lieu de doubler réduirait encore le nombre de redimensionnements (passage en log₃(N)), mais chaque redimensionnement allouerait plus de mémoire inutilisée. Le doublement semble être un bon compromis entre performance et utilisation mémoire, ce qui explique pourquoi c'est le standard dans la plupart des implémentations (Python, Java, etc.).

## 5. Réflexion sur l'IA

L'IA m'a beaucoup aidé pour structurer le code initial de la HashTable et pour générer la liste de prénoms. Par contre, j'ai dû corriger l'instrumentation des coûts moi-même parce que la première version ne comptait pas correctement les opérations lors des parcours de buckets.

Pour les graphiques, c'est l'IA qui m'a généré le fichier complet. 