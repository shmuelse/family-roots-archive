import type { SectionId } from '../types'

const TABS: { id: SectionId; label: string }[] = [
  { id: 'tree', label: 'עץ המשפחה' },
  { id: 'testimony', label: 'דפי העד של סבתא דובה' },
  { id: 'archive', label: 'ארכיון, מסמכים ומצבות' },
  { id: 'research', label: 'קצוות חוט ומחקר פתוח' },
  { id: 'roots-research', label: 'מחקר השורשים' },
]

interface HeaderProps {
  section: SectionId
  onSection: (section: SectionId) => void
  editMode: boolean
  editorName: string
  onEditClick: () => void
  onExitEdit: () => void
}

export function Header({
  section,
  onSection,
  editMode,
  editorName,
  onEditClick,
  onExitEdit,
}: HeaderProps) {
  return (
    <header className="site-header">
      <div className="brand">
        <p className="eyebrow">לבני משפחת סגל, לנכדים ולנינים</p>
        <h1>משפחת סגל — עץ שורשים וארכיון</h1>
        <p className="subtitle">עץ המשפחה נפתח מסבתא רחל סגל לבית בן-אריה, ועולה אל ענפי בן-אריה / פרוסטקוב, שפירא, שלוסברג, סולובייצ׳יק, סגלוביץ וברמן.</p>
      </div>
      <div className="header-actions">
        {editMode ? (
          <div className="edit-chip">
            <span>מצב עריכה פעיל · {editorName}</span>
            <button type="button" className="ghost-btn" onClick={onExitEdit}>
              יציאה
            </button>
          </div>
        ) : (
          <button type="button" className="primary-btn" onClick={onEditClick}>
            מצב עריכה
          </button>
        )}
      </div>
      <nav className="tabs" aria-label="מדורי הארכיון">
        {TABS.map((tab) => (
          <button
            key={tab.id}
            type="button"
            className={section === tab.id ? 'tab active' : 'tab'}
            onClick={() => onSection(tab.id)}
          >
            {tab.label}
          </button>
        ))}
      </nav>
    </header>
  )
}
