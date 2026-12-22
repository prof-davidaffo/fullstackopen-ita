import { describe, expect, test } from 'vitest'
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
