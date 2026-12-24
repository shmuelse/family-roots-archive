import { useEffect, useMemo, useRef, useState } from 'react'
import type { Branch, Person } from '../types'
import { layoutTree, NODE_H, NODE_W } from '../lib/layout'
import { peopleById, statusLabel } from '../lib/family'

interface FamilyTreeProps {
  people: Person[]
  branches: Branch[]
  rootId: string
  editMode: boolean
  onSelect: (id: string) => void
  onAddPerson: () => void
}

export function FamilyTree({
  people,
  branches,
  rootId,
  editMode,
  onSelect,
  onAddPerson,
}: FamilyTreeProps) {
  const viewportRef = useRef<HTMLDivElement>(null)
  const [scale, setScale] = useState(0.72)
  const [offset, setOffset] = useState({ x: 40, y: 20 })
  const drag = useRef<{ x: number; y: number; ox: number; oy: number } | null>(null)
  const [query, setQuery] = useState('')

  const layout = useMemo(() => layoutTree(people, rootId), [people, rootId])
  const byId = useMemo(() => peopleById(people), [people])
  const branchColor = useMemo(
    () => Object.fromEntries(branches.map((branch) => [branch.id, branch.color])),
    [branches],
  )
  const positions = useMemo(
    () => Object.fromEntries(layout.nodes.map((node) => [node.id, node])),
    [layout.nodes],
  )

  const focusRoot = () => {
    const viewport = viewportRef.current
    const root = layout.nodes.find((node) => node.id === rootId)
    if (!viewport || !root) return
    const nextScale = viewport.clientWidth < 700 ? 0.78 : 0.92
    setScale(nextScale)
    setOffset({
      x: viewport.clientWidth / 2 - (root.x + NODE_W / 2) * nextScale,
      y: viewport.clientHeight * 0.58 - (root.y + NODE_H / 2) * nextScale,
    })
  }

  const fitView = () => {
    const viewport = viewportRef.current
    if (!viewport) return
    const nextScale = Math.min(
      1,
      Math.max(0.22, Math.min((viewport.clientWidth - 24) / layout.width, (viewport.clientHeight - 24) / layout.height)),
    )
    setScale(nextScale)
    setOffset({
      x: (viewport.clientWidth - layout.width * nextScale) / 2,
      y: Math.max(12, (viewport.clientHeight - layout.height * nextScale) / 2),
    })
  }

  useEffect(() => {
    const frame = requestAnimationFrame(() => focusRoot())
    return () => cancelAnimationFrame(frame)
    // Center the opening view on the root person once layout is ready.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [layout.width, layout.height, rootId])

  const matches = query.trim()
    ? people.filter((person) =>
        `${person.displayName} ${person.shortName} ${person.maidenName} ${person.role}`
          .includes(query.trim()),
      )
    : []

  return (
    <section className="tree-section">
      <div className="tree-toolbar">
        <div className="legend">
          {branches.map((branch) => (
            <span key={branch.id} className="legend-item">
              <i style={{ background: branch.color }} />
              {branch.label}
            </span>
          ))}
          <span className="legend-item martyr">הי״ד</span>
          <span className="legend-item living">תבדלח״א</span>
          <span className="legend-item deceased">ז״ל</span>
        </div>
        <div className="toolbar-controls">
          <label className="search-field">
            <span>חיפוש בעץ</span>
            <input
              value={query}
              onChange={(event) => setQuery(event.target.value)}
              placeholder="שם או תפקיד"
            />
          </label>
          <button type="button" className="ghost-btn" onClick={() => setScale((value) => Math.min(1.8, value + 0.12))}>
            התקרבות
          </button>
          <button type="button" className="ghost-btn" onClick={() => setScale((value) => Math.max(0.25, value - 0.12))}>
            התרחקות
          </button>
          <button type="button" className="ghost-btn" onClick={focusRoot}>
            חזרה לסבתא רחל
          </button>
          <button type="button" className="ghost-btn" onClick={fitView}>
            הצגת העץ כולו
          </button>
          {editMode && (
            <button type="button" className="primary-btn" onClick={onAddPerson}>
              הוספת אדם
            </button>
          )}
        </div>
      </div>

      {matches.length > 0 && (
        <div className="search-results">
          {matches.map((person) => (
            <button key={person.id} type="button" onClick={() => onSelect(person.id)}>
              {person.displayName}
            </button>
          ))}
        </div>
      )}

      <div
        ref={viewportRef}
        className="tree-viewport"
        onWheel={(event) => {
          event.preventDefault()
          const delta = event.deltaY > 0 ? -0.08 : 0.08
          setScale((value) => Math.min(1.8, Math.max(0.25, value + delta)))
        }}
        onPointerDown={(event) => {
          if ((event.target as HTMLElement).closest('.tree-node')) return
          drag.current = { x: event.clientX, y: event.clientY, ox: offset.x, oy: offset.y }
          ;(event.currentTarget as HTMLElement).setPointerCapture(event.pointerId)
        }}
        onPointerMove={(event) => {
          if (!drag.current) return
          setOffset({
            x: drag.current.ox + (event.clientX - drag.current.x),
            y: drag.current.oy + (event.clientY - drag.current.y),
          })
        }}
        onPointerUp={() => {
          drag.current = null
        }}
      >
        <div
          className="tree-canvas"
          style={{
            width: layout.width,
            height: layout.height,
            transform: `translate(${offset.x}px, ${offset.y}px) scale(${scale})`,
          }}
        >
          <svg className="tree-lines" width={layout.width} height={layout.height}>
            {people.flatMap((person) => {
              const child = positions[person.id]
              if (!child) return []
              return [...person.parentIds, ...person.stepParentIds].map((parentId) => {
                const parent = positions[parentId]
                if (!parent) return null
                const x1 = parent.x + NODE_W / 2
                const y1 = parent.y + NODE_H
                const x2 = child.x + NODE_W / 2
                const y2 = child.y
                const mid = (y1 + y2) / 2
                const dashed = person.stepParentIds.includes(parentId)
                return (
                  <path
                    key={`${parentId}-${person.id}-${dashed ? 'step' : 'parent'}`}
                    d={`M ${x1} ${y1} C ${x1} ${mid}, ${x2} ${mid}, ${x2} ${y2}`}
                    className={dashed ? 'link step' : 'link'}
                  />
                )
              })
            })}
            {people.flatMap((person) =>
              person.spouseIds
                .filter((spouseId) => person.id < spouseId)
                .map((spouseId) => {
                  const a = positions[person.id]
                  const b = positions[spouseId]
                  if (!a || !b) return null
                  return (
                    <line
                      key={`spouse-${person.id}-${spouseId}`}
                      x1={a.x + NODE_W / 2}
                      y1={a.y + NODE_H / 2}
                      x2={b.x + NODE_W / 2}
                      y2={b.y + NODE_H / 2}
                      className="link spouse"
                    />
                  )
                }),
            )}
          </svg>
          {layout.nodes.map((node) => {
            const person = byId[node.id]
            if (!person) return null
            return (
              <button
                key={person.id}
                type="button"
                className={`tree-node status-${person.status} ${person.id === rootId ? 'root' : ''}`}
                style={{
                  left: node.x,
                  top: node.y,
                  width: NODE_W,
                  height: NODE_H,
                  borderColor: branchColor[person.branch] || '#2c3d55',
                }}
                onClick={() => onSelect(person.id)}
              >
                <span className="node-branch" style={{ background: branchColor[person.branch] }} />
                <strong>{person.shortName}</strong>
                <em>{statusLabel(person) || person.role}</em>
              </button>
            )
          })}
        </div>
      </div>
      <p className="tree-hint">גררו להזזה, גללו לשינוי קנה המידה, ולחצו על אדם לפתיחת כרטיס מלא. קו מקווקו מסמן קשר של הורות חורגת.</p>
    </section>
  )
}
