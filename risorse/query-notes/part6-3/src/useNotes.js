import { useMutation, useQuery, useQueryClient } from '@tanstack/react-query'
import { getNotes, addNote, updateNote } from './service'
export function useNotes() {
  const client = useQueryClient()
  const notes = useQuery({ queryKey: ['notes'], queryFn: getNotes })
  const create = useMutation({ mutationFn: addNote, onSuccess: () => client.invalidateQueries({ queryKey: ['notes'] }) })
  const update = useMutation({ mutationFn: updateNote, onSuccess: () => client.invalidateQueries({ queryKey: ['notes'] }) })
  return { notes, create, update }
}
