import { beforeEach, expect, test } from 'vitest'
import { useNoteStore } from './store'
beforeEach(() => useNoteStore.setState({ notes: [], filter: 'all' }))
test('filter state can be updated', () => {
  useNoteStore.getState().setFilter('important')
  expect(useNoteStore.getState().filter).toBe('important')
})
