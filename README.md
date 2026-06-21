# Génération d'images — Kie AI

Petit script Python (zéro dépendance, stdlib uniquement) pour générer des images
via l'[API Kie AI](https://kie.ai). Il crée une tâche, attend la fin de la
génération (polling), puis télécharge le résultat.

## Configuration

1. Copier le modèle d'environnement et renseigner ta clé :

   ```bash
   cp .env.example .env
   # puis éditer .env et coller ta clé KIE_API_KEY
   ```

   > 🔐 Le fichier `.env` est ignoré par git : ta clé n'est jamais committée.

## Utilisation

```bash
# Génération simple
python3 generate_image.py "un renard roux dans une forêt enneigée, photo réaliste"

# Avec options
python3 generate_image.py "logo minimaliste, lettre Y" --aspect-ratio 1:1 --resolution 2K

# Image-to-image (une ou plusieurs images d'entrée)
python3 generate_image.py "transforme en style aquarelle" \
    --image-input https://exemple.com/photo.jpg
```

### Options

| Option            | Défaut          | Description                                   |
|-------------------|-----------------|-----------------------------------------------|
| `prompt`          | *(requis)*      | Description de l'image                         |
| `--model`         | `nano-banana-2` | Modèle Kie AI ([market](https://kie.ai/market))|
| `--aspect-ratio`  | `1:1`           | `1:1`, `16:9`, `9:16`, `4:3`, `2:3`…           |
| `--resolution`    | `1K`            | `1K`, `2K`, `4K`                               |
| `--output-format` | `png`           | `png` ou `jpg`                                 |
| `--image-input`   | —               | URL d'image d'entrée (répétable)              |
| `--out`           | `images`        | Dossier de sortie                             |

Les images sont enregistrées dans `images/` (ignoré par git).

## Fonctionnement de l'API

- **Création** : `POST https://api.kie.ai/api/v1/jobs/createTask`
- **Suivi** : `GET https://api.kie.ai/api/v1/jobs/recordInfo?taskId=...`
- États possibles : `waiting`, `queuing`, `generating`, `success`, `fail`.
