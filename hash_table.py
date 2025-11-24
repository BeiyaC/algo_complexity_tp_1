class HashTable:
    def __init__(self, initial_capacity=10, load_factor_threshold=0.75):
        """
        Initialise la table de hachage.

        Args:
            initial_capacity: Taille initiale du tableau (nombre de buckets)
            load_factor_threshold: Seuil de facteur de charge pour déclencher un redimensionnement
        """
        self.table = [[] for _ in range(initial_capacity)]

        self.size = 0

        self.capacity = initial_capacity

        self.load_factor_threshold = load_factor_threshold

        self.total_operations = 0
        self.resize_count = 0

    def _hash(self, key):
        """
        Fonction de hachage simple.
        Convertit la clé en entier et applique le modulo.

        Args:
            key: Clé à hacher

        Returns:
            Indice du bucket (entre 0 et capacity-1)
        """
        if isinstance(key, str):
            key = hash(key)

        return key % self.capacity

    def insert(self, key, value):
        """
        Insère une paire (clé, valeur) dans la table de hachage.
        Si la clé existe déjà, met à jour sa valeur.

        Args:
            key: Clé à insérer
            value: Valeur associée à la clé

        Returns:
            cost: Nombre d'opérations élémentaires effectuées
        """
        cost = 0

        # Calculer le hash
        index = self._hash(key)
        cost += 1

        # Accéder au bucket
        bucket = self.table[index]
        cost += 1

        # Parcourir le bucket pour vérifier si la clé existe
        for i, entry in enumerate(bucket):
            cost += 1
            if entry[0] == key:
                entry[1] = value
                cost += 1
                return cost

        # La clé n'existe pas, on l'ajoute
        bucket.append([key, value])
        cost += 1
        self.size += 1

        # Vérifier si un redimensionnement est nécessaire
        if self.get_load_factor() > self.load_factor_threshold:
            resize_cost = self._resize()
            cost += resize_cost

        return cost

    def _resize(self):
        """
        Redimensionne la table de hachage en doublant sa capacité.
        Tous les éléments existants sont re-hachés et réinsérés.

        Returns:
            cost: Nombre d'opérations effectuées pour le redimensionnement
        """
        cost = 0

        # Sauvegarder l'ancienne table
        old_table = self.table
        old_capacity = self.capacity

        # Créer la nouvelle table (capacité doublée)
        self.capacity = old_capacity * 2
        self.table = [[] for _ in range(self.capacity)]
        cost += self.capacity

        # Réinitialiser le compteur de size (on va réinsérer)
        self.size = 0

        # Incrémenter le compteur de redimensionnements
        self.resize_count += 1

        # Parcourir tous les buckets de l'ancienne table
        for bucket in old_table:
            cost += 1

            # Parcourir tous les éléments du bucket
            for entry in bucket:
                cost += 1
                key, value = entry[0], entry[1]

                # Re-hacher et insérer dans la nouvelle table
                new_index = self._hash(key)
                cost += 1

                new_bucket = self.table[new_index]
                cost += 1

                new_bucket.append([key, value])
                cost += 1

                self.size += 1

        return cost

    def get_load_factor(self):
        """Calcule et retourne le facteur de charge actuel."""
        return self.size / self.capacity if self.capacity > 0 else 0

    def __repr__(self):
        """Représentation lisible de la table pour le débogage."""
        return f"HashTable(size={self.size}, capacity={self.capacity}, load_factor={self.get_load_factor():.2f})"

######################## PARTIE DE TEST DANS LA CONSOLE ##############################
if __name__ == "__main__":
    from prenoms import generer_cles_prenoms

    ht = HashTable()
    print(ht)
    print(f"Table initiale : {ht.table}")

    # Test de la fonction de hachage avec des prénoms
    print("\n--- Tests de la fonction de hachage avec prénoms ---")
    print(f"Hash de 'Alice' (capacity=10) : {ht._hash('Alice')}")
    print(f"Hash de 'Bob' (capacity=10) : {ht._hash('Bob')}")
    print(f"Hash de 'Charlie' (capacity=10) : {ht._hash('Charlie')}")
    print(f"Hash de 'Alice_1' (capacity=10) : {ht._hash('Alice_1')}")
    print(f"Hash de 'Alice_2' (capacity=10) : {ht._hash('Alice_2')}")  # Différent de Alice_1 !

    # Test des insertions avec mesure des coûts
    print("\n--- Tests d'insertion avec prénoms ---")
    ht2 = HashTable(initial_capacity=4, load_factor_threshold=0.75)
    print(f"Nouvelle table : {ht2}")

    # Générons quelques clés de prénoms
    prenoms_test = generer_cles_prenoms(8)

    for prenom in prenoms_test:
        cost = ht2.insert(prenom, f"Email_{prenom}@example.com")
        print(f"Insertion de '{prenom:15}' : coût = {cost:3}, {ht2}")
        if cost > 10:  # Si le coût est élevé, c'est un redimensionnement
            print(f"  ⚠️  REDIMENSIONNEMENT détecté !")

    print(f"\nNombre total de redimensionnements : {ht2.resize_count}")
    print(f"Table finale : capacité = {ht2.capacity}, éléments = {ht2.size}")

    # Afficher le contenu de quelques buckets pour voir la distribution
    print("\n--- Contenu de quelques buckets ---")
    for i in range(min(5, ht2.capacity)):
        if ht2.table[i]:
            print(f"Bucket {i} : {ht2.table[i]}")
