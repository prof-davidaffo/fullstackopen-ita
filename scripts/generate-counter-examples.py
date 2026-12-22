"""Create the context and Zustand counter examples."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile
import json

root = Path(__file__).resolve().parent.parent
for kind in ('context', 'zustand'):
    folder = root / 'risorse' / f'{kind}-counter'
    src = folder / 'src'
    src.mkdir(parents=True, exist_ok=True)
    package = {'name': f'{kind}-counter', 'version': '1.0.0', 'private': True, 'type': 'module',
               'scripts': {'dev': 'vite', 'build': 'vite build'},
               'dependencies': {'react': '^19.1.0', 'react-dom': '^19.1.0'}, 'devDependencies': {'vite': '^5.4.11'}}
    if kind == 'zustand':
        package['dependencies']['zustand'] = '^5.0.2'
        package['devDependencies']['vitest'] = '^2.1.9'
        package['scripts']['test'] = 'vitest run'
        (src / 'store.js').write_text("""import { create } from 'zustand'
export const useCounterStore = create(set => ({ counter: 0, actions: {
  increment: () => set(state => ({ counter: state.counter + 1 })),
  decrement: () => set(state => ({ counter: state.counter - 1 })),
  zero: () => set({ counter: 0 })
} }))
""")
        (src / 'store.test.js').write_text("""import { beforeEach, expect, test } from 'vitest'
import { useCounterStore } from './store'
beforeEach(() => useCounterStore.setState({ counter: 0 }))
test('increment, decrement and reset change the counter', () => {
  const { increment, decrement, zero } = useCounterStore.getState().actions
  increment(); increment(); decrement(); expect(useCounterStore.getState().counter).toBe(1)
  zero(); expect(useCounterStore.getState().counter).toBe(0)
})
""")
        app = """import React from 'react'
import { useCounterStore } from './store'
export default function App() {
  const counter = useCounterStore(state => state.counter)
  const actions = useCounterStore(state => state.actions)
  return <main><p>{counter}</p><button onClick={actions.increment}>plus</button><button onClick={actions.decrement}>minus</button><button onClick={actions.zero}>zero</button></main>
}
"""
    else:
        (src / 'CounterContext.jsx').write_text("""import React, { createContext, useContext, useState } from 'react'
const CounterContext = createContext(null)
export function CounterProvider({ children }) {
  const [counter, setCounter] = useState(0)
  const value = { counter, increment: () => setCounter(n => n + 1), decrement: () => setCounter(n => n - 1), zero: () => setCounter(0) }
  return <CounterContext.Provider value={value}>{children}</CounterContext.Provider>
}
export const useCounter = () => useContext(CounterContext)
""")
        app = """import React from 'react'
import { CounterProvider, useCounter } from './CounterContext'
function Counter() {
  const { counter, increment, decrement, zero } = useCounter()
  return <main><p>{counter}</p><button onClick={increment}>plus</button><button onClick={decrement}>minus</button><button onClick={zero}>zero</button></main>
}
export default function App() { return <CounterProvider><Counter /></CounterProvider> }
"""
    (src / 'App.jsx').write_text(app)
    (src / 'main.jsx').write_text("import React from 'react'\nimport { createRoot } from 'react-dom/client'\nimport App from './App'\ncreateRoot(document.getElementById('root')).render(<App />)\n")
    (folder / 'package.json').write_text(json.dumps(package, indent=2) + '\n')
    (folder / 'index.html').write_text('<!doctype html><html lang="en"><head><meta charset="UTF-8"><title>Counter</title></head><body><div id="root"></div><script type="module" src="/src/main.jsx"></script></body></html>\n')
    (folder / 'README.md').write_text('# Counter\n\nRun `npm install` and `npm run dev`. ' + ('Run `npm test` for the store test.' if kind == 'zustand' else '') + '\n')
    out = root / 'static/static/risorse'
    out.mkdir(parents=True, exist_ok=True)
    with ZipFile(out / f'{kind}-counter.zip', 'w', ZIP_DEFLATED) as archive:
        for path in sorted(folder.rglob('*')):
            if path.is_file() and not {'node_modules', 'dist'} & set(path.relative_to(folder).parts):
                archive.write(path, Path(folder.name) / path.relative_to(folder))
