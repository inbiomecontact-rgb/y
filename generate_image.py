#!/usr/bin/env python3
"""Génération d'images via l'API Kie AI (https://kie.ai).

Crée une tâche de génération, attend la fin (polling), puis télécharge
le ou les fichiers produits.

La clé API est lue depuis la variable d'environnement KIE_API_KEY
(chargée automatiquement depuis un fichier .env s'il existe).

Exemples :
    python3 generate_image.py "un renard roux dans une forêt enneigée, photo"
    python3 generate_image.py "logo minimaliste, lettre Y" --aspect-ratio 1:1 --resolution 2K
    python3 generate_image.py "chat astronaute" --model nano-banana-2 --out images/
"""

import argparse
import json
import os
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path

API_BASE = "https://api.kie.ai/api/v1"
CREATE_URL = f"{API_BASE}/jobs/createTask"
RECORD_URL = f"{API_BASE}/jobs/recordInfo"


def load_dotenv(path=".env"):
    """Charge un fichier .env minimal dans os.environ (sans écraser l'existant)."""
    p = Path(path)
    if not p.exists():
        return
    for line in p.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, _, value = line.partition("=")
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def get_api_key():
    key = os.environ.get("KIE_API_KEY")
    if not key:
        sys.exit(
            "Erreur : clé API absente.\n"
            "Renseigne KIE_API_KEY dans un fichier .env (voir .env.example) "
            "ou exporte la variable d'environnement."
        )
    return key


def _request(method, url, api_key, payload=None):
    data = json.dumps(payload).encode("utf-8") if payload is not None else None
    req = urllib.request.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {api_key}")
    req.add_header("Content-Type", "application/json")
    try:
        with urllib.request.urlopen(req, timeout=60) as resp:
            body = json.loads(resp.read().decode("utf-8"))
    except urllib.error.HTTPError as e:
        detail = e.read().decode("utf-8", "replace")
        sys.exit(f"Erreur HTTP {e.code} sur {url} :\n{detail}")
    except urllib.error.URLError as e:
        sys.exit(f"Erreur réseau sur {url} : {e.reason}")
    return body


def check_credit(api_key):
    body = _request("GET", f"{API_BASE}/chat/credit", api_key)
    return body.get("data")


def create_task(api_key, model, prompt, aspect_ratio, resolution, output_format, image_inputs):
    inp = {
        "prompt": prompt,
        "aspect_ratio": aspect_ratio,
        "resolution": resolution,
        "output_format": output_format,
    }
    if image_inputs:
        inp["image_input"] = image_inputs
    payload = {"model": model, "input": inp}
    body = _request("POST", CREATE_URL, api_key, payload)
    if body.get("code") != 200:
        sys.exit(f"Création de la tâche échouée : {body.get('msg')} ({body})")
    task_id = body["data"]["taskId"]
    return task_id


def poll_task(api_key, task_id, interval=4, timeout=600):
    """Attend la fin de la tâche et renvoie la liste des URLs résultantes."""
    deadline = time.time() + timeout
    last_state = None
    while time.time() < deadline:
        body = _request("GET", f"{RECORD_URL}?taskId={task_id}", api_key)
        data = body.get("data") or {}
        state = data.get("state")
        if state != last_state:
            print(f"  état : {state}", flush=True)
            last_state = state
        if state == "success":
            result = json.loads(data.get("resultJson") or "{}")
            return result.get("resultUrls", [])
        if state == "fail":
            sys.exit(f"Génération échouée : {data.get('failMsg')} (code {data.get('failCode')})")
        time.sleep(interval)
    sys.exit("Délai dépassé : la tâche n'a pas abouti à temps.")


def download(urls, out_dir):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    saved = []
    for i, url in enumerate(urls, 1):
        ext = url.split("?")[0].rsplit(".", 1)[-1]
        if len(ext) > 5 or "/" in ext:
            ext = "png"
        name = out / f"kie_{int(time.time())}_{i}.{ext}"
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req, timeout=120) as resp, open(name, "wb") as f:
                f.write(resp.read())
            saved.append(str(name))
            print(f"  téléchargé : {name}")
        except Exception as e:  # noqa: BLE001
            print(f"  échec du téléchargement de {url} : {e}", file=sys.stderr)
    return saved


def main():
    parser = argparse.ArgumentParser(description="Génération d'images via l'API Kie AI.")
    parser.add_argument("prompt", help="Description textuelle de l'image à générer.")
    parser.add_argument("--model", default="nano-banana-2", help="Modèle Kie AI (défaut : nano-banana-2).")
    parser.add_argument("--aspect-ratio", default="1:1", help="Ratio : 1:1, 16:9, 9:16, 4:3, 2:3… (défaut : 1:1).")
    parser.add_argument("--resolution", default="1K", choices=["1K", "2K", "4K"], help="Résolution (défaut : 1K).")
    parser.add_argument("--output-format", default="png", choices=["png", "jpg"], help="Format (défaut : png).")
    parser.add_argument("--image-input", action="append", default=[], metavar="URL",
                        help="URL d'image d'entrée (image-to-image). Répétable.")
    parser.add_argument("--out", default="images", help="Dossier de sortie (défaut : images/).")
    args = parser.parse_args()

    load_dotenv()
    api_key = get_api_key()

    credit = check_credit(api_key)
    print(f"Crédits disponibles : {credit}")

    print(f"Création de la tâche ({args.model})…")
    task_id = create_task(
        api_key, args.model, args.prompt, args.aspect_ratio,
        args.resolution, args.output_format, args.image_input,
    )
    print(f"Tâche créée : {task_id}")

    print("Attente de la génération…")
    urls = poll_task(api_key, task_id)
    if not urls:
        sys.exit("Aucune image renvoyée.")

    print(f"{len(urls)} image(s) générée(s). Téléchargement…")
    saved = download(urls, args.out)
    print("\nTerminé :")
    for s in saved:
        print(f"  {s}")


if __name__ == "__main__":
    main()
