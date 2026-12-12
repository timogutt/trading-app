# Jeu Anatomie & Histologie Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Une web app statique type Duolingo où l'on identifie des images d'anatomie et d'histologie, niveau après niveau.

**Architecture:** Modules JS ES purs (logique testable sans DOM) + une couche UI fine. Questions en JSON par thème. Progression en `localStorage`. Aucun serveur, aucun framework.

**Tech Stack:** HTML/CSS/JS ES modules, `node:test` (Node 22) pour les tests, SVG pour les schémas.

**Spec:** `docs/superpowers/specs/2026-12-12-anatomie-histo-game-design.md`

## Global Constraints

- Dossier `anatomie-app/`, séparé du code de trading existant.
- Interface entièrement en français ; termes latins acceptés comme réponses.
- Pas de compte, pas de serveur : progression dans `localStorage`.
- Série = 10 questions, 3 cœurs, XP, streak quotidien.
- Toute image a une attribution (source, auteur, licence) ; tout dessin de cours est redessiné en SVG simplifié, jamais copié tel quel.
- Images majoritairement issues des cours de Timo, complétées par Wikimedia Commons.

## Review Focus

- Réponse tapée avec accents, majuscules, tirets ou espaces en trop : doit être acceptée (`Ventricule gauche` = `ventricule  gauche`).
- Faute de frappe légère (1 lettre) sur un mot long : acceptée ; sur un mot court : refusée.
- `localStorage` vide, indisponible ou corrompu : l'appli démarre en progression neuve sans planter.
- Thème avec moins de 10 questions : la série prend ce qui existe, sans doublon ni crash.
- Streak : un jour sauté remet à 1 ; deux séries le même jour ne l'augmentent qu'une fois.

---

### Task 1: Normalisation et correction des réponses

**Files:**
- Create: `anatomie-app/src/answer.js`
- Test: `anatomie-app/test/answer.test.js`

**Interfaces:**
- Produces: `normalize(s: string): string` (minuscules, sans accents, ponctuation et espaces multiples retirés) ; `isCorrect(input: string, accepted: string[]): boolean`.

- [ ] **Step 1: Write failing tests** `normalize("  Ventricule-Gauche ") === "ventricule gauche"`, `normalize("Œsophage") === "oesophage"`, `isCorrect("ventricule gauche", ["Ventricule gauche"])`, `isCorrect("ventricul gauche", ["ventricule gauche"]) === true`, `isCorrect("os", ["ox"]) === false`, `isCorrect("", ["x"]) === false`.
- [ ] **Step 2:** Run `cd anatomie-app && node --test` — Expected: FAIL (module absent).
- [ ] **Step 3: Implement** both functions; tolérance = distance de Levenshtein ≤ 1 si le mot attendu fait ≥ 6 caractères, sinon exacte.
- [ ] **Step 4:** Run `node --test` — Expected: PASS.
- [ ] **Step 5: Commit** `git add anatomie-app && git commit -m "answer matching"`.

### Task 2: Banque de questions et construction d'une série

**Files:**
- Create: `anatomie-app/src/session.js`, `anatomie-app/data/themes.json`, `anatomie-app/data/anatomie-thorax.json`, `anatomie-app/data/histo-epithelium.json`
- Test: `anatomie-app/test/session.test.js`

**Interfaces:**
- Consumes: `isCorrect` (Task 1).
- Produces: type `Question = {id, type: "qcm"|"tap"|"label"|"match"|"typed", image, prompt, answer, accepted: string[], choices?: string[], hint?: string, attribution: {source, author, license}}` ; `buildSession(questions: Question[], weights: Record<string, number>, size = 10, rng = Math.random): Question[]` (sans doublon, pondéré par les erreurs passées) ; `createRun(): {hearts: 3, xp: 0, index: 0}` et `answer(run, question, input): {run, correct}` (−1 cœur si faux, +10 XP si juste, fini à 0 cœur).

- [ ] **Step 1: Write failing tests**: 12 questions → série de 10 sans doublon ; 4 questions → série de 4 ; poids plus élevé ⇒ question plus fréquente sur 500 tirages à `rng` fixe ; 3 mauvaises réponses ⇒ `hearts === 0`.
- [ ] **Step 2:** Run `node --test` — Expected: FAIL.
- [ ] **Step 3: Implement** `session.js` ; JSON de départ = quelques questions de démonstration par thème avec attribution (images SVG schématiques créées à la main dans `anatomie-app/images/`).
- [ ] **Step 4:** Run `node --test` — Expected: PASS.
- [ ] **Step 5: Commit.**

