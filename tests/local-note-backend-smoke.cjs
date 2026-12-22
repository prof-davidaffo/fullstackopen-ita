const { spawn } = require('node:child_process')
const assert = require('node:assert/strict')
const path = require('node:path')

async function main() {
  for (const stage of [1, 2, 3]) {
    const port = 19200 + stage
    const file = path.join(__dirname, `../risorse/note-backend/part3-${stage}/index.js`)
    const child = spawn(process.execPath, [file], {
      env: { ...process.env, PORT: String(port) },
      stdio: ['ignore', 'pipe', 'inherit'],
    })
    try {
      await new Promise((resolve, reject) => {
        child.stdout.once('data', resolve)
        child.once('error', reject)
        child.once('exit', () => reject(new Error('Il server si è fermato')))
      })
      const url = `http://127.0.0.1:${port}/api/notes`
      const response = await fetch(url, {
        method: 'POST', headers: { 'content-type': 'application/json' },
        body: JSON.stringify({ content: 'prova' }),
      })
      assert.equal(response.status, 201)
      const note = await response.json()
      assert.equal((await (await fetch(`${url}/${note.id}`)).json()).content, 'prova')
      assert.equal((await fetch(`${url}/${note.id}`, { method: 'DELETE' })).status, 204)
    } finally { child.kill() }
  }
  console.log('Operazioni HTTP dei backend in memoria: OK')
}
main().catch(error => { console.error(error); process.exitCode = 1 })
