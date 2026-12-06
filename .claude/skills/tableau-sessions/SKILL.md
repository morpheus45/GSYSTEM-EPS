---
name: tableau-sessions
description: Tableau "Mes sessions" qui range toutes les sessions Claude Code par blocs (G-System, IA & outils, Annexes...) avec code couleur (bleu en cours, vert terminé, orange te demande quelque chose, rouge erreur), résumé au clic et ouverture au double-clic. Utiliser quand l'utilisateur dit "tableau", "mes sessions", "où j'en suis", ou demande de ranger/déplacer une session dans un bloc.
---

# Tableau des sessions

Fichiers à côté de ce SKILL.md : `blocs.json` (blocs, mots-clés, classement manuel), `build.py`, `template.html`.

## Mettre à jour le tableau

1. Appeler `mcp__claude-code-remote__list_sessions` avec `mine: true, limit: 100`, et continuer avec `after_id = last_id` tant que `has_more` est vrai. Ne rien inventer : seulement ce que l'outil renvoie.
2. Écrire `<scratchpad>/sessions.json` : un tableau, une entrée par session non archivée (ignorer `session_status` = `SESSION_STATUS_ARCHIVED`) :
   `{"id", "title", "status_bucket", "updated_at", "summary"}`
   où `summary` = `post_turn_summary.needs_action` sinon `post_turn_summary.recent_action` sinon `""`.
3. Lancer : `python3 <dossier du skill>/build.py <scratchpad>/sessions.json <scratchpad>/tableau.html`
4. Publier `<scratchpad>/tableau.html` avec `mcp__claude-artifacts__publish_files` (`as: index.html`) :
   - chercher d'abord l'artefact existant : `list_artifacts` avec `query: "Mes sessions"` ;
   - s'il existe : republier avec son `slug` et `base_version` (et `shared_live` si sa valeur `read` n'est pas `owner`) ;
   - sinon : créer avec `title: "Mes sessions"`, `icon: "board"`.
5. Répondre en une ligne avec le lien, + le nombre de sessions orange (qui attendent l'utilisateur) et leur titre.

## Déplacer une session / changer les blocs

- "Mets la session X dans Y" : ajouter `"<id de X>": "Y"` dans `manuel` de `blocs.json` (Y doit exister dans `blocs`), puis mettre à jour le tableau.
- Nouveau bloc : l'ajouter dans `blocs` (le dernier bloc reçoit tout ce qui n'est pas reconnu) et, si utile, ses mots-clés dans `mots_cles`.
- Committer et pousser la modification de `blocs.json` pour qu'elle soit conservée.

## Mise à jour automatique (optionnel, seulement si demandé)

Proposer une tâche planifiée (`create_trigger`, `create_new_session_on_fire: true`, toutes les heures minimum) avec le prompt « Utilise la compétence tableau-sessions pour mettre à jour le tableau ».
