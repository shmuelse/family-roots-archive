import { useEffect, useMemo, useRef, useState } from 'react'
import type { Branch, Person } from '../types'
import { generationLabel, layoutTree, NODE_H, NODE_W, peopleReachableFromRoot } from '../lib/layout'
import { assetUrl } from '../lib/assets'
import {
  dobaStepSideCount,
  isGravestoneSrc,
  peopleById,
  personPortraitCredit,
  personSearchText,
  personTreePhoto,
  statusLabel,
  visibleTreePeople,
} from '../lib/family'
import { GenerationalTree } from './GenerationalTree'

type TreeView = 'generations' | 'canvas'

interface FamilyTreeProps {
  people: Person[]
  branches: Branch[]
  rootId: string
  editMode: boolean
  showDobaStepSide: boolean
  onToggleDobaStepSide: () => void
  onSelect: (id: string) => void
  onAddPerson: () => void
}

function preferredView(): TreeView {
  if (typeof window === 'undefined') return 'canvas'
  return window.innerWidth < 768 ? 'generations' : 'canvas'
}

export function FamilyTree({
  people,
  branches,
  rootId,
  editMode,
  showDobaStepSide,
  onToggleDobaStepSide,
  onSelect,
  onAddPerson,
}: FamilyTreeProps) {
  const [view, setView] = useState<TreeView>(preferredView)
  const [query, setQuery] = useState('')
  const [branchFilter, setBranchFilter] = useState('all')
  const hiddenCount = dobaStepSideCount(people)
  const treePeople = useMemo(
    () => visibleTreePeople(people, showDobaStepSide),
    [people, showDobaStepSide],
  )
  const canvasPeople = useMemo(
    () => peopleReachableFromRoot(treePeople, rootId),
    [treePeople, rootId],
  )
  const visibleBranches = useMemo(
    () => branches.filter((branch) => treePeople.some((person) => person.branch === branch.id)),
    [branches, treePeople],
  )
  const canvasBranches = useMemo(
    () => branches.filter((branch) => canvasPeople.some((person) => person.branch === branch.id)),
    [branches, canvasPeople],
  )
  const toolbarBranches = view === 'canvas' ? canvasBranches : visibleBranches
  const countedPeople = view === 'canvas' ? canvasPeople : treePeople

  const matches = query.trim()
    ? people.filter((person) => personSearchText(person).includes(query.trim()))
    : []
  const creditedPortraits = useMemo(
    () => treePeople.filter((person) => personPortraitCredit(person)),
    [treePeople],
  )

  useEffect(() => {
    if (branchFilter !== 'all' && !toolbarBranches.some((branch) => branch.id === branchFilter)) {
      setBranchFilter('all')
    }
  }, [branchFilter, toolbarBranches])

  return (
    <section className="tree-section">
      <div className="tree-toolbar">
        <div className="view-toggle" role="tablist" aria-label="תצוגת העץ">
          <button
            type="button"
            className={view === 'generations' ? 'tab active' : 'tab'}
            onClick={() => setView('generations')}
          >
            תצוגת דורות
          </button>
          <button
            type="button"
            className={view === 'canvas' ? 'tab active' : 'tab'}
            onClick={() => setView('canvas')}
          >
            מפת עץ גרפית
          </button>
        </div>

        {hiddenCount > 0 && (
          <button
            type="button"
            className={showDobaStepSide ? 'filter-pill step-side-toggle active' : 'filter-pill step-side-toggle'}
            aria-pressed={showDobaStepSide}
            onClick={onToggleDobaStepSide}
          >
            {showDobaStepSide
              ? 'הצד החורג של סבתא דובה מוצג (הסתר)'
              : `הצג צד חורג של סבתא דובה (+${hiddenCount})`}
          </button>
        )}

        <div className="branch-filters" aria-label="סינון לפי ענף">
          <button
            type="button"
            className={branchFilter === 'all' ? 'filter-pill active' : 'filter-pill'}
            onClick={() => setBranchFilter('all')}
          >
            הכל
          </button>
          {toolbarBranches.map((branch) => (
            <button
              key={branch.id}
              type="button"
              className={branchFilter === branch.id ? 'filter-pill active' : 'filter-pill'}
              onClick={() => setBranchFilter(branch.id)}
            >
              <i style={{ background: branch.color }} />
              {branch.label}
            </button>
          ))}
        </div>

        <div className="legend">
          {toolbarBranches.map((branch) => (
            <span key={branch.id} className="legend-item">
              <i style={{ background: branch.color }} />
              {branch.label}
            </span>
          ))}
          <span className="legend-item martyr">הי״ד</span>
          <span className="legend-item living">תבדלח״א</span>
          <span className="legend-item deceased">ז״ל</span>
        </div>

        <label className="search-field">
          <span>חיפוש בעץ</span>
          <input
            value={query}
            onChange={(event) => setQuery(event.target.value)}
            placeholder="שם או עיירה"
          />
        </label>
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

      <p className="tree-people-count">
        {showDobaStepSide || hiddenCount === 0
          ? `${countedPeople.length} כרטיסים בעץ`
          : `${countedPeople.length} כרטיסים בעץ · ${hiddenCount} מהצד החורג של סבתא דובה מוסתרים`}
      </p>

      {creditedPortraits.length > 0 && (
        <p className="tree-portrait-credit">
          {creditedPortraits.map((person) => (
            <span key={person.id}>
              {person.shortName}: {personPortraitCredit(person)}
            </span>
          ))}
        </p>
      )}

      {view === 'generations' ? (
        <GenerationalTree
          people={treePeople}
          branches={visibleBranches}
          rootId={rootId}
          editMode={editMode}
          query={query}
          branchFilter={branchFilter}
          onSelect={onSelect}
          onAddPerson={onAddPerson}
          onResetFilters={() => {
            setQuery('')
            setBranchFilter('all')
          }}
        />
      ) : (
        <GraphicalTree
          people={canvasPeople}
          branches={canvasBranches}
          rootId={rootId}
          editMode={editMode}
          branchFilter={branchFilter}
          onSelect={onSelect}
          onAddPerson={onAddPerson}
        />
      )}
    </section>
  )
}

