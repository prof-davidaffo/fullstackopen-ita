import { beforeEach, expect, test } from 'vitest'
import { useCounterStore } from './store'
beforeEach(() => useCounterStore.setState({ counter: 0 }))
test('increment, decrement and reset change the counter', () => {
  const { increment, decrement, zero } = useCounterStore.getState().actions
  increment(); increment(); decrement(); expect(useCounterStore.getState().counter).toBe(1)
  zero(); expect(useCounterStore.getState().counter).toBe(0)
})
