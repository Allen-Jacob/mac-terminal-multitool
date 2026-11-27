# Instructions pour les agents

Pour personnaliser Multitool, lire [LLM_GUIDE.md](LLM_GUIDE.md) avant de modifier les fichiers.

- Une demande d’ajout de raccourcis se traite par la configuration JSON, sans modifier le Python.
- Conserver le menu public initial à deux entrées : Ouvrir Documents et Personnaliser. Les exemples livrés sont désactivés.
- Préserver les raccourcis existants de l’utilisateur et sauvegarder sa configuration avant de la modifier.
- Ne pas commiter les chemins personnels, secrets ou configurations locales.
- Vérifier une configuration avec `python3 multitool --config CHEMIN --check`.
- Après modification du Python, lancer `python3 -m unittest discover -s tests -v`.
- Ne pas exécuter les programmes de l’utilisateur pour simplement vérifier le JSON.
