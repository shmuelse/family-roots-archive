import { useEffect, useState } from 'react'
import type { Branch, FamilyData, Person } from '../types'
import { assetUrl } from '../lib/assets'
import { childrenOf, emptyPerson, imageCredit, isDocumentScanSrc, peopleById, siblingsOf, slugifyId, statusLabel } from '../lib/family'
import { BidiText } from './BidiText'

interface PersonDrawerProps {
  data: FamilyData
  personId: string | null
  creating: boolean
  editMode: boolean
  onClose: () => void
  onOpenPerson: (id: string) => void
  onOpenImage: (image: {
    src: string
    caption: string
    credit?: string
    transcription?: string
    pencilNote?: string
    description?: string
  }) => void
  onSavePerson: (person: Person) => void
  onDeletePerson: (id: string) => void
  onConnect: (fromId: string, toId: string, kind: 'parent' | 'child' | 'spouse' | 'sibling') => void
}

export function PersonDrawer({
  data,
  personId,
  creating,
  editMode,
  onClose,
  onOpenPerson,
  onOpenImage,
  onSavePerson,
  onDeletePerson,
  onConnect,
}: PersonDrawerProps) {
  const existing = data.people.find((person) => person.id === personId) || null
  const [draft, setDraft] = useState<Person | null>(creating ? emptyPerson(slugifyId('אדם')) : existing)
  const [connectTo, setConnectTo] = useState('')
  const [connectKind, setConnectKind] = useState<'parent' | 'child' | 'spouse' | 'sibling'>('parent')
  const byId = peopleById(data.people)

  useEffect(() => {
    setDraft(creating ? emptyPerson(slugifyId('אדם')) : existing)
    // Reset the draft only when the opened person or create-mode changes.
    // eslint-disable-next-line react-hooks/exhaustive-deps
  }, [creating, personId])

  useEffect(() => {
    const previous = document.body.style.overflow
    document.body.style.overflow = 'hidden'
    return () => {
      document.body.style.overflow = previous
    }
  }, [])

  if (!draft) return null

  const update = (patch: Partial<Person>) => setDraft({ ...draft, ...patch })

  return (
    <aside className="drawer" role="dialog" aria-modal="true" aria-labelledby="person-title">
      <div className="drawer-head">
        <div>
          <p className="eyebrow">{draft.role || 'כרטיס אדם'}</p>
          <h2 id="person-title">{draft.displayName || 'אדם חדש'}</h2>
          {statusLabel(draft) && <span className={`status-pill status-${draft.status}`}>{statusLabel(draft)}</span>}
        </div>
        <button type="button" className="ghost-btn drawer-close" onClick={onClose}>
          סגירה
        </button>
      </div>

      {editMode ? (
        <form
          className="edit-form"
          onSubmit={(event) => {
            event.preventDefault()
            onSavePerson({
              ...draft,
              shortName: draft.shortName || draft.displayName,
            })
          }}
        >
          <label>שם מלא<input value={draft.displayName} onChange={(e) => update({ displayName: e.target.value })} required /></label>
          <label>שם קצר<input value={draft.shortName} onChange={(e) => update({ shortName: e.target.value })} /></label>
          <label>שם נעורים<input value={draft.maidenName} onChange={(e) => update({ maidenName: e.target.value })} /></label>
          <label>תפקיד / קרבה<input value={draft.role} onChange={(e) => update({ role: e.target.value })} /></label>
          <label>ענף
            <select value={draft.branch} onChange={(e) => update({ branch: e.target.value })}>
              {data.branches.map((branch: Branch) => (
                <option key={branch.id} value={branch.id}>{branch.label}</option>
              ))}
            </select>
          </label>
          <label>סטטוס
            <select
              value={draft.status}
              onChange={(e) => {
                const status = e.target.value as Person['status']
                const honorific = status === 'living' ? 'תבדלח״א' : status === 'martyr' ? 'הי״ד' : status === 'deceased' ? 'ז״ל' : ''
                update({ status, honorific })
              }}
            >
              <option value="living">חיים (תבדלח״א)</option>
              <option value="deceased">נפטרו (ז״ל)</option>
              <option value="martyr">נספו בשואה (הי״ד)</option>
              <option value="unknown">לא צוין</option>
            </select>
          </label>
          <label>שנת לידה<input value={draft.birthYear} onChange={(e) => update({ birthYear: e.target.value })} /></label>
          <label>מקום לידה<input value={draft.birthPlace} onChange={(e) => update({ birthPlace: e.target.value })} /></label>
          <label>פטירה עברית<input value={draft.deathHebrew} onChange={(e) => update({ deathHebrew: e.target.value })} /></label>
          <label>פטירה לועזית<input value={draft.deathGregorian} onChange={(e) => update({ deathGregorian: e.target.value })} /></label>
          <label>מקום פטירה<input value={draft.deathPlace} onChange={(e) => update({ deathPlace: e.target.value })} /></label>
          <label>מקום קבורה<input value={draft.burial} onChange={(e) => update({ burial: e.target.value })} /></label>
          <label>עיסוק<input value={draft.occupation} onChange={(e) => update({ occupation: e.target.value })} /></label>
          <label>מגורים<input value={draft.residence} onChange={(e) => update({ residence: e.target.value })} /></label>
          <label>ביוגרפיה<textarea value={draft.bio} onChange={(e) => update({ bio: e.target.value })} rows={5} /></label>
          <label>הערות<textarea value={draft.notes} onChange={(e) => update({ notes: e.target.value })} rows={3} /></label>
          <label>נוסח מצבה<textarea value={draft.gravestoneInscription} onChange={(e) => update({ gravestoneInscription: e.target.value })} rows={4} /></label>
          <label>קישורי מקור (שורה לכל קישור: תווית | כתובת)
            <textarea
              rows={3}
              value={draft.sources.map((source) => `${source.label} | ${source.url}`).join('\n')}
              onChange={(e) =>
                update({
                  sources: e.target.value
                    .split('\n')
                    .map((line) => line.trim())
                    .filter(Boolean)
                    .map((line) => {
                      const [label, url] = line.split('|').map((part) => part.trim())
                      return { label: label || url, url: url || label }
                    }),
                })
              }
            />
          </label>
          <div className="form-actions">
            <button type="submit" className="primary-btn">שמירת כרטיס</button>
            {!creating && (
              <button
                type="button"
                className="danger-btn"
                onClick={() => {
                  if (window.confirm(`למחוק את ${draft.displayName} ואת כל קשריו בעץ?`)) {
                    onDeletePerson(draft.id)
                  }
                }}
              >
                מחיקה
              </button>
            )}
          </div>
        </form>
      ) : (
        <div className="person-body">
          {draft.images.length > 0 && (
            <div className="drawer-images">
              {draft.images.map((image) => {
                const credit = imageCredit(image)
                const featured = Boolean(
                  (draft.portrait && image.src === draft.portrait) ||
                  (!draft.portrait && image.src.includes('gravestone')),
                )
                return (
                  <button
                    key={image.src}
                    type="button"
                    className={featured ? 'drawer-portrait' : undefined}
                    onClick={() => onOpenImage({ ...image, credit })}
                  >
                    <img src={assetUrl(image.src)} alt={image.caption} />
                    <span><BidiText text={image.caption} /></span>
                    {image.description && <span className="image-transcription"><BidiText text={image.description} /></span>}
                    {image.src.includes('duma-') && <span className="image-pencil-note">לחצו על הסריקה כדי להגדיל ולקרוא את השורות ברוסית</span>}
                    {image.src.includes('palestine-gazette') && <span className="image-pencil-note">לחצו על הסריקה כדי להגדיל ולקרוא את שורת שינוי השם</span>}
                    {isDocumentScanSrc(image.src) && !image.src.includes('duma-') && !image.src.includes('palestine-gazette') && (
                      <span className="image-pencil-note">לחצו על הסריקה כדי להגדיל ולקרוא את הרשומה</span>
                    )}
                    {image.transcription && <span className="image-transcription"><BidiText text={image.transcription} /></span>}
                    {image.pencilNote && <span className="image-pencil-note">הערת עיפרון: {image.pencilNote}</span>}
                    {credit && <span className="image-credit">{credit}</span>}
                  </button>
                )
              })}
            </div>
          )}
          {draft.maidenName && <p><strong>שם נעורים:</strong> {draft.maidenName}</p>}
          {(draft.birthYear || draft.birthPlace) && (
            <p><strong>לידה:</strong> <BidiText text={[draft.birthYear, draft.birthPlace].filter(Boolean).join(', ')} /></p>
          )}
          {(draft.deathHebrew || draft.deathGregorian || draft.deathPlace) && (
            <p><strong>פטירה:</strong> <BidiText text={[draft.deathHebrew, draft.deathGregorian, draft.deathPlace].filter(Boolean).join(' · ')} /></p>
          )}
          {draft.burial && <p><strong>קבורה:</strong> <BidiText text={draft.burial} /></p>}
          {draft.occupation && <p><strong>עיסוק:</strong> {draft.occupation}</p>}
          {draft.residence && <p><strong>מגורים:</strong> {draft.residence}</p>}
          <p className="bio"><BidiText text={draft.bio} /></p>
          {draft.notes && <p className="notes"><BidiText text={draft.notes} /></p>}
          {draft.gravestoneInscription && (
            <blockquote className="inscription" dir="auto"><BidiText text={draft.gravestoneInscription} /></blockquote>
          )}
          <RelationLinks
            label="הורים"
            ids={draft.parentIds}
            byId={byId}
            onOpenPerson={onOpenPerson}
          />
          <RelationLinks
            label="הורים חורגים"
            ids={draft.stepParentIds}
            byId={byId}
            onOpenPerson={onOpenPerson}
          />
          <RelationLinks
            label="בני זוג"
            ids={draft.spouseIds}
            byId={byId}
            onOpenPerson={onOpenPerson}
          />
          <RelationLinks
            label="אחים ואחיות"
            ids={siblingsOf(data.people, draft).map((person) => person.id)}
            byId={byId}
            onOpenPerson={onOpenPerson}
          />
          <RelationLinks
            label="ילדים"
            ids={childrenOf(data.people, draft.id).map((person) => person.id)}
            byId={byId}
            onOpenPerson={onOpenPerson}
          />
          {draft.sources.length > 0 && (
            <ul className="source-list">
              {draft.sources.map((source) => (
                <li key={source.url}>
                  <a href={source.url} target="_blank" rel="noreferrer">{source.label}</a>
                </li>
              ))}
            </ul>
          )}
        </div>
      )}

      {editMode && !creating && (
        <div className="connect-box">
          <h3>חיבור לאדם קיים</h3>
          <select value={connectTo} onChange={(e) => setConnectTo(e.target.value)}>
            <option value="">בחרו אדם</option>
            {data.people.filter((person) => person.id !== draft.id).map((person) => (
              <option key={person.id} value={person.id}>{person.displayName}</option>
            ))}
          </select>
          <select value={connectKind} onChange={(e) => setConnectKind(e.target.value as typeof connectKind)}>
            <option value="parent">האדם הנבחר הוא הורה של כרטיס זה</option>
            <option value="child">האדם הנבחר הוא ילד של כרטיס זה</option>
            <option value="spouse">בן או בת זוג</option>
            <option value="sibling">אח או אחות</option>
          </select>
          <button
            type="button"
            className="ghost-btn"
            disabled={!connectTo}
            onClick={() => onConnect(draft.id, connectTo, connectKind)}
          >
            יצירת קשר
          </button>
        </div>
      )}
    </aside>
  )
}

function RelationLinks({
  label,
  ids,
  byId,
  onOpenPerson,
}: {
  label: string
  ids: string[]
  byId: Record<string, Person>
  onOpenPerson: (id: string) => void
}) {
  if (ids.length === 0) return null
  return (
    <div className="drawer-relations">
      <strong>{label}:</strong>
      <div>
        {ids.map((id) => (
          <button key={id} type="button" className="relation-chip-btn" onClick={() => onOpenPerson(id)}>
            {byId[id]?.shortName || id}
          </button>
        ))}
      </div>
    </div>
  )
}
