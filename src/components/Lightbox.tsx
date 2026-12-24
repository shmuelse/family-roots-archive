import { assetUrl } from '../lib/assets'

interface LightboxProps {
  src: string
  caption: string
  onClose: () => void
}

export function Lightbox({ src, caption, onClose }: LightboxProps) {
  return (
    <div className="lightbox" role="dialog" aria-modal="true" onClick={onClose}>
      <figure onClick={(event) => event.stopPropagation()}>
        <img src={assetUrl(src)} alt={caption} />
        <figcaption>{caption}</figcaption>
        <button type="button" className="ghost-btn" onClick={onClose}>
          סגירה
        </button>
      </figure>
    </div>
  )
}
