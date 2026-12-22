"""Create starter projects for the Redux exercises."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
for kind in ('unicafe-redux', 'redux-anecdotes'):
    folder = root / 'risorse' / kind
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': kind, 'version': '1.0.0', 'private': True, 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build', 'test': 'vitest run'},
               'dependencies': {'react': '^19.1.0', 'react-dom': '^19.1.0', 'react-redux': '^9.2.0', 'redux': '^5.0.1'},
               'devDependencies': {'vite': '^5.4.11', 'vitest': '^2.1.9', 'deep-freeze': '^0.0.1'}}
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="UTF-8"><title>Redux exercises</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'README.md').write_text('# Redux exercise starter\n\nRun `npm install` and `npm run dev`. Complete the missing exercise functionality as described in the chapter.\n')
    if kind == 'unicafe-redux':
        (src / 'reducer.js').write_text("""const initialState = { good: 0, ok: 0, bad: 0 }
export default function reducer(state = initialState, action) {
  switch (action.type) {
    case 'GOOD':
    case 'OK':
    case 'BAD':
    case 'RESET':
    default: return state
  }
}
""")
        (src / 'reducer.test.js').write_text("""import { describe, expect, test } from 'vitest'
import deepFreeze from 'deep-freeze'
import reducer from './reducer'
describe('unicafe reducer', () => {
  const initial = { good: 0, ok: 0, bad: 0 }
  test('returns the initial state', () => expect(reducer(undefined, { type: 'UNKNOWN' })).toEqual(initial))
  test('increments good without mutation', () => {
    deepFreeze(initial)
    expect(reducer(initial, { type: 'GOOD' })).toEqual({ good: 1, ok: 0, bad: 0 })
  })
})
""")
        app = """import React from 'react'
export default function App() { return <main><h1>Unicafe</h1><p>Implement the feedback buttons and counters.</p></main> }
"""
    else:
        app = """import React from 'react'
const anecdotes = ['Small changes are easier to test.', 'Read the error message first.', 'Clear names help future readers.']
export default function App() { return <main><h1>Anecdotes</h1><ul>{anecdotes.map(item => <li key={item}>{item}</li>)}</ul></main> }
"""
    (src / 'App.jsx').write_text(app)
    (src / 'main.jsx').write_text("import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport App from './App'\ncreateRoot(document.getElementById('root')).render(<App />)\n")
    out = root / 'static/static/risorse'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'{kind}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
