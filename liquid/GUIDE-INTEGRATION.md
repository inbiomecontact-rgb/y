# Bümeur — Refonte copywriting accueil + page produit

Chaque fichier `.liquid` = une section **Custom Liquid** dans l'éditeur de thème
(Dawn). Ouvrir le fichier, copier tout le contenu, le coller dans une section
"Liquid personnalisé". Le CSS est inclus dans chaque bloc, rien d'autre à faire.
Les prix et liens sont récupérés automatiquement depuis le produit `bumeur-gummies`.

---

## Page d'accueil — ordre des sections

| # | Fichier | Remplace quoi |
|---|---------|---------------|
| 1 | `accueil/01-barre-annonce.liquid` | La barre "-52%" actuelle (en-tête) |
| 2 | `accueil/02-hero.liquid` | Hero "Votre enfant, enfin plus calme & concentré." |
| 3 | `accueil/03-bandeau-benefices.liquid` | *(nouveau — bandeau défilant style Grüns)* |
| 4 | `accueil/04-pourquoi.liquid` | "On a rendu le calme et la concentration…" |
| 5 | `accueil/05-produit.liquid` | "Le gummy tout-en-un" |
| 6 | `accueil/06-comment-ca-marche.liquid` | *(nouveau)* |
| 7 | `accueil/07-avis.liquid` | Le gros bloc "Avis de parents vérifiés" |
| 8 | `accueil/08-faq.liquid` | "Une dernière question ?" |
| 9 | `accueil/09-garantie-cta.liquid` | *(nouveau — dernier CTA avant footer)* |
| 10 | `accueil/10-footer-legal.liquid` | Le bloc mentions légales pré-footer |

### À SUPPRIMER sur l'accueil
- **La 2e bannière "-52%"** sous le hero (doublon de la barre d'annonce).
- **Le gros bloc d'avis de 18 avis** (le même que la page produit) → remplacé par
  la version courte de 6 avis. Les 18 avis complets restent sur la page produit.

---

## Page produit — ordre des sections

| # | Fichier | Remplace quoi |
|---|---------|---------------|
| 1 | `produit/01-bandeau-cadeaux.liquid` | La bannière "-52%" au-dessus du produit |
| 2 | *(boîte d'achat Dawn — textes ci-dessous)* | — |
| 3 | `produit/02-offre-abonnement.liquid` | *(nouveau — explique l'abonnement)* |
| 4 | `produit/03-constat.liquid` | "Le quotidien met les nerfs…" (stats vides) |
| 5 | `produit/04-actifs.liquid` | "Un soutien tout en douceur" (4 actifs) |
| 6 | `produit/05-timeline.liquid` | "Si votre enfant est sage à l'école…" |
| 7 | `produit/06-comparatif.liquid` | "Bümeur vs. les autres" |
| 8 | `produit/07-temoignages.liquid` | "Recommandé par les parents" |
| 9 | `produit/08-avis.liquid` | LES DEUX sections d'avis actuelles |
| 10 | `produit/09-faq.liquid` | "Une dernière question ?" |
| 11 | `produit/10-garantie-cta.liquid` | *(nouveau — CTA final sur fond navy)* |
| 12 | `accueil/10-footer-legal.liquid` | Mentions légales (même fichier que l'accueil) |

### À SUPPRIMER sur la page produit
- **La bannière "-52%"** au-dessus de la galerie (doublon) → remplacée par le
  bandeau cadeaux, qui rassure les visiteurs venant du mini-jeu.
- **Une des deux sections d'avis** : "Rejoignez 100 000+ familles" ET "Avis de
  parents vérifiés" font doublon. Les deux sont remplacées par `08-avis.liquid`.
- **Les statistiques vides** ("__ % de parents…") de la section constat : des
  pourcentages non sourcés font cheap et risqué légalement. La nouvelle section
  fonctionne sans chiffres inventés.

---

## Boîte d'achat (section "main product" de Dawn) — textes à coller

**Titre du produit** (dans l'admin produit, ou le champ titre du thème) :
> Gummies Concentration & Humeur Positive · Dès 4 ans

**Texte sous le titre :**
> Safran, passiflore, GABA et vitamine D2, au bon goût de fruits rouges.
> 2 gummies par jour pour aider votre enfant à rester concentré à l'école
> et à aborder ses journées de bonne humeur.

**Liste de bénéfices (puces ✓) :**
- Aide à la concentration, en classe comme aux devoirs
- Contribue à une humeur positive et à des soirées plus calmes
- Sans sucre, vegan — 5 calories par gummy
- 2 gummies par jour, dès 4 ans

**Bloc au-dessus du bouton :**
> 🎁 Vos 3 cadeaux du jeu seront ajoutés à cette commande.

**Bouton :** `Commencer maintenant — [prix]`
(un seul libellé partout : supprimer "Obtenir Maintenant" du menu et des autres CTA)

**Sous le bouton :**
> Garantie 30 jours · Livraison offerte · Abonnement annulable à tout moment

---

## Corrections de cohérence (IMPORTANT, partout sur le site)

1. **"1 gummy par jour" → "2 gummies par jour"** — le site entier dit 1 gummy
   (hero, FAQ, mentions légales, conseils d'utilisation). Tous les nouveaux blocs
   disent 2. ⚠️ Vérifier que **l'étiquette du produit et la notice** indiquent
   bien 2 gummies avant de publier, sinon garder 1 partout.
2. **Un seul chiffre de preuve sociale : 16 248 familles / avis (4,8/5).**
   Supprimer "100 000+ familles" — deux chiffres différents sur la même page,
   c'est ce qui trahit un site pas fiable.
3. **Tutoiement → vouvoiement partout.** La FAQ actuelle dit "tu", le reste "vous".
   Une marque premium qui parle à des parents vouvoie. Tous les nouveaux blocs sont en "vous".
4. **Positionnement : concentration + humeur positive** (au lieu de "calme &
   concentré"). Le calme reste présent en bénéfice secondaire.
5. **Coût par jour** : le comparatif actuel affiche "≈ 0,95 €" alors que
   49,99 €/30 jours ≈ 1,67 €. Le nouveau tableau calcule automatiquement depuis
   le vrai prix — plus jamais de chiffre faux.
6. **CTA unifié** : "Commencer maintenant" sur les pages, "Je récupère mes 3
   cadeaux" pour les CTA liés au mini-jeu. Supprimer "Obtenir Maintenant".

## Abonnement (produit recurring)

Aucune app d'abonnement (selling plan) n'est détectée sur la page produit alors
que la FAQ promet une livraison tous les 30 jours. Si l'abonnement passe par une
app (Appstle, Seal, Skio…), son widget s'affichera dans la boîte d'achat Dawn et
la section `02-offre-abonnement.liquid` sert de réassurance en dessous. Si vous
n'avez pas encore d'app : c'est le chantier n°1 pour un produit recurring.