### Task 3: Progression, XP, streak, révision espacée

**Files:**
- Create: `anatomie-app/src/progress.js`
- Test: `anatomie-app/test/progress.test.js`

**Interfaces:**
- Produces: `load(storage): Progress`, `save(storage, p)`, `recordRun(p, themeId, results, today: string): Progress`, `weightsFor(p, themeId): Record<string, number>` ; `Progress = {xp, streak, lastDay, unlocked: string[], stats: Record<questionId, {ok, ko}>}`.

- [ ] **Step 1: Write failing tests**: storage vide/JSON invalide ⇒ progression neuve ; jour consécutif ⇒ streak+1 ; jour sauté ⇒ 1 ; deux séries le même jour ⇒ streak inchangé ; niveau terminé avec ≥ 8/10 débloque le suivant ; une erreur augmente le poids de la question.
- [ ] **Step 2:** Run — Expected: FAIL. **Step 3:** Implement. **Step 4:** Run — PASS. **Step 5: Commit.**

### Task 4: Écran principal et carte des niveaux

**Files:**
- Create: `anatomie-app/index.html`, `anatomie-app/src/main.js`, `anatomie-app/src/ui/map.js`, `anatomie-app/style.css`, `anatomie-app/manifest.webmanifest`

**Interfaces:**
- Consumes: `load`, `themes.json`.
- Produces: `renderMap(root, themes, progress, onStart: (themeId) => void)`.

- [ ] **Step 1:** Implémenter la carte (deux sections « Anatomie » / « Histologie », niveaux verrouillés grisés, barre XP/streak en haut), mobile d'abord.
- [ ] **Step 2:** Vérifier : `cd anatomie-app && python3 -m http.server 8000` puis capture Playwright à 390×844 ; Expected : carte visible sans erreur console.
- [ ] **Step 3: Commit.**

### Task 5: Jeux d'anatomie (QCM image, taper, toucher, étiquettes, paires)

**Files:**
- Create: `anatomie-app/src/ui/games.js`, `anatomie-app/src/ui/quiz.js`

**Interfaces:**
- Consumes: `buildSession`, `answer`, `createRun`.
- Produces: `renderQuestion(root, q, onResult: (input: string) => void)` pour chaque `type` ; `runQuiz(root, theme, progress, onDone)` (retour visuel juste/faux, cœurs, barre de progression, écran de fin avec XP).

- [ ] **Step 1:** Implémenter `qcm` et `typed` d'abord (tests de logique déjà couverts) ; vérifier à la main en navigateur.
- [ ] **Step 2:** Ajouter `tap` (zones SVG cliquables avec `data-id`), `label` (glisser-déposer pointeur + tactile), `match` (paires).
- [ ] **Step 3:** Capture Playwright de chaque type ; Expected : réponse juste/fausse affichée, cœur retiré sur erreur.
- [ ] **Step 4: Commit.**

### Task 6: Mode histologie

**Files:**
- Modify: `anatomie-app/src/ui/games.js`, `anatomie-app/data/histo-epithelium.json`

- [ ] **Step 1:** Question `qcm`/`typed` sur lame avec bouton « Indice » qui surligne la zone (cadre SVG sur l'image) ; l'indice coûte 2 XP.
- [ ] **Step 2:** Vérifier en navigateur sur une lame de démonstration. **Step 3: Commit.**

### Task 7: Import des images du cours et de Wikimedia, PWA

**Files:**
- Create: `anatomie-app/tools/add_question.js`, `anatomie-app/sw.js`, `anatomie-app/ATTRIBUTIONS.md`
- Test: `anatomie-app/test/data.test.js`

- [ ] **Step 1: Write failing test** : chaque question de `data/*.json` a une image existante, une réponse non vide et une `attribution` complète.
- [ ] **Step 2:** Run — Expected: FAIL tant que des données sont incomplètes. **Step 3:** `add_question.js` valide et ajoute une question ; `sw.js` met l'appli en cache hors-ligne ; `ATTRIBUTIONS.md` généré depuis les JSON.
- [ ] **Step 4:** Run `node --test` — PASS. **Step 5: Commit.**
- [ ] **Step 6:** Avec Timo : choisir les images de cours à importer (Drive : Anatomie 1, Histologie 1, TP lames) et redessiner en SVG les schémas copiés ; compléter avec Wikimedia Commons (licence notée).
