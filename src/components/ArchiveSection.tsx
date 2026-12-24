import type { FamilyData } from '../types'
import { assetUrl } from '../lib/assets'

interface Props {
  data: FamilyData
  onOpenPerson: (id: string) => void
  onOpenImage: (src: string, caption: string) => void
}

export function ArchiveSection({ data, onOpenPerson, onOpenImage }: Props) {
  return (
    <section className="content-section">
      <div className="section-intro">
        <h2>ארכיון, מסמכים ומצבות</h2>
        <p>מצבות מאומתות, תיק ארכיון דוד תדהר בספרייה הלאומית, ודיווח עיתונאי משנת 1938. הענפים המתועדים כאן כוללים את בן-אריה / פרוסטקוב, שפירא, שלוסברג, סולובייצ׳יק, סגלוביץ וברמן.</p>
      </div>

      <h3>מצבות</h3>
      <div className="card-grid">
        {data.archive.graves.map((grave) => (
          <article key={grave.personId} className="info-card grave-card">
            <h3>{grave.name}</h3>
            <p>{grave.place}</p>
            <p>{grave.details}</p>
            <p>{grave.death}</p>
            {grave.inscription && <blockquote className="inscription">{grave.inscription}</blockquote>}
            <div className="card-actions">
              <button type="button" className="linkish" onClick={() => onOpenPerson(grave.personId)}>
                כרטיס בעץ
              </button>
              <a href={grave.url} target="_blank" rel="noreferrer">Gravez</a>
            </div>
          </article>
        ))}
      </div>

      <h3>{data.archive.tidhar.title}</h3>
      <p>
        סימול {data.archive.tidhar.shelfmark} · רשומה {data.archive.tidhar.record} · ברקוד {data.archive.tidhar.barcode}
      </p>
      <p>{data.archive.tidhar.note}</p>
      <p>
        <a href={data.archive.tidhar.url} target="_blank" rel="noreferrer">
          הרשומה באתר הספרייה הלאומית
        </a>
      </p>
      <div className="archive-images">
        {data.archive.tidhar.images.map((image) => (
          <button key={image.src} type="button" onClick={() => onOpenImage(image.src, image.caption)}>
            <img src={assetUrl(image.src)} alt={image.caption} />
            <span>{image.caption}</span>
          </button>
        ))}
      </div>

      <article className="info-card">
        <h3>{data.archive.haaretz.title}</h3>
        <p>{data.archive.haaretz.summary}</p>
        <a href={data.archive.haaretz.url} target="_blank" rel="noreferrer">
          גיליון הארץ בספרייה הלאומית
        </a>
      </article>
    </section>
  )
}
