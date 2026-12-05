# Mac Terminal Multitool

## Télécharger la version prête à utiliser

**[Télécharger Mac Terminal Multitool (.zip)](https://github.com/Allen-Jacob/mac-terminal-multitool/releases/latest/download/Mac-Terminal-Multitool-macOS.zip)** · [Notes de version](https://github.com/Allen-Jacob/mac-terminal-multitool/releases/tag/v0.1.0)

Décompresse le ZIP, garde le dossier complet puis double-clique sur `Lancer.command`. Python 3.9 ou plus est requis. Si le fichier ne se lance pas depuis le Finder, ouvre Terminal dans le dossier et lance `sh Lancer.command`.

Le fichier `SHA256SUMS.txt` de la release permet de vérifier le téléchargement avec `shasum -a 256 -c SHA256SUMS.txt`. Les archives « Source code » de GitHub restent disponibles pour le développement.

[View project on my website →](https://jacoballen.ca/en/projects/multitool/)

<a href="https://jacoballen.ca/en/projects/multitool/"><img src="https://jacoballen.ca/assets/projects/multitool/terminal.png" alt="Multitool terminal menu on macOS: tools, projects and preview servers." width="900"></a>

*Screenshot of a customized menu; shortcuts can be configured.*

[![Télécharger pour macOS](https://img.shields.io/badge/T%C3%A9l%C3%A9charger-pour_macOS-2ea44f?style=for-the-badge&logo=apple)](https://github.com/Allen-Jacob/mac-terminal-multitool/releases/latest/download/Mac-Terminal-Multitool-macOS.zip)

Un petit lanceur personnalisable pour le terminal macOS. Python 3.9 ou plus, sans bibliothèque supplémentaire.

Au premier lancement, le menu contient seulement :

```text
Mac Terminal Multitool

1. Ouvrir Documents   Ouvrir mon dossier Documents dans le Finder
2. Personnaliser      Ajouter, retirer ou réordonner mes raccourcis
```

![Aperçu du menu Mac Terminal Multitool](docs/menu-preview.png)

*Aperçu généré à partir du rendu du menu, avec la configuration publique.*

Le grand logo vert apparaît si le terminal est assez grand. Aucun outil personnel n’est préconfiguré ou installé.

## Télécharger et lancer

1. Clique sur **[Télécharger le ZIP](https://github.com/Allen-Jacob/mac-terminal-multitool/releases/latest/download/Mac-Terminal-Multitool-macOS.zip)**.
2. Décompresse le fichier et garde le dossier complet.
3. Double-clique sur **Lancer.command** : le menu s’ouvre dans Terminal.
4. Choisis **Personnaliser** pour ajouter tes raccourcis.

Python 3.9 ou plus est requis. S’il manque, installe-le depuis le [site officiel de Python](https://www.python.org/downloads/macos/), puis relance le fichier. Aucun compte GitHub ni Git n’est nécessaire pour cette méthode.

Si le Finder indique que le fichier n’est pas exécutable, ouvre Terminal dans le dossier téléchargé et lance `sh Lancer.command`.

## Installation avec Git (facultative)

```sh
git clone https://github.com/Allen-Jacob/mac-terminal-multitool.git
cd mac-terminal-multitool
python3 multitool
```

Pour installer la commande :

```sh
chmod +x multitool install.sh
./install.sh
export PATH="$HOME/.local/bin:$PATH"
multitool
```

Ajoute la ligne `export PATH=…` dans `~/.zshrc` pour la conserver. Le programme utilise un lien vers ce dossier ; garde-le à son emplacement. L’installation refuse de remplacer un fichier existant. Si une autre version est prioritaire, vérifie `which -a multitool` et lance `~/.local/bin/multitool`.

## Personnaliser

1. Choisis **Personnaliser**.
2. Au premier accès, Multitool copie `config.example.json` vers `~/.config/multitool/config.json` et ouvre ce fichier dans l’éditeur de texte par défaut.
3. Modifie le nom, le chemin ou la commande d’un exemple.
4. Remplace `"enabled": false` par `"enabled": true` pour l’afficher.
5. Enregistre et appuie sur Entrée dans le terminal pour recharger le menu.

Les exemples sont désactivés : ils n’apparaissent pas dans le menu et ne lancent rien. Ils montrent comment ouvrir un dossier, lancer un script Python, ouvrir un site et prévisualiser un projet Hugo.

Tu peux ajouter des objets dans `tools`, les réordonner ou les supprimer. Les outils actifs apparaissent dans leur ordre après Documents. Les serveurs actifs viennent ensuite. **Personnaliser** reste toujours à la fin.

### Exemple d’outil

```json
{
  "enabled": true,
  "name": "Mon script",
  "description": "Lancer mon programme",
  "command": ["python3", "app.py"],
  "cwd": "~/GitHub/mon-outil"
}
```

Chaque argument de commande occupe une case distincte. Un chemin avec des espaces reste dans une seule case. `cwd` est le dossier de travail, facultatif. `~` désigne le dossier personnel de la personne qui utilise le programme. Les commandes ne sont pas interprétées par un shell : pour enchaîner plusieurs actions, écris un script puis lance-le avec `["/bin/sh", "mon-script.sh"]`.

Le JSON n’accepte ni commentaires ni virgule après le dernier élément.

### Autres réglages

| Clé | Rôle | Valeur initiale |
| --- | --- | --- |
| `show_documents` | Afficher Ouvrir Documents | `true` |
| `show_projects` | Afficher le navigateur de projets | `false` |
| `show_applications` | Afficher les applications macOS | `false` |
| `projects_dir` | Dossier contenant les projets | `~/GitHub` |
| `tools` | Raccourcis vers des commandes | Exemples désactivés |
| `previews` | Serveurs de test | Exemple désactivé |

Pour un serveur, la clé dans `previews` correspond au nom exact du dossier sous `projects_dir`. `command` démarre le serveur dans ce dossier. `port` doit correspondre au port de la commande ; `health_path` indique la page à vérifier ; `marker` est un texte distinctif présent dans sa réponse HTTP.

Multitool attend la réponse avant d’ouvrir le navigateur. Un serveur déjà reconnu est réutilisé. Un autre service sur le port provoque une erreur. **Ctrl+C** arrête uniquement le groupe de processus lancé par Multitool. Un serveur déjà actif reste actif. Installe les dépendances de ton projet séparément.

Les sites Hugo peuvent être détectés dans le navigateur de projets. Le démarrage automatique reconnaît une page HTML ; pour réutiliser une instance existante, configure un `marker` propre au site.

## Navigation

- **↑ ↓**, puis **Entrée** : choisir et ouvrir.
- **Numéro**, puis **Entrée** : accès direct.
- **/** : rechercher dans les noms et descriptions, sans tenir compte des accents.
- **Échap** : effacer la recherche, puis revenir.
- **Q** : revenir ou quitter.

## Demander à une IA de le personnaliser

Le guide [LLM_GUIDE.md](LLM_GUIDE.md) décrit le format, les étapes de modification et les vérifications. [AGENTS.md](AGENTS.md) indique aux agents de commencer par ce guide.

Exemple de demande :

> Lis AGENTS.md et LLM_GUIDE.md. Personnalise ma configuration Multitool pour ajouter mon script Python et mon dossier de travail. Vérifie les chemins sur ma machine et garde les autres raccourcis. Valide le fichier avec --check.

## Vérifier et mettre à jour

```sh
python3 multitool --config config.example.json --check
python3 -m unittest discover -s tests -v
git pull --ff-only
```

Pour tester une configuration distincte sans toucher à celle installée :

```sh
cp config.example.json config.local.json
python3 multitool --config config.local.json
```

La variable `MULTITOOL_CONFIG` permet aussi de choisir le fichier. `--config` est prioritaire. Les configurations personnelles restent en dehors du dépôt ou dans `config.local.json`, ignoré par Git.
