# Test end-to-end delle note

Avvia separatamente il backend in modalità test e il frontend sulla porta 5173, con il proxy `/api` configurato. Esegui `npm install`, `npx playwright install chromium` e `npm test`. I test svuotano il database di test prima di ogni caso: non usare il database di produzione.
