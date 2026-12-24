import { useMemo, useState } from 'react'
import type { Branch, Person } from '../types'
import { assetUrl } from '../lib/assets'
import { assignGenerations, generationLabel } from '../lib/layout'
import {
  childrenOf,
  peopleById,
  isGravestoneSrc,
  personPortraitCredit,
  personSearchText,
  personTreePhoto,
  siblingsOf,
  statusLabel,
} from '../lib/family'

interface GenerationalTreeProps {
  people: Person[]
  branches: Branch[]
  rootId: string
  editMode: boolean
  query: string
  branchFilter: string
  onSelect: (id: string) => void
  onAddPerson: () => void
  onResetFilters: () => void
}

interface TreeSection {
  id: string
  title: string
  hint: string
  people: Person[]
  defaultOpen: boolean
}

function uniquePeople(list: Person[]): Person[] {
  const seen = new Set<string>()
  return list.filter((person) => {
    if (seen.has(person.id)) return false
    seen.add(person.id)
    return true
  })
}

function relatedByIds(byId: Record<string, Person>, ids: string[]): Person[] {
  return ids.map((id) => byId[id]).filter((person): person is Person => Boolean(person))
}

export function GenerationalTree({
  people,
  branches,
  rootId,
  editMode,
  query,
  branchFilter,
  onSelect,
  onAddPerson,
  onResetFilters,
}: GenerationalTreeProps) {
  const byId = useMemo(() => peopleById(people), [people])
  const branchColor = useMemo(
    () => Object.fromEntries(branches.map((branch) => [branch.id, branch.color])),
    [branches],
  )
  const branchLabel = useMemo(
    () => Object.fromEntries(branches.map((branch) => [branch.id, branch.label])),
    [branches],
  )

  const sections = useMemo(() => {
    const root = byId[rootId]
    const generations = assignGenerations(people, rootId)
    const rootSiblings = root ? siblingsOf(people, root) : []
    const parents = root ? relatedByIds(byId, [...root.parentIds, ...root.stepParentIds]) : []
    const grandparentIds = parents.flatMap((person) => [...person.parentIds, ...person.stepParentIds])
    const grandparents = uniquePeople(relatedByIds(byId, grandparentIds))
    const greatIds = grandparents.flatMap((person) => [...person.parentIds, ...person.stepParentIds])
    const greatGrandparents = uniquePeople(relatedByIds(byId, greatIds))
    const olderGenerations: Person[] = []
    const olderSeen = new Set(
      [root, ...rootSiblings, ...parents, ...grandparents, ...greatGrandparents]
        .filter((person): person is Person => Boolean(person))
        .map((person) => person.id),
    )
    let ancestorFrontier = greatGrandparents
    while (ancestorFrontier.length > 0) {
      const nextIds = ancestorFrontier.flatMap((person) => [...person.parentIds, ...person.stepParentIds])
      const next = uniquePeople(relatedByIds(byId, nextIds)).filter((person) => !olderSeen.has(person.id))
      if (next.length === 0) break
      olderGenerations.push(...next)
      next.forEach((person) => olderSeen.add(person.id))
      ancestorFrontier = next
    }
    const coreIds = new Set(
      [root, ...rootSiblings, ...parents, ...grandparents, ...greatGrandparents, ...olderGenerations]
        .filter((person): person is Person => Boolean(person))
        .map((person) => person.id),
    )
    const collateral = people.filter((person) => !coreIds.has(person.id))
    const collateralByBranch = branches
      .map((branch) => ({
        branch,
        people: collateral
          .filter((person) => person.branch === branch.id)
          .sort((a, b) => (generations[b.id] ?? 0) - (generations[a.id] ?? 0) || a.shortName.localeCompare(b.shortName, 'he')),
      }))
      .filter((group) => group.people.length > 0)

    const built: TreeSection[] = [
      {
        id: 'root',
        title: 'דור השורש — סבתא רחל סגל ואחותה זלדה (זיווה)',
        hint: 'העץ נפתח מכאן',
        people: uniquePeople([root, ...rootSiblings].filter((person): person is Person => Boolean(person))),
        defaultOpen: true,
      },
      {
        id: 'parents',
        title: 'הורי סבתא רחל — הרב צבי מאיר והרבנית דובה בן-אריה',
        hint: 'דור ההורים',
        people: parents,
        defaultOpen: true,
      },
      {
        id: 'grandparents',
        title: 'סבים וסבתות — פרוסטקוב / שפירא / שלוסברג',
        hint: 'דור הסבים',
        people: grandparents,
        defaultOpen: true,
      },
      {
        id: 'great',
        title: generationLabel(3),
        hint: 'הורי הסבים והסבתות, כולל יוסל (יסאל) בן מאיר פרוסטק',
        people: greatGrandparents,
        defaultOpen: true,
      },
      ...[...new Set(olderGenerations.map((person) => generations[person.id] ?? 4))]
        .sort((a, b) => a - b)
        .map((gen) => ({
          id: `older-${gen}`,
          title: generationLabel(gen),
          hint: 'דורות שקדמו לסבא רבא, עד יוסל פרוסטק הראשון משומיאץ׳',
          people: olderGenerations.filter((person) => (generations[person.id] ?? 4) === gen),
          defaultOpen: true,
        })),
      ...collateralByBranch.map((group) => ({
        id: `branch-${group.branch.id}`,
        title: `ענף ${group.branch.label}`,
        hint: 'ענף צדדי',
        people: group.people,
        defaultOpen: false,
      })),
    ]

    const leftover = collateral.filter(
      (person) => !branches.some((branch) => branch.id === person.branch),
    )
    if (leftover.length > 0) {
      built.push({
        id: 'other',
        title: 'קרובים נוספים',
        hint: 'כרטיסים שנוספו לעץ',
        people: leftover,
        defaultOpen: false,
      })
    }

    return built.filter((section) => section.people.length > 0)
  }, [branches, byId, people, rootId])

  const [openSections, setOpenSections] = useState<Record<string, boolean>>(() =>
    Object.fromEntries(sections.map((section) => [section.id, section.defaultOpen])),
  )
  const [highlightId, setHighlightId] = useState<string | null>(null)

  const needle = query.trim()
  const visibleSections = sections
    .map((section) => ({
      ...section,
      people: section.people.filter((person) => {
        const matchesBranch = branchFilter === 'all' || person.branch === branchFilter
        const matchesQuery = !needle || personSearchText(person).includes(needle)
        return matchesBranch && matchesQuery
      }),
    }))
    .filter((section) => section.people.length > 0)

  const jumpTo = (id: string) => {
    onResetFilters()
    const section = sections.find((item) => item.people.some((person) => person.id === id))
    if (section) {
      setOpenSections((current) => ({ ...current, [section.id]: true }))
    }
    setHighlightId(id)
    window.setTimeout(() => {
      document.getElementById(`person-card-${id}`)?.scrollIntoView({ behavior: 'smooth', block: 'center' })
    }, 40)
    window.setTimeout(() => setHighlightId((current) => (current === id ? null : current)), 1800)
  }

  return (
    <div className="generation-view">
      {editMode && (
        <div className="generation-edit-row">
          <button type="button" className="primary-btn" onClick={onAddPerson}>
            הוספת אדם
          </button>
        </div>
      )}

      {visibleSections.length === 0 && (
        <p className="generation-empty">לא נמצאו כרטיסים התואמים לחיפוש או לענף שנבחר.</p>
      )}

      {visibleSections.map((section) => {
        const searching = Boolean(needle) || branchFilter !== 'all'
        const open = searching ? true : (openSections[section.id] ?? section.defaultOpen)
        return (
          <section key={section.id} className="generation-block">
            <button
              type="button"
              className="generation-toggle"
              aria-expanded={open}
              onClick={() =>
                setOpenSections((current) => ({
                  ...current,
                  [section.id]: !open,
                }))
              }
            >
              <span>
                <strong>{section.title}</strong>
                <em>{section.hint} · {section.people.length} כרטיסים</em>
              </span>
              <i aria-hidden="true">{open ? '−' : '+'}</i>
            </button>

            {open && (
              <div className="generation-cards">
                {section.people.map((person) => (
                  <PersonCard
                    key={person.id}
                    person={person}
                    people={people}
                    byId={byId}
                    color={branchColor[person.branch] || '#2c3d55'}
                    branchName={branchLabel[person.branch] || person.branch}
                    highlighted={highlightId === person.id}
                    isRoot={person.id === rootId}
                    onSelect={onSelect}
                    onJump={jumpTo}
                  />
                ))}
              </div>
            )}
          </section>
        )
      })}
    </div>
  )
}

