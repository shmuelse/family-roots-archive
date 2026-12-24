import { useState } from 'react'

interface EditModalProps {
  busy: boolean
  error: string
  onClose: () => void
  onSubmit: (token: string, persist: boolean) => void
}

export function EditModal({ busy, error, onClose, onSubmit }: EditModalProps) {
  const [token, setToken] = useState('')
  const [persist, setPersist] = useState(false)

  return (
    <div className="modal-backdrop" onClick={onClose}>
      <div className="modal" role="dialog" aria-modal="true" onClick={(event) => event.stopPropagation()}>
        <h2>כניסה למצב עריכה</h2>
        <p>האתר פתוח לקריאה לכולם. עריכה שמורה לבעל המאגר ולמשתפי פעולה עם הרשאת כתיבה בלבד.</p>
        <form
          onSubmit={(event) => {
            event.preventDefault()
            onSubmit(token.trim(), persist)
          }}
        >
          <label>
            אסימון GitHub Fine-Grained
            <input
              type="password"
              value={token}
              onChange={(event) => setToken(event.target.value)}
              autoComplete="off"
              required
            />
          </label>
          <label className="checkbox">
            <input type="checkbox" checked={persist} onChange={(event) => setPersist(event.target.checked)} />
            שמירת האסימון בדפדפן זה בלבד
          </label>
          {error && <p className="error">{error}</p>}
          <div className="form-actions">
            <button type="submit" className="primary-btn" disabled={busy}>
              {busy ? 'בודק הרשאות…' : 'אימות וכניסה'}
            </button>
            <button type="button" className="ghost-btn" onClick={onClose}>ביטול</button>
          </div>
        </form>

        <div className="instructions">
          <h3>הנחיות לשמואל</h3>
          <ol>
            <li>ב־GitHub: Settings → Developer settings → Personal access tokens → Fine-grained tokens.</li>
            <li>צרו אסימון חדש שמוגבל רק למאגר <code>shmuelse/family-roots-archive</code>.</li>
            <li>תנו הרשאות Repository: Contents — Read and write, ו־Metadata — Read.</li>
            <li>הדביקו את האסימון כאן. הוא נשמר רק בדפדפן, ואינו נשלח לשום מקום מלבד GitHub.</li>
            <li>כדי לתת גישת עריכה לבן משפחה: במאגר, Settings → Collaborators, הזמינו את המשתמש, ולאחר שיאשר — גם הוא יוכל ליצור אסימון משלו.</li>
          </ol>
        </div>
      </div>
    </div>
  )
}
