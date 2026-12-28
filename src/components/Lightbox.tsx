import { assetUrl } from '../lib/assets'
import { isDocumentScanSrc, NLI_TIDHAR_CREDIT } from '../lib/family'
import { BidiText } from './BidiText'

interface LightboxProps {
  src: string
  caption: string
  credit?: string
  transcription?: string
  pencilNote?: string
  description?: string
  onClose: () => void
}

export function Lightbox({ src, caption, credit, transcription, pencilNote, description, onClose }: LightboxProps) {
  const resolvedCredit = credit || (
    src.includes('tidhar') || src.includes('tzvi-meir-portrait-nli') ? NLI_TIDHAR_CREDIT : ''
  )

  return (
    <div className="lightbox" role="dialog" aria-modal="true" onClick={onClose}>
      <figure onClick={(event) => event.stopPropagation()}>
        <div className="lightbox-scan">
          <img src={assetUrl(src)} alt={caption} />
        </div>
        {src.includes('duma-') && (
          <p className="image-pencil-note">אפשר לגלול בתוך הסריקה כדי לקרוא את השורות ברוסית.</p>
        )}
        {src.includes('palestine-gazette') && (
          <p className="image-pencil-note">אפשר לגלול בתוך הסריקה כדי לקרוא את שורת שינוי השם: Prostakow Girsas אל Benarje Zwi Meir.</p>
        )}
        {isDocumentScanSrc(src) && !src.includes('duma-') && !src.includes('palestine-gazette') && (
          <p className="image-pencil-note">אפשר לגלול בתוך הסריקה כדי לקרוא את הרשומה במלואה.</p>
        )}
        <figcaption>
          <span><BidiText text={caption} /></span>
          {description && <span className="image-transcription"><BidiText text={description} /></span>}
          {transcription && <span className="image-transcription"><BidiText text={transcription} /></span>}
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
