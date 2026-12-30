import type { FamilyData } from '../types'
import { assetUrl } from '../lib/assets'
import { imageCredit, NLI_TIDHAR_CREDIT } from '../lib/family'
import { BidiText } from './BidiText'

interface Props {
  data: FamilyData
  onOpenPerson: (id: string) => void
  onOpenImage: (image: {
    src: string
    caption: string
    credit?: string
    transcription?: string
    pencilNote?: string
    description?: string
  }) => void
}

export function ArchiveSection({ data, onOpenPerson, onOpenImage }: Props) {
  const tidharCredit = data.archive.tidhar.credit || NLI_TIDHAR_CREDIT

  return (
    <section className="content-section">
      <div className="section-intro">
        <h2>ארכיון, מסמכים ומצבות</h2>
        <p><BidiText text="מצבות מאומתות, ובהן מצבת חיה שרה אזימוב בת ר׳ צבי בבית העלמין היהודי בקלימוביץ׳ (מצבה מס׳ 134), המצבה הכפולה של משה ניסן ב״ר זלמן אזימוב ושל בנו ר׳ צבי הירש אזימוב (מצבה מס׳ 244), ומצבת ר׳ יהושע זעליג הכהן ריבקין (מצבה מס׳ 325). עוד שמורות כאן סריקות מתשורת ״מיר זיינען פון קלימוביץ׳״ (קמינצקי, 2023), מצבות ענף לנינגרד של שלמה זלמן פרוסטקוב ושל זלדה וסימה פרוסטקובה, תיק ארכיון דוד תדהר בספרייה הלאומית, תצלום מנחם מענדל לייב סופר פרוסטקוב, שינוי השם בעתון הרשמי משנת 1936, תמונות החתונה בכפר חב״ד, ובהן התמונה הצבעונית מחתונת מרדכי (מוטקה) ציבין והתמונה בשחור־לבן עם ר' שלמה מנחם מענדל אזימוב ושיינא ריבקין לבית אזימוב, רשימות הבוחרים לדומה מקלימוביץ׳ ומחוטימסק, רשימות הרביזיה של שומיאץ׳ מ־1851 ומ־1858, רישום הנישואין מקלימוביץ׳ משנת 1893, תיק החיפוש 96403 בארכיון הציוני המרכזי, רשימות הפינוי של יד ושם לאוסה מ־1942, ודיווח עיתונאי משנת 1938. הענפים המתועדים כאן כוללים את בן-אריה / פרוסטקוב, שפירא, שלוסברג, סולובייצ׳יק, סגלוביץ, ברמן, אזימוב ופבזנר / ריבקין." /></p>
      </div>

      <h3>מצבות</h3>
      <div className="card-grid">
        {data.archive.graves.map((grave) => (
          <article key={grave.personId} className="info-card grave-card">
            <h3><BidiText text={grave.name} /></h3>
            <p><BidiText text={grave.place} /></p>
            <p><BidiText text={grave.details} /></p>
            <p><BidiText text={grave.death} /></p>
            {grave.inscription && <blockquote className="inscription" dir="auto"><BidiText text={grave.inscription} /></blockquote>}
            {(grave.images && grave.images.length > 0 ? grave.images : grave.image ? [grave.image] : []).map((image) => (
              <button
                key={image.src}
                type="button"
                className="grave-photo"
                onClick={() => onOpenImage({
                  ...image,
                  credit: imageCredit(image) || image.credit,
                })}
              >
                <img src={assetUrl(image.src)} alt={image.caption} />
                <span><BidiText text={image.caption} /></span>
                <span className="image-credit">{imageCredit(image) || image.credit}</span>
              </button>
            ))}
            <div className="card-actions">
              <button type="button" className="linkish" onClick={() => onOpenPerson(grave.personId)}>
                כרטיס בעץ
              </button>
              {(grave.links && grave.links.length > 0
                ? grave.links
                : grave.url
                  ? [{ label: grave.urlLabel || 'Gravez', url: grave.url }]
                  : []
              ).map((link) => (
                <a key={link.url} href={link.url} target="_blank" rel="noreferrer">{link.label}</a>
              ))}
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
              <span><BidiText text={image.caption} /></span>
              {image.transcription && <span className="image-transcription"><BidiText text={image.transcription} /></span>}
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
                <span><BidiText text={image.caption} /></span>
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
                  {image.title && <strong className="scan-title"><BidiText text={image.title} /></strong>}
                  {image.date && <span className="scan-date"><BidiText text={image.date} /></span>}
                  <img src={assetUrl(image.src)} alt={image.caption} />
                  <span><BidiText text={image.caption} /></span>
                  {image.description && <span className="image-transcription"><BidiText text={image.description} /></span>}
                  {image.transcription && <span className="image-transcription"><BidiText text={image.transcription} /></span>}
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
          <div className="archive-images wedding-images">
            {data.archive.rivkinWedding.images.map((image) => (
              <button
                key={image.src}
                type="button"
                onClick={() => onOpenImage({
                  ...image,
                  credit: imageCredit(image) || data.archive.rivkinWedding?.credit,
                })}
              >
                {image.title && <strong className="scan-title"><BidiText text={image.title} /></strong>}
                {image.date && <span className="scan-date"><BidiText text={image.date} /></span>}
                <img src={assetUrl(image.src)} alt={image.caption} />
                <span><BidiText text={image.caption} /></span>
                {image.description && <span className="image-transcription"><BidiText text={image.description} /></span>}
                <span className="image-credit">{imageCredit(image) || data.archive.rivkinWedding?.credit}</span>
              </button>
            ))}
          </div>
        </article>
      )}

      {data.archive.primaryRecords?.map((collection) => (
        <article key={collection.id} className="info-card duma-card">
          <h3><BidiText text={collection.title} /></h3>
          <p><BidiText text={collection.note} /></p>
          {collection.transcription && (
            <blockquote className="inscription" dir="auto"><BidiText text={collection.transcription} /></blockquote>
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
                  {image.title && <strong className="scan-title"><BidiText text={image.title} /></strong>}
                  {image.date && <span className="scan-date"><BidiText text={image.date} /></span>}
                  <img src={assetUrl(image.src)} alt={image.caption} />
                  <span><BidiText text={image.caption} /></span>
                  {image.description && <span className="image-transcription"><BidiText text={image.description} /></span>}
                  {image.transcription && <span className="image-transcription"><BidiText text={image.transcription} /></span>}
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
                  {image.title && <strong className="scan-title"><BidiText text={image.title} /></strong>}
                  {image.date && <span className="scan-date"><BidiText text={image.date} /></span>}
                  <img src={assetUrl(image.src)} alt={image.caption} />
                  <span><BidiText text={image.caption} /></span>
                  {image.description && <span className="image-transcription"><BidiText text={image.description} /></span>}
                  {image.transcription && <span className="image-transcription"><BidiText text={image.transcription} /></span>}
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
