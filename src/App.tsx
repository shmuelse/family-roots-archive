import { useEffect, useMemo, useState } from 'react'
import type { FamilyData, Person, SectionId } from './types'
import { dataUrl } from './lib/assets'
import { connectPeople, isDobaStepSide, removePerson, syncFamilyData } from './lib/family'
import {
  clearToken,
  readStoredToken,
  fetchFamilyFileSha,
  saveFamilyJson,
  storeToken,
  verifyPushAccess,
} from './lib/github'
import { Header } from './components/Header'
import { FamilyTree } from './components/FamilyTree'
import { PersonDrawer } from './components/PersonDrawer'
import { YadVashemSection } from './components/YadVashemSection'
import { ArchiveSection } from './components/ArchiveSection'
import { ResearchSection } from './components/ResearchSection'
import { EditModal } from './components/EditModal'
import { Lightbox } from './components/Lightbox'
import { InstallBanner } from './components/InstallBanner'
import { RootsResearchPage } from './pages/RootsResearchPage'
import { ROOTS_RESEARCH_TITLE, readSectionFromLocation, writeSectionHash } from './lib/routing'

export default function App() {
  const [data, setData] = useState<FamilyData | null>(null)
  const [loadError, setLoadError] = useState('')
  const [section, setSection] = useState<SectionId>(() => readSectionFromLocation())
  const [selectedId, setSelectedId] = useState<string | null>(null)
  const [creating, setCreating] = useState(false)
  const [lightbox, setLightbox] = useState<{
    src: string
    caption: string
    credit?: string
    transcription?: string
    pencilNote?: string
    description?: string
  } | null>(null)
  const [editOpen, setEditOpen] = useState(false)
  const [editMode, setEditMode] = useState(false)
  const [editorName, setEditorName] = useState('')
  const [token, setToken] = useState('')
  const [authBusy, setAuthBusy] = useState(false)
  const [authError, setAuthError] = useState('')
  const [saveMessage, setSaveMessage] = useState('')
  const [dirty, setDirty] = useState(false)
  const [baseSha, setBaseSha] = useState('')
  const [showDobaStepSide, setShowDobaStepSide] = useState(false)

  useEffect(() => {
    fetch(dataUrl())
      .then((response) => {
        if (!response.ok) throw new Error('לא ניתן לטעון את נתוני העץ.')
        return response.json() as Promise<FamilyData>
      })
      .then((payload) => {
        setData(payload)
        document.title = readSectionFromLocation() === 'roots-research'
          ? ROOTS_RESEARCH_TITLE
          : payload.meta.title
      })
      .catch((error: Error) => setLoadError(error.message))
  }, [])

  useEffect(() => {
    const syncFromHash = () => {
      const next = readSectionFromLocation()
      setSection(next)
      if (data) {
        document.title = next === 'roots-research' ? ROOTS_RESEARCH_TITLE : data.meta.title
      }
    }
    window.addEventListener('hashchange', syncFromHash)
    syncFromHash()
    return () => window.removeEventListener('hashchange', syncFromHash)
  }, [data])

  const goToSection = (next: SectionId) => {
    setSection(next)
    writeSectionHash(next)
    window.scrollTo({ top: 0, behavior: 'auto' })
    if (data) {
      document.title = next === 'roots-research' ? ROOTS_RESEARCH_TITLE : data.meta.title
    }
  }

  useEffect(() => {
    const stored = readStoredToken()
    if (!stored) return
    verifyPushAccess(stored)
      .then(async (auth) => {
        const sha = await fetchFamilyFileSha(stored, 'public/data/family-tree.json')
        setToken(stored)
        setEditorName(auth.login)
        setBaseSha(sha)
        setEditMode(true)
      })
      .catch(() => clearToken())
  }, [])

  const selectedExists = useMemo(
    () => Boolean(data && (creating || data.people.some((person) => person.id === selectedId))),
    [creating, data, selectedId],
  )

  const updateData = (next: FamilyData) => {
    setData(syncFamilyData(next))
    setDirty(true)
    setSaveMessage('')
  }

  const handleAuth = async (nextToken: string, persist: boolean) => {
    setAuthBusy(true)
    setAuthError('')
    try {
      const auth = await verifyPushAccess(nextToken)
      const sha = await fetchFamilyFileSha(nextToken, data?.meta.dataPath || 'public/data/family-tree.json')
      storeToken(nextToken, persist)
      setToken(nextToken)
      setEditorName(auth.login)
      setBaseSha(sha)
      setEditMode(true)
      setEditOpen(false)
    } catch (error) {
      setAuthError(error instanceof Error ? error.message : 'האימות נכשל.')
    } finally {
      setAuthBusy(false)
    }
  }

  const openPerson = (id: string) => {
    setCreating(false)
    setSelectedId(id)
    const person = data?.people.find((item) => item.id === id)
    if (person && isDobaStepSide(person)) setShowDobaStepSide(true)
  }

  const handleSavePerson = (person: Person) => {
    if (!data) return
    const current = data.people.find((item) => item.id === person.id)
    const saved = current
      ? {
          ...person,
          parentIds: current.parentIds,
          spouseIds: current.spouseIds,
          stepParentIds: current.stepParentIds,
          dobaStepSide: current.dobaStepSide,
        }
      : person
    const people = current
      ? data.people.map((item) => (item.id === person.id ? saved : item))
      : [...data.people, saved]
    updateData({ ...data, people })
    setCreating(false)
    setSelectedId(person.id)
  }

  const exportJson = () => {
    if (!data) return
    const blob = new Blob([JSON.stringify(syncFamilyData(data), null, 2)], { type: 'application/json' })
    const url = URL.createObjectURL(blob)
    const link = document.createElement('a')
    link.href = url
    link.download = 'family-tree.json'
    link.click()
    URL.revokeObjectURL(url)
  }

  const importJson = async (file: File) => {
    const text = await file.text()
    const parsed = JSON.parse(text) as FamilyData
    if (!parsed.people || !parsed.meta) throw new Error('קובץ הייבוא אינו תקין.')
    updateData(parsed)
  }

  const saveToGithub = async () => {
    if (!data || !token || !baseSha) return
    setSaveMessage('שומר ל־GitHub…')
    try {
      const payload = `${JSON.stringify(syncFamilyData(data), null, 2)}\n`
      const result = await saveFamilyJson(
        token,
        data.meta.dataPath,
        payload,
        `עדכון ארכיון משפחתי: ${new Date().toISOString().slice(0, 10)}`,
        baseSha,
      )
      setBaseSha(result.sha)
      setDirty(false)
      setSaveMessage(`השינויים נשמרו ל־main. GitHub Pages יתעדכן לאחר הבנייה. ${result.url}`)
    } catch (error) {
      setSaveMessage(error instanceof Error ? error.message : 'השמירה נכשלה.')
    }
  }

  if (loadError) {
    return <main className="page-status">{loadError}</main>
  }
  if (!data) {
    return <main className="page-status">טוען את ארכיון המשפחה…</main>
  }

  return (
    <div className="app-shell">
      <InstallBanner />
      <Header
        section={section}
        onSection={goToSection}
        editMode={editMode}
        editorName={editorName}
        onEditClick={() => setEditOpen(true)}
        onExitEdit={() => {
          clearToken()
          setEditMode(false)
          setToken('')
          setEditorName('')
          setBaseSha('')
        }}
      />

      {editMode && (
        <div className="edit-bar">
          <span>{dirty ? 'יש שינויים שטרם נשמרו' : 'מצב עריכה — השינויים נשמרים רק לאחר אישור'}</span>
          <div>
            <button type="button" className="primary-btn" onClick={saveToGithub}>שמירה ל־main</button>
            <button type="button" className="ghost-btn" onClick={exportJson}>ייצוא JSON</button>
            <label className="ghost-btn file-btn">
              ייבוא JSON
              <input
                type="file"
                accept="application/json"
                onChange={(event) => {
                  const file = event.target.files?.[0]
                  if (file) importJson(file).catch((error: Error) => setSaveMessage(error.message))
                }}
              />
            </label>
          </div>
          {saveMessage && <p>{saveMessage}</p>}
        </div>
      )}

      <main>
        {section === 'tree' && (
          <FamilyTree
            people={data.people}
            branches={data.branches}
            rootId={data.meta.rootId}
            editMode={editMode}
            showDobaStepSide={showDobaStepSide}
            onToggleDobaStepSide={() => setShowDobaStepSide((value) => !value)}
            onSelect={openPerson}
            onAddPerson={() => {
              setCreating(true)
              setSelectedId(null)
            }}
          />
        )}
        {section === 'testimony' && (
          <YadVashemSection
            data={data}
            onOpenPerson={(id) => {
              goToSection('tree')
              openPerson(id)
            }}
            onOpenImage={(image) => setLightbox(image)}
          />
        )}
        {section === 'archive' && (
          <ArchiveSection
            data={data}
            onOpenPerson={(id) => {
              goToSection('tree')
              openPerson(id)
            }}
            onOpenImage={(image) => setLightbox(image)}
          />
        )}
        {section === 'research' && (
          <ResearchSection data={data} onOpenRootsResearch={() => goToSection('roots-research')} />
        )}
        {section === 'roots-research' && (
          <RootsResearchPage onBackToTree={() => goToSection('tree')} />
        )}
      </main>

      <footer className="site-footer">
        <p>{data.meta.title}</p>
        <p>{data.meta.sourceNote}</p>
        <p>עודכן לאחרונה: {data.meta.updated}</p>
      </footer>

      {selectedExists && (
        <>
          <button
            type="button"
            className="drawer-backdrop"
            aria-label="סגירת כרטיס האדם"
            onClick={() => {
              setSelectedId(null)
              setCreating(false)
            }}
          />
          <PersonDrawer
            data={data}
            personId={selectedId}
            creating={creating}
            editMode={editMode}
            onClose={() => {
              setSelectedId(null)
              setCreating(false)
            }}
            onOpenPerson={openPerson}
            onOpenImage={(image) => setLightbox(image)}
            onSavePerson={handleSavePerson}
            onDeletePerson={(id) => {
              updateData({ ...data, people: removePerson(data.people, id) })
              setSelectedId(null)
            }}
            onConnect={(fromId, toId, kind) => {
              updateData({ ...data, people: connectPeople(data.people, fromId, toId, kind) })
            }}
          />
        </>
      )}

      {editOpen && (
        <EditModal
          busy={authBusy}
          error={authError}
          onClose={() => setEditOpen(false)}
          onSubmit={handleAuth}
        />
      )}

      {lightbox && (
        <Lightbox
          src={lightbox.src}
          caption={lightbox.caption}
          credit={lightbox.credit}
          transcription={lightbox.transcription}
          pencilNote={lightbox.pencilNote}
          description={lightbox.description}
          onClose={() => setLightbox(null)}
        />
      )}
    </div>
  )
}
