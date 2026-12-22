const test = require('node:test')
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')

const root = path.join(__dirname, '..')
const dirs = [
  ...[0, 1, 2, 3, 4, 5].flatMap(part => ['it', 'en'].map(lang => `src/content/${part}/${lang}`)),
  'src/content/sqlite/it', 'src/content/sqlite/en',
]

test('local course downloads exist and core chapters do not link to old example repositories', () => {
  let links = 0
  for (const dir of dirs) {
    for (const file of fs.readdirSync(path.join(root, dir)).filter(name => name.endsWith('.md'))) {
      const source = fs.readFileSync(path.join(root, dir, file), 'utf8')
      assert.doesNotMatch(source, /github\.com\/fullstack-hy2020\/(?:part2-notes-frontend|part3-notes-backend|notes-e2e|bloglist-frontend)/, `${dir}/${file}`)
      for (const match of source.matchAll(/\]\((\/static\/risorse\/[^)]+\.zip)\)/g)) {
        links++
        assert.ok(fs.existsSync(path.join(root, 'static', match[1])), `${dir}/${file}: ${match[1]}`)
      }
    }
  }
  assert.ok(links > 50, `only ${links} downloads found`)
})
