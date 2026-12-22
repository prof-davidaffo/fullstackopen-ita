import React from 'react'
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
