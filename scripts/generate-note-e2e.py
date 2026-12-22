"""Create standalone Playwright projects for the notes lesson."""
from pathlib import Path
from zipfile import ZipFile, ZIP_DEFLATED
import json

root = Path(__file__).resolve().parent.parent
for stage in range(1, 4):
    folder = root / 'risorse' / 'note-e2e' / f'part5-{stage}'
    tests = folder / 'tests'
    tests.mkdir(parents=True, exist_ok=True)
    package = {'name': f'note-e2e-{stage}', 'private': True, 'version': '1.0.0',
               'scripts': {'test': 'playwright test'}, 'devDependencies': {'@playwright/test': '^1.49.1'}}
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'playwright.config.js').write_text("const { defineConfig } = require('@playwright/test')\n\nmodule.exports = defineConfig({ testDir: './tests', use: { baseURL: 'http://localhost:5173', browserName: 'chromium' } })\n")
    (folder / 'README.md').write_text('# Test end-to-end delle note\n\nAvvia separatamente il backend in modalità test e il frontend sulla porta 5173, con il proxy `/api` configurato. Esegui `npm install`, `npx playwright install chromium` e `npm test`. I test svuotano il database di test prima di ogni caso: non usare il database di produzione.\n')
    helper = """const login = async (page, username, password) => {
  await page.getByRole('button', { name: 'login' }).click()
  await page.getByLabel('username').fill(username)
  await page.getByLabel('password').fill(password)
  await page.getByRole('button', { name: 'login' }).click()
}
const createNote = async (page, content) => {
  await page.getByRole('button', { name: 'new note' }).click()
  await page.getByRole('textbox').fill(content)
  await page.getByRole('button', { name: 'save' }).click()
}
module.exports = { login, createNote }
"""
    (tests / 'helper.js').write_text(helper)
    test = """const { test, expect } = require('@playwright/test')
const { login, createNote } = require('./helper')

test.beforeEach(async ({ page, request }) => {
  const reset = await request.post('/api/testing/reset')
  expect(reset.ok()).toBeTruthy()
  const user = await request.post('/api/users', { data: { name: 'Ada', username: 'ada', password: 'segreto' } })
  expect(user.ok()).toBeTruthy()
  await page.goto('/')
})

test('la pagina iniziale mostra il modulo di accesso', async ({ page }) => {
  await expect(page.getByRole('button', { name: 'login' })).toBeVisible()
})

test('un utente può accedere', async ({ page }) => {
  await login(page, 'ada', 'segreto')
  await expect(page.getByText('Ada logged in')).toBeVisible()
})

test('una nota può essere creata e resa non importante', async ({ page }) => {
  await login(page, 'ada', 'segreto')
  await createNote(page, 'Una nota di prova')
  await expect(page.getByText('Una nota di prova')).toBeVisible()
  await page.getByRole('button', { name: 'make not important' }).click()
  await expect(page.getByRole('button', { name: 'make important' })).toBeVisible()
})
"""
    if stage >= 2:
        test += """
test('un accesso con password errata viene rifiutato', async ({ page }) => {
  await login(page, 'ada', 'errata')
  await expect(page.getByText('wrong credentials')).toBeVisible()
  await expect(page.getByText('Ada logged in')).not.toBeVisible()
})
"""
    if stage >= 3:
        test += """
test('si modifica la nota scelta senza modificare le altre', async ({ page }) => {
  await login(page, 'ada', 'segreto')
  await createNote(page, 'Prima nota')
  await createNote(page, 'Seconda nota')
  const selected = page.getByRole('listitem').filter({ hasText: 'Seconda nota' })
  await selected.getByRole('button', { name: 'make not important' }).click()
  await expect(selected.getByRole('button', { name: 'make important' })).toBeVisible()
  await expect(page.getByRole('listitem').filter({ hasText: 'Prima nota' }).getByRole('button', { name: 'make not important' })).toBeVisible()
})
"""
    (tests / 'notes.spec.js').write_text(test)
    out = root / 'static/static/risorse/note-e2e'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part5-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file():
                archive.write(path, Path(folder.name) / path.relative_to(folder))
