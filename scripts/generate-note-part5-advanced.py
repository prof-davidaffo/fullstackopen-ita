"""Create the later standalone notes frontend examples for part 5."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
base = (root / 'risorse/note-parte5/part5-3/src/App.jsx').read_text()
for stage in range(4, 10):
    folder = root / 'risorse/note-parte5' / f'part5-{stage}'
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': f'note-parte5-{stage}', 'private': True, 'version': '1.0.0', 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build'},
               'dependencies': {'axios': '^1.7.9', 'react': '^19.1.0', 'react-dom': '^19.1.0'},
               'devDependencies': {'vite': '^5.4.11'}}
    if stage >= 7:
        package['devDependencies']['eslint'] = '^9.0.0'
        package['scripts']['lint'] = 'eslint src'
        (folder / 'eslint.config.js').write_text("export default [{ files: ['src/**/*.{js,jsx}'], languageOptions: { ecmaVersion: 'latest', sourceType: 'module', parserOptions: { ecmaFeatures: { jsx: true } } }, rules: {} }]\n")
    if stage >= 8:
        package['devDependencies'].update({'vitest': '^2.1.9', 'jsdom': '^25.0.1', '@testing-library/react': '^16.1.0', '@testing-library/dom': '^10.4.0'})
        package['scripts']['test'] = 'vitest run --environment jsdom'
        (src / 'NoteForm.test.jsx').write_text("""import React from 'react'
import { describe, test, expect, vi } from 'vitest'
import { render, fireEvent } from '@testing-library/react'
import NoteForm from './NoteForm'

describe('NoteForm', () => {
  test('invia il contenuto scritto', () => {
    const submit = vi.fn(event => event.preventDefault())
    const view = render(<NoteForm content="una nota" onChange={() => {}} onSubmit={submit} />)
    fireEvent.submit(view.container.querySelector('form'))
    expect(submit).toHaveBeenCalledOnce()
    expect(view.getByDisplayValue('una nota')).toBeTruthy()
  })
})
""")
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="it"><head><meta charset="UTF-8"><title>Note</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'vite.config.js').write_text("import { defineConfig } from 'vite'\nexport default defineConfig({ server: { proxy: { '/api': 'http://localhost:3001' } } })\n")
    (folder / 'README.md').write_text('# Note: frontend parte 5\n\nAvvia il backend della parte 4 sulla porta 3001, quindi esegui `npm install` e `npm run dev`. Il proxy Vite inoltra `/api` al backend.\n' + ('\nEsegui `npm test` per i test dei componenti.\n' if stage >= 8 else ''))
    (src / 'main.jsx').write_text("import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport App from './App'\ncreateRoot(document.getElementById('root')).render(<App />)\n")
    (src / 'Togglable.jsx').write_text("""import React, { useState, useImperativeHandle } from 'react'

export default function Togglable({ buttonLabel, children, ref }) {
  const [visible, setVisible] = useState(false)
  const toggleVisibility = () => setVisible(value => !value)
  useImperativeHandle(ref, () => ({ toggleVisibility }))
  return <div>
    {!visible && <button onClick={toggleVisibility}>{buttonLabel}</button>}
    <div style={{ display: visible ? '' : 'none' }}>{children}<button onClick={toggleVisibility}>cancel</button></div>
  </div>
}
""")
    code = base.replace("import React, { useEffect, useState } from 'react'", "import React, { useEffect, useState, useRef } from 'react'\nimport Togglable from './Togglable'")
    code = code.replace("  const [notes, setNotes] = useState([])", "  const noteFormRef = useRef()\n  const [notes, setNotes] = useState([])")
    code = code.replace('{user === null ? <form onSubmit={login}>', '{user === null ? <Togglable buttonLabel="login"><form onSubmit={login}>')
    code = code.replace('</form> : <p>{user.name} logged in</p>}', '</form></Togglable> : <p>{user.name} logged in</p>}')
    old_form = '<form onSubmit={addNote}><input value={content} onChange={event => setContent(event.target.value)} /><button type="submit">save</button></form>'
    if stage >= 5:
        (src / 'NoteForm.jsx').write_text("""import React from 'react'
export default function NoteForm({ content, onChange, onSubmit }) {
  return <form onSubmit={onSubmit}><input value={content} onChange={onChange} /><button type="submit">save</button></form>
}
""")
        code = code.replace("import Togglable from './Togglable'", "import Togglable from './Togglable'\nimport NoteForm from './NoteForm'")
        new_form = '<NoteForm content={content} onChange={event => setContent(event.target.value)} onSubmit={addNote} />'
    else:
        new_form = old_form
    code = code.replace(old_form, '<Togglable buttonLabel="new note" ref={noteFormRef}>' + new_form + '</Togglable>')
    if stage >= 6:
        code = code.replace("setNotes(notes.concat(response.data)); setContent(''); setError(null)", "setNotes(notes.concat(response.data)); setContent(''); setError(null); noteFormRef.current.toggleVisibility()")
    (src / 'App.jsx').write_text(code)
    out = root / 'static/static/risorse/note-parte5'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'part5-{stage}.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
