const { test, expect } = require('@playwright/test')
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

test('un accesso con password errata viene rifiutato', async ({ page }) => {
  await login(page, 'ada', 'errata')
  await expect(page.getByText('wrong credentials')).toBeVisible()
  await expect(page.getByText('Ada logged in')).not.toBeVisible()
})
