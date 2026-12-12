# Jeu d'étude Anatomie & Histologie (type Duolingo) — Design

## Intention
Timo (étudiant en médecine, BMED S1) veut réviser l'anatomie et l'histologie de façon ludique : on montre une image, il doit dire ce que c'est, et il progresse de niveau en niveau.

## Objectifs
- Parcours de niveaux par thème, déblocage progressif.
- Séries de 10 questions, 3 cœurs, XP, streak quotidien.
- Anatomie : QCM image, toucher la structure sur un schéma, glisser-déposer des étiquettes, paires, réponse tapée (tolérance aux fautes, termes latins acceptés).
- Histologie : lame -> tissu/organe, avec indice de zone à observer.
- Révision espacée : les erreurs reviennent plus souvent.
- Tout en français.

## Non-objectifs
- Pas de comptes ni de serveur : progression en local sur l'appareil (localStorage).
- Pas de monétisation, pas de multijoueur.

## Sources d'images (décision de Timo)
- Majoritairement les images de ses cours (Google Drive : Anatomie 1, Histologie 1, TP lames virtuelles), fournies par lui.
- Complément : images libres de Wikimedia Commons, licence et auteur notés pour chaque image.
- Tout dessin recopié d'un cours est **redessiné en schéma simplifié** (SVG) d'abord, pas copié tel quel.

## Approches envisagées
1. **Web app statique (HTML/JS, sans framework lourd)** — retenue : marche sur téléphone et PC, installable (PWA), aucun serveur, déploiement simple.
2. App native (React Native) — plus lourd, inutile pour une première version.
3. Application Python (Streamlit) dans le dépôt existant — rapide mais interface peu « jeu », mauvais sur mobile.

## Décisions techniques (mes choix, modifiables)
- Dossier `anatomie-app/` séparé du code de trading existant.
- Données des questions dans des fichiers JSON par thème (image, réponse, alias acceptés, indices).
- Interface soignée en s'appuyant sur le plugin frontend-design s'il est activé.

## Reste au builder
- Choix des premiers thèmes (à confirmer avec Timo ; proposition : thorax/cœur en anatomie, tissu épithélial/nerveux en histologie, d'après ses documents Drive).
- Pipeline d'import des images et de leurs attributions.
