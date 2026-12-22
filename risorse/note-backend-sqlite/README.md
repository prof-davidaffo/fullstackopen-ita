# Backend delle note con SQLite

Usa Node 22.13 o successivo. Copia `.env.example` in `.env`, imposta un segreto
personale e installa le dipendenze con `npm install`. Avvia con `npm run dev`.
Per Playwright usa `npm run start:test`: il database e l'endpoint di reset sono
separati dalla modalità normale. `npm test` verifica l'API con un database in
memoria, senza modificare i file di sviluppo o di test.
