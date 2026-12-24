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
        <p>מצבות מאומתות, תיק ארכיון דוד תדהר בספרייה הלאומית, תצלום מנחם מענדל לייב סופר פרוסטקוב, שינוי השם בעתון הרשמי משנת 1936, תמונות חתונת ריבקין בכפר חב״ד, רשימות הבוחרים לדומה מקלימוביץ׳ ומחוטימסק, רשימות הרביזיה של שומיאץ׳ מ־1851 ומ־1858, רישום הנישואין מקלימוביץ׳ משנת 1893, תיק החיפוש 96403 בארכיון הציוני המרכזי, ודיווח עיתונאי משנת 1938. הענפים המתועדים כאן כוללים את בן-אריה / פרוסטקוב, שפירא, שלוסברג, סולובייצ׳יק, סגלוביץ וברמן.</p>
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
            {grave.image && (
              <button
                type="button"
                className="grave-photo"
                onClick={() => onOpenImage({
                  ...grave.image!,
                  credit: imageCredit(grave.image!) || grave.image!.credit,
                })}
              >
                <img src={assetUrl(grave.image.src)} alt={grave.image.caption} />
                <span>{grave.image.caption}</span>
                <span className="image-credit">{imageCredit(grave.image) || grave.image.credit}</span>
              </button>
            )}
            <div className="card-actions">
              <button type="button" className="linkish" onClick={() => onOpenPerson(grave.personId)}>
                כרטיס בעץ
              </button>
              {grave.url && (
                <a href={grave.url} target="_blank" rel="noreferrer">{grave.urlLabel || 'Gravez'}</a>
              )}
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

      {data.archive.soferPortrait && (
        <article className="info-card">
          <h3>{data.archive.soferPortrait.title}</h3>
          <p>{data.archive.soferPortrait.note}</p>
          {data.archive.soferPortrait.credit && (
            <p className="image-credit">{data.archive.soferPortrait.credit}</p>
          )}
          <div className="archive-images">
            {data.archive.soferPortrait.images.map((image) => (
              <button
                key={image.src}
                type="button"
                onClick={() => onOpenImage({
                  ...image,
                  credit: imageCredit(image) || data.archive.soferPortrait?.credit,
                })}
              >
                <img src={assetUrl(image.src)} alt={image.caption} />
                <span>{image.caption}</span>
                <span className="image-credit">{imageCredit(image) || data.archive.soferPortrait?.credit}</span>
              </button>
            ))}
          </div>
          {data.archive.soferPortrait.personId && (
            <div className="card-actions">
              <button type="button" className="linkish" onClick={() => onOpenPerson(data.archive.soferPortrait!.personId!)}>
                כרטיס בעץ
              </button>
            </div>
          )}
        </article>
      )}

      {data.archive.palestineGazette && (
        <article className="info-card duma-card">
          <h3>{data.archive.palestineGazette.title}</h3>
          <p>{data.archive.palestineGazette.note}</p>
          {data.archive.palestineGazette.transcription && (
            <blockquote className="inscription">{data.archive.palestineGazette.transcription}</blockquote>
          )}
          {data.archive.palestineGazette.credit && (
            <p className="image-credit">{data.archive.palestineGazette.credit}</p>
          )}
          {data.archive.palestineGazette.url && (
            <p>
              <a href={data.archive.palestineGazette.url} target="_blank" rel="noreferrer">
                אוסף העתון הרשמי בארכיון המדינה
              </a>
            </p>
          )}
          <div className="archive-images document-scans">
            {data.archive.palestineGazette.images.map((image) => (
              <div key={image.src} className="archive-scan">
                <button
                  type="button"
                  onClick={() => onOpenImage({
                    ...image,
                    credit: imageCredit(image) || data.archive.palestineGazette?.credit,
                  })}
                >
                  {image.title && <strong className="scan-title">{image.title}</strong>}
                  {image.date && <span className="scan-date">{image.date}</span>}
                  <img src={assetUrl(image.src)} alt={image.caption} />
                  <span>{image.caption}</span>
                  {image.description && <span className="image-transcription">{image.description}</span>}
                  {image.transcription && <span className="image-transcription">{image.transcription}</span>}
                  <span className="image-credit">{imageCredit(image) || data.archive.palestineGazette?.credit}</span>
                </button>
              </div>
            ))}
          </div>
          {data.archive.palestineGazette.personId && (
            <div className="card-actions">
              <button type="button" className="linkish" onClick={() => onOpenPerson(data.archive.palestineGazette!.personId!)}>
                כרטיס בעץ
              </button>
            </div>
          )}
        </article>
      )}

      {data.archive.rivkinWedding && (
        <article className="info-card">
          <h3>{data.archive.rivkinWedding.title}</h3>
          <p>{data.archive.rivkinWedding.note}</p>
          {data.archive.rivkinWedding.credit && (
            <p className="image-credit">{data.archive.rivkinWedding.credit}</p>
          )}
          <div className="archive-images">
            {data.archive.rivkinWedding.images.map((image) => (
              <button
                key={image.src}
                type="button"
                onClick={() => onOpenImage({
                  ...image,
                  credit: imageCredit(image) || data.archive.rivkinWedding?.credit,
                })}
              >
                <img src={assetUrl(image.src)} alt={image.caption} />
                <span>{image.caption}</span>
                <span className="image-credit">{imageCredit(image) || data.archive.rivkinWedding?.credit}</span>
              </button>
            ))}
          </div>
        </article>
      )}

      {data.archive.primaryRecords?.map((collection) => (
        <article key={collection.id} className="info-card duma-card">
          <h3>{collection.title}</h3>
          <p>{collection.note}</p>
          {collection.transcription && (
            <blockquote className="inscription">{collection.transcription}</blockquote>
          )}
          {collection.credit && <p className="image-credit">{collection.credit}</p>}
          {collection.url && (
            <p>
              <a href={collection.url} target="_blank" rel="noreferrer">
                {collection.urlLabel || 'המקור'}
              </a>
            </p>
          )}
          <div className="archive-images document-scans">
            {collection.images.map((image) => (
              <div key={image.src} className="archive-scan">
                <button
                  type="button"
                  onClick={() => onOpenImage({
                    ...image,
                    credit: imageCredit(image) || collection.credit,
                  })}
                >
                  {image.title && <strong className="scan-title">{image.title}</strong>}
                  {image.date && <span className="scan-date">{image.date}</span>}
                  <img src={assetUrl(image.src)} alt={image.caption} />
                  <span>{image.caption}</span>
                  {image.description && <span className="image-transcription">{image.description}</span>}
                  {image.transcription && <span className="image-transcription">{image.transcription}</span>}
                  <span className="image-credit">{imageCredit(image) || collection.credit}</span>
                </button>
                {image.url && (
                  <a href={image.url} target="_blank" rel="noreferrer">
                    המקור
                  </a>
                )}
              </div>
            ))}
          </div>
          {collection.personId && (
            <div className="card-actions">
              <button type="button" className="linkish" onClick={() => onOpenPerson(collection.personId!)}>
                כרטיס בעץ
              </button>
            </div>
          )}
        </article>
      ))}

      {data.archive.duma && (
        <article className="info-card duma-card">
          <h3>{data.archive.duma.title}</h3>
          <p>{data.archive.duma.note}</p>
          <p className="image-credit">{data.archive.duma.credit}</p>
          <div className="archive-images document-scans">
            {data.archive.duma.images.map((image) => (
              <div key={image.src} className="archive-scan">
                <button
                  type="button"
                  onClick={() => onOpenImage({
                    ...image,
                    credit: imageCredit(image) || data.archive.duma?.credit,
                  })}
                >
                  {image.title && <strong className="scan-title">{image.title}</strong>}
                  {image.date && <span className="scan-date">{image.date}</span>}
                  <img src={assetUrl(image.src)} alt={image.caption} />
                  <span>{image.caption}</span>
                  {image.description && <span className="image-transcription">{image.description}</span>}
                  {image.transcription && <span className="image-transcription">{image.transcription}</span>}
                  <span className="image-credit">{imageCredit(image) || data.archive.duma?.credit}</span>
                </button>
                {image.url && (
                  <a href={image.url} target="_blank" rel="noreferrer">
                    המקור ב־Wikimedia Commons
                  </a>
                )}
              </div>
            ))}
          </div>
        </article>
      )}
    </section>
  )
}
