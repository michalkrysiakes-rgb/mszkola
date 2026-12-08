# MSzkoła

Aplikacja do planowania lekcji informatyki i WF.

- `worker.js` – cała aplikacja (strona + zapis danych) dla Cloudflare Workers.
- `strona.html` – źródło strony (to samo, co jest wbudowane w `worker.js`).
- `wrangler.jsonc` – ustawienia: Worker `black-forest-9297`, baza KV `DB`.

Hasło (`HASLO`) jest ustawione jako sekret w panelu Cloudflare – nie ma go w repozytorium.
Każdy push do gałęzi `main` automatycznie wdraża nową wersję.
