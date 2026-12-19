import { useMutation, useQueryClient } from '@tanstack/react-query'
import { useNavigate } from 'react-router-dom'
import { api, type Session } from './api'
import { ErrorNote, useSession } from './ui'

export function DemoEntry() {
  const session = useSession()
  const client = useQueryClient()
  const navigate = useNavigate()
  const enter = useMutation({
    mutationFn: (credentials: {username:string;password:string}) => api<Session>('/auth/login/', 'POST', credentials),
    onSuccess: async data => {
      await client.cancelQueries({predicate: query => query.queryKey[0] !== 'session'})
      client.removeQueries({predicate: query => query.queryKey[0] !== 'session'})
      client.setQueryData<Session>(['session'], current => ({...current,...data}))
      navigate('/collections')
    },
  })
  if (session.data?.user || !session.data?.demo_accounts?.length) return null
  return <section className="panel stack demo-entry" aria-label="Demo account">
    <h2>Explore the research demo</h2><p>Enter a shared synthetic account to try saved articles and collections. No typing required.</p>
    {session.data.demo_accounts.map(account => <button className="button primary align-start" key={account.username} disabled={enter.isPending}
      onClick={() => enter.mutate({username:account.username,password:account.password})}>{enter.isPending ? 'Signing in…' : `Enter ${account.label} demo →`}</button>)}
    <ErrorNote error={enter.error}/><small>Shared activity is visible to other visitors. Use synthetic information only.</small>
  </section>
}
