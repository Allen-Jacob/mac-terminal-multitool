# Personnaliser Mac Terminal Multitool avec un LLM

## Objectif

Transformer une demande comme « ajoute mon script et ouvre mon dossier de cours » en raccourcis directs. Modifier la configuration suffit généralement. Le menu public reste minimal ; les réglages personnels appartiennent à la configuration locale.

Le lancement le plus simple après téléchargement du ZIP est un double-clic sur `Lancer.command`. Ce lanceur transmet aussi les arguments : `sh Lancer.command --config config.local.json`.

## Choisir le bon fichier

Ordre de priorité réel :

1. Argument `--config CHEMIN` du lancement.
2. Variable d’environnement `MULTITOOL_CONFIG`.
3. `~/.config/multitool/config.json`.

Le chemin relatif donné avec `--config` est relatif au dossier courant. `~` est développé dans ces chemins. `config.example.json` sert de modèle au premier accès à Personnaliser ; modifier cet exemple ne change pas une configuration déjà créée.

Pour travailler sans toucher à la configuration installée, copier l’exemple dans `config.local.json`, puis utiliser `--config config.local.json`.

## Procédure

1. Lire la configuration cible si elle existe. Sinon, partir du fichier exemple. Lire la demande et repérer les outils, chemins et arguments nécessaires.
2. Vérifier les chemins et programmes avec des lectures de fichiers et `command -v`. Ne pas inventer le dossier d’un projet ou sa commande de démarrage. Demander uniquement ce qui manque après ces vérifications.
3. Sauvegarder le fichier existant à côté, avec une extension `.bak`, avant modification. Préserver toutes les entrées non concernées.
4. Ajouter ou modifier les objets JSON décrits ci-dessous. Utiliser des noms courts et des descriptions qui expliquent l’action. Désactiver un raccourci avec `enabled: false` si l’utilisateur souhaite le masquer.
5. Enregistrer du JSON UTF-8 valide, puis lancer `python3 multitool --config CHEMIN --check`. Cette commande valide la structure sans lancer les raccourcis et sans ouvrir le menu.
6. Expliquer les changements et comment lancer Multitool avec ce fichier. Si Personnaliser est ouvert, demander de sauvegarder puis d’appuyer sur Entrée ; sinon relancer le programme.

Ne pas installer de dépendances ni démarrer un service uniquement pour valider la configuration. Si l’utilisateur demande un test réel du raccourci, vérifier le comportement pertinent et arrêter seulement les processus lancés pour ce test.

## Format complet

```json
{
  "projects_dir": "~/GitHub",
  "show_documents": true,
  "show_projects": false,
  "show_applications": false,
  "tools": [
    {
      "enabled": true,
      "name": "Mon script",
      "description": "Lancer mon utilitaire",
      "command": ["python3", "app.py", "--mode", "local"],
      "cwd": "~/GitHub/mon-outil"
    }
  ],
  "previews": {
    "mon-site": {
      "enabled": false,
      "name": "Mon site · serveur test",
      "command": ["hugo", "server", "--bind", "127.0.0.1", "--port", "1313", "--renderToMemory"],
      "port": 1313,
      "health_path": "/",
      "marker": "Le titre unique de mon site"
    }
  }
}
```

### Raccourcis `tools`

- `name` : texte affiché, obligatoire.
- `description` : texte explicatif, facultatif.
- `command` : liste non vide de chaînes non vides, obligatoire. Le premier élément est un exécutable accessible dans PATH ou un chemin exécutable.
- `cwd` : dossier de travail, facultatif. Les arguments relatifs, comme `app.py`, sont résolus depuis ce dossier.
- `enabled` : booléen, facultatif ; vaut `true` si absent. Les exemples fournis utilisent explicitement `false`.

Les entrées désactivées doivent quand même avoir une structure valide. Le champ historique `group` est accepté, mais ne crée pas de sous-menu dans cette version.

### Serveurs `previews`

- La clé, par exemple `mon-site`, doit correspondre au nom du dossier sous `projects_dir`. Ce n’est pas un chemin absolu.
- `command` : même format que pour un outil ; exécutée dans le dossier du projet.
- `port` : entier entre 1024 et 65535. Modifier aussi le port dans la commande si nécessaire.
- `marker` : texte non vide présent dans les premiers 262144 octets de la réponse HTTP, avec la même casse. Choisir un texte propre au projet ; ne pas utiliser simplement `<html` pour reconnaître un serveur existant.
- `health_path` : chemin HTTP commençant par `/`, facultatif ; vaut `/`.
- `name` et `enabled` : facultatifs. Le nom par défaut est le nom du dossier suivi de « serveur test ».

L’adresse vérifiée est `http://127.0.0.1:PORT/`. Configurer le serveur pour écouter sur `127.0.0.1`. Le programme attend au maximum deux minutes. Ctrl+C arrête le groupe de processus qu’il a lancé ; une instance reconnue et réutilisée n’est pas arrêtée.

### Options de menu

`show_documents` vaut `true` par défaut. `show_projects` et `show_applications` valent `false`. **Personnaliser** est toujours présent. L’ordre est Documents, outils actifs, projets/applications si activés, serveurs actifs, Personnaliser. Pour mettre un dossier à une position précise parmi les outils, le définir comme un outil avec `/usr/bin/open`.

## Traduire les demandes fréquentes

| Demande | Configuration |
| --- | --- |
| Ouvrir un dossier | `command: ["/usr/bin/open", "~/Documents/Mon dossier"]` |
| Ouvrir une application | `command: ["/usr/bin/open", "-a", "Nom de l’application"]` |
| Ouvrir une URL | `command: ["/usr/bin/open", "https://example.com"]` |
| Lancer un script Python | `command: ["python3", "app.py"]` et `cwd` |
| Lancer un script shell | `command: ["/bin/sh", "mon-script.sh"]` et `cwd` |
| Masquer temporairement | `enabled: false` |
| Réordonner les outils | Réordonner la liste `tools` |
| Afficher les projets | `show_projects: true` et `projects_dir` |

## Pièges

- Ne pas écrire `"python3 app.py"` dans une seule case : il faut `["python3", "app.py"]`.
- Ne pas ajouter de guillemets shell à l’intérieur d’un chemin avec espaces.
- `~` est développé dans chaque argument ; les variables `$VAR`, les jokers `*`, les pipes, `&&` et les redirections ne sont pas interprétés.
- Le JSON n’accepte ni commentaire ni virgule finale.
- Utiliser le Python d’un environnement virtuel avec son chemin explicite si le projet en dépend.
- `--check` valide la structure ; il ne garantit pas que la commande existe ou que le serveur fonctionne.
- Ne pas commiter la configuration personnelle dans un dépôt public. `config.local.json`, `.env` et `.env.*` sont ignorés.

## Si le code doit changer

N’intervenir sur le Python que si le format actuel ne permet pas le comportement demandé. `home_entries` construit l’accueil ; `load_config` valide le JSON ; `project_actions` gère les projets ; `preview` gère les serveurs ; `menu` dessine le terminal.

Après modification du code :

```sh
python3 multitool --config config.example.json --check
python3 -m unittest discover -s tests -v
sh -n install.sh
```

Conserver des tests qui vérifient le comportement demandé. Le menu initial doit garder exactement Documents et Personnaliser, même si le modèle contient des exemples désactivés.
