import type { FamilyData } from '../types'
import { assetUrl } from '../lib/assets'
import { imageCredit, NLI_TIDHAR_CREDIT } from '../lib/family'

interface Props {
  data: FamilyData
  onOpenPerson: (id: string) => void
  onOpenImage: (image: {
    src: string
    caption: string
    credit?: string
    transcription?: string
    pencilNote?: string
  }) => void
}

export function ArchiveSection({ data, onOpenPerson, onOpenImage }: Props) {
  const tidharCredit = data.archive.tidhar.credit || NLI_TIDHAR_CREDIT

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

      <article className="info-card tidhar-card">
        <h3>{data.archive.tidhar.title}</h3>
        <p>
          סימול {data.archive.tidhar.shelfmark} · רשומה {data.archive.tidhar.record} · ברקוד {data.archive.tidhar.barcode}
        </p>
        <p>{data.archive.tidhar.note}</p>
        {data.archive.tidhar.transcription && (
          <blockquote className="inscription">{data.archive.tidhar.transcription}</blockquote>
        )}
        {data.archive.tidhar.pencilNote && (
          <p className="image-pencil-note">הערת עיפרון על גבי התצלום: {data.archive.tidhar.pencilNote}</p>
        )}
        <p className="image-credit">{tidharCredit}</p>
        <p>
          <a href={data.archive.tidhar.url} target="_blank" rel="noreferrer">
            הרשומה באתר הספרייה הלאומית
          </a>
        </p>
        <div className="archive-images">
          {data.archive.tidhar.images.map((image) => (
            <button
              key={image.src}
              type="button"
              onClick={() => onOpenImage({
                ...image,
                credit: imageCredit(image) || tidharCredit,
              })}
            >
              <img src={assetUrl(image.src)} alt={image.caption} />
              <span>{image.caption}</span>
              {image.transcription && <span className="image-transcription">{image.transcription}</span>}
              {image.pencilNote && <span className="image-pencil-note">הערת עיפרון: {image.pencilNote}</span>}
              <span className="image-credit">{imageCredit(image) || tidharCredit}</span>
            </button>
          ))}
        </div>
      </article>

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