interface PersonCardProps {
  person: Person
  people: Person[]
  byId: Record<string, Person>
  color: string
  branchName: string
  highlighted: boolean
  isRoot: boolean
  onSelect: (id: string) => void
  onJump: (id: string) => void
}

function PersonCard({
  person,
  people,
  byId,
  color,
  branchName,
  highlighted,
  isRoot,
  onSelect,
  onJump,
}: PersonCardProps) {
  const parents = relatedByIds(byId, [...person.parentIds, ...person.stepParentIds])
  const spouses = relatedByIds(byId, person.spouseIds)
  const siblings = siblingsOf(people, person)
  const children = childrenOf(people, person.id)
  const dates = [person.birthYear, person.birthPlace].filter(Boolean).join(', ')
  const death = [person.deathHebrew || person.deathGregorian, person.deathPlace].filter(Boolean).join(' · ')
  const portraitCredit = personPortraitCredit(person)
  const treePhoto = personTreePhoto(person)

  return (
    <article
      id={`person-card-${person.id}`}
      className={`person-card status-${person.status} ${isRoot ? 'root' : ''} ${highlighted ? 'highlight' : ''}`}
    >
      <button type="button" className="person-card-main" onClick={() => onSelect(person.id)}>
        <span className="person-card-accent" style={{ background: color }} />
        {treePhoto && (
          <img
            className={`person-card-portrait${isGravestoneSrc(treePhoto) ? ' is-gravestone' : ''}`}
            src={assetUrl(treePhoto)}
            alt=""
          />
        )}
        <span className="person-card-copy">
          <span className="person-card-kicker">
            <i style={{ background: color }} />
            {branchName}
          </span>
          <strong>{person.displayName}</strong>
          <span className="person-card-role">{person.role}</span>
          {(dates || death) && (
            <span className="person-card-meta">
              {dates && <span>לידה: {dates}</span>}
              {death && <span>פטירה: {death}</span>}
            </span>
          )}
          {portraitCredit && (
            <span className="person-card-portrait-credit">{portraitCredit}</span>
          )}
        </span>
        {statusLabel(person) && (
          <span className={`status-pill status-${person.status}`}>{statusLabel(person)}</span>
        )}
      </button>

      <div className="relation-groups">
        <RelationGroup label="הורים" people={parents} onJump={onJump} onSelect={onSelect} />
        <RelationGroup label="בן/בת זוג" people={spouses} onJump={onJump} onSelect={onSelect} />
        <RelationGroup label="אחים/אחיות" people={siblings} onJump={onJump} onSelect={onSelect} />
        <RelationGroup label="ילדים" people={children} onJump={onJump} onSelect={onSelect} />
      </div>
    </article>
  )
}

function RelationGroup({
  label,
  people,
  onJump,
  onSelect,
}: {
  label: string
  people: Person[]
  onJump: (id: string) => void
  onSelect: (id: string) => void
}) {
  if (people.length === 0) return null
  return (
    <div className="relation-group">
      <span>{label}</span>
      <div>
        {people.map((person) => (
          <span key={person.id} className="relation-chip">
            <button type="button" onClick={() => onJump(person.id)}>
              {person.shortName}
            </button>
            <button
              type="button"
              className="relation-open"
              aria-label={`פתיחת הכרטיס של ${person.shortName}`}
              onClick={() => onSelect(person.id)}
            >
              כרטיס
            </button>
          </span>
        ))}
      </div>
    </div>
  )
}