interface GraphicalTreeProps {
  people: Person[]
  branches: Branch[]
  rootId: string
  editMode: boolean
  branchFilter: string
  onSelect: (id: string) => void
  onAddPerson: () => void
}

function GraphicalTree({
  people,
  branches,
  rootId,
  editMode,
  branchFilter,
  onSelect,
  onAddPerson,
}: GraphicalTreeProps) {
  const viewportRef = useRef<HTMLDivElement>(null)
  const [scale, setScale] = useState(0.72)
  const [offset, setOffset] = useState({ x: 40, y: 20 })
  const scaleRef = useRef(scale)
  const offsetRef = useRef(offset)
  const drag = useRef<{ x: number; y: number; ox: number; oy: number } | null>(null)
  const pointers = useRef(new Map<number, { x: number; y: number }>())
  const pinch = useRef<{ distance: number; scale: number } | null>(null)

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

  useEffect(() => {
    scaleRef.current = scale
  }, [scale])
  useEffect(() => {
    offsetRef.current = offset
  }, [offset])

  const clampScale = (value: number) => Math.min(2.2, Math.max(0.08, value))

  const zoomAt = (nextScale: number, clientX: number, clientY: number) => {
    const viewport = viewportRef.current
    if (!viewport) return
    const rect = viewport.getBoundingClientRect()
    const px = clientX - rect.left
    const py = clientY - rect.top
    const currentScale = scaleRef.current
    const currentOffset = offsetRef.current
    const canvasX = (px - currentOffset.x) / currentScale
    const canvasY = (py - currentOffset.y) / currentScale
    const clamped = clampScale(nextScale)
    const nextOffset = {
      x: px - canvasX * clamped,
      y: py - canvasY * clamped,
    }
    scaleRef.current = clamped
    offsetRef.current = nextOffset
    setScale(clamped)
    setOffset(nextOffset)
  }

  const focusRoot = () => {
    const viewport = viewportRef.current
    const root = layout.nodes.find((node) => node.id === rootId)
    if (!viewport || !root) return
    if (window.innerWidth < 768) {
      viewport.scrollIntoView({ behavior: 'smooth', block: 'center' })
    }
    const mobile = viewport.clientWidth < 768
    const nextScale = mobile ? 1.05 : 0.8
    setScale(nextScale)
    setOffset({
      x: viewport.clientWidth / 2 - (root.x + NODE_W / 2) * nextScale,
      y: viewport.clientHeight * (mobile ? 0.48 : 0.64) - (root.y + NODE_H / 2) * nextScale,
    })
  }

  const fitView = () => {
    const viewport = viewportRef.current
    if (!viewport) return
    viewport.scrollIntoView({ behavior: 'smooth', block: window.innerWidth < 768 ? 'center' : 'nearest' })
    const nextScale = Math.min(
      1,
      Math.max(0.08, Math.min((viewport.clientWidth - 28) / layout.width, (viewport.clientHeight - 28) / layout.height)),
    )
    setScale(nextScale)
    setOffset({
      x: (viewport.clientWidth - layout.width * nextScale) / 2,
      y: Math.max(12, (viewport.clientHeight - layout.height * nextScale) / 2),
    })
  }

  useEffect(() => {
    const frame = requestAnimationFrame(() => {
      focusRoot()
      if (window.innerWidth < 768) {
        viewportRef.current?.scrollIntoView({ behavior: 'smooth', block: 'center' })
      }
    })
    return () => cancelAnimationFrame(frame)
    // Center the opening view on the root person once layout is ready.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [layout.width, layout.height, rootId])

  const pointerDistance = () => {
    const points = [...pointers.current.values()]
    if (points.length < 2) return 0
    return Math.hypot(points[0].x - points[1].x, points[0].y - points[1].y)
  }

  const pointerCenter = () => {
    const points = [...pointers.current.values()]
    return {
      x: (points[0].x + points[1].x) / 2,
      y: (points[0].y + points[1].y) / 2,
    }
  }

  return (
    <>
      <div className="toolbar-controls canvas-controls">
        <button type="button" className="ghost-btn" onClick={() => setScale((value) => clampScale(value + 0.12))}>
          התקרבות
        </button>
        <button type="button" className="ghost-btn" onClick={() => setScale((value) => clampScale(value - 0.12))}>
          התרחקות
        </button>
        <button type="button" className="ghost-btn" onClick={focusRoot}>
          מרכז על סבתא רחל
        </button>
        <button type="button" className="ghost-btn" onClick={fitView}>
          התאם למסך
        </button>
        {editMode && (
          <button type="button" className="primary-btn" onClick={onAddPerson}>
            הוספת אדם
          </button>
        )}
      </div>

      <div
        ref={viewportRef}
        className="tree-viewport"
        onWheel={(event) => {
          event.preventDefault()
          const delta = event.deltaY > 0 ? -0.08 : 0.08
          zoomAt(scaleRef.current + delta, event.clientX, event.clientY)
        }}
        onPointerDown={(event) => {
          pointers.current.set(event.pointerId, { x: event.clientX, y: event.clientY })
          if (pointers.current.size === 2) {
            drag.current = null
            pinch.current = { distance: pointerDistance(), scale: scaleRef.current }
            ;(event.currentTarget as HTMLElement).setPointerCapture(event.pointerId)
            return
          }
          if ((event.target as HTMLElement).closest('.tree-node')) return
          ;(event.currentTarget as HTMLElement).setPointerCapture(event.pointerId)
          drag.current = {
            x: event.clientX,
            y: event.clientY,
            ox: offsetRef.current.x,
            oy: offsetRef.current.y,
          }
        }}
        onPointerMove={(event) => {
          if (pointers.current.has(event.pointerId)) {
            pointers.current.set(event.pointerId, { x: event.clientX, y: event.clientY })
          }
          if (pinch.current && pointers.current.size >= 2) {
            const distance = pointerDistance()
            if (!distance || !pinch.current.distance) return
            const center = pointerCenter()
            zoomAt(pinch.current.scale * (distance / pinch.current.distance), center.x, center.y)
            return
          }
          if (!drag.current) return
          setOffset({
            x: drag.current.ox + (event.clientX - drag.current.x),
            y: drag.current.oy + (event.clientY - drag.current.y),
          })
        }}
        onPointerUp={(event) => {
          pointers.current.delete(event.pointerId)
          if (pointers.current.size < 2) pinch.current = null
          if (pointers.current.size === 0) drag.current = null
        }}
        onPointerCancel={(event) => {
          pointers.current.delete(event.pointerId)
          pinch.current = null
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
          {layout.generations.map((generation) => {
            const rowNodes = layout.nodes.filter((node) => node.generation === generation)
            if (rowNodes.length === 0) return null
            const top = Math.min(...rowNodes.map((node) => node.y))
            return (
              <div
                key={`generation-${generation}`}
                className="tree-gen-label"
                style={{ top: Math.max(10, top - 34), left: '50%', transform: 'translateX(-50%)' }}
              >
                {generationLabel(generation)}
              </div>
            )
          })}
          {layout.nodes.map((node) => {
            const person = byId[node.id]
            if (!person) return null
            const dimmed = branchFilter !== 'all' && person.branch !== branchFilter
            const portraitCredit = personPortraitCredit(person)
            const treePhoto = personTreePhoto(person)
            return (
              <button
                key={person.id}
                type="button"
                className={`tree-node status-${person.status} ${person.id === rootId ? 'root' : ''} ${dimmed ? 'dimmed' : ''} ${treePhoto ? 'has-portrait' : ''} ${portraitCredit ? 'has-portrait-credit' : ''}`}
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
                {treePhoto && (
                  <img
                    className={`tree-node-portrait${isGravestoneSrc(treePhoto) ? ' is-gravestone' : ''}`}
                    src={assetUrl(treePhoto)}
                    alt=""
                  />
                )}
                <strong>{person.shortName}</strong>
                <em>{statusLabel(person) || person.role}</em>
                {portraitCredit && (
                  <span className="tree-node-portrait-credit">{portraitCredit}</span>
                )}
              </button>
            )
          })}
        </div>
      </div>
      <p className="tree-hint">
        בטלפון: גררו באצבע להזזה, צבטו לשינוי קנה המידה, ולחצו על אדם לפתיחת כרטיס מלא. קו מקווקו מסמן קשר של הורות חורגת.
      </p>
    </>
  )
}
