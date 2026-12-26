# MSzkoła

Aplikacja do planowania lekcji informatyki i WF.

- `worker.js` – cała aplikacja (strona + zapis danych) dla Cloudflare Workers.
- `strona.html` – źródło strony (to samo, co jest wbudowane w `worker.js`).
- `public/` – pliki dostępne pod adresem strony bez hasła: sowa, materiały do pobrania (`pliki/`) i ich podglądy (`podglad/`).
- `wrangler.jsonc` – ustawienia: Worker `mszkola`, baza KV `DB`.

Hasło (`HASLO`) jest ustawione jako sekret w panelu Cloudflare – nie ma go w repozytorium.
Każdy push do gałęzi `main` automatycznie wdraża nową wersję.
