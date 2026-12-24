import { useEffect } from 'react'
import { assetUrl } from '../lib/assets'
import { NLI_TIDHAR_CREDIT } from '../lib/family'

interface LightboxProps {
  src: string
  caption: string
  credit?: string
  transcription?: string
  pencilNote?: string
  onClose: () => void
}

export function Lightbox({ src, caption, credit, transcription, pencilNote, onClose }: LightboxProps) {
  const resolvedCredit = credit || (
    src.includes('tidhar') || src.includes('tzvi-meir-portrait-nli') ? NLI_TIDHAR_CREDIT : ''
  )
  const isDocumentScan = src.includes('duma-')

  useEffect(() => {
    const onKeyDown = (event: KeyboardEvent) => {
      if (event.key === 'Escape') onClose()
    }
    window.addEventListener('keydown', onKeyDown)
    return () => window.removeEventListener('keydown', onKeyDown)
  }, [onClose])

  return (
    <div className="lightbox" role="dialog" aria-modal="true" onClick={onClose}>
      <figure onClick={(event) => event.stopPropagation()}>
        {isDocumentScan ? (
          <div className="lightbox-scan">
            <img src={assetUrl(src)} alt={caption} />
          </div>
        ) : (
          <img src={assetUrl(src)} alt={caption} />
        )}
        {isDocumentScan && (
          <p className="image-pencil-note">אפשר לגלול בתוך הסריקה כדי לקרוא את השורות ברוסית.</p>
        )}
        <figcaption>
          <span>{caption}</span>
          {transcription && <span className="image-transcription">{transcription}</span>}
          {pencilNote && <span className="image-pencil-note">הערת עיפרון: {pencilNote}</span>}
          {resolvedCredit && <span className="image-credit">{resolvedCredit}</span>}
        </figcaption>
        <button type="button" className="ghost-btn" onClick={onClose}>
          סגירה
        </button>
      </figure>
    </div>
  )
}
