import { useMemo, useState } from 'react'
import { BidiText } from '../components/BidiText'
import {
  AzimovBranchDiagram,
  ConnectionMapDiagram,
  ProstakBranchDiagram,
} from '../components/ResearchDiagrams'
import {
  ARCHIVE_ROWS,
  CEMETERY_SURVEY,
  CHECKED_LEADS,
  FACTS,
  NEXT_STEPS,
  OPEN_LEADS,
  PAGE_SUMMARY,
  PAGE_TITLE,
  SOURCE_LINKS,
  STAT_CARDS,
  TOC_ITEMS,
  type FactStatus,
} from '../data/rootsResearch'
import { assetUrl } from '../lib/assets'

type DiagramTab = 'map' | 'prostak' | 'azimov'
type FactFilter = 'all' | FactStatus

function factStatusLabel(status: FactStatus): string {
  if (status === 'verified') return 'מאומת'
  if (status === 'disputed') return 'מחלוקת פתוחה'
  return 'נשלל / לא אמין'
}

const GRAVE_PHOTOS = [
  {
    src: 'images/chaya_sara_azimov_klimovichi_gravestone.jpg',
    caption: 'מצבה #134 — חיה שרה בת ר׳ צבי',
    credit: 'סקר בית העלמין בקלימוביץ׳ 2021, מצבה 134',
  },
  {
    src: 'images/moshe_nissan_azimov_klimovichi_gravestone.jpg',
    caption: 'מצבה #244 — משה ניסן ב״ר זלמן ור׳ צבי הירש ב״ר משה',
    credit: 'סקר בית העלמין בקלימוביץ׳ 2021, מצבה 244',
  },
  {
    src: 'images/yehoshua_zelig_rivkin_klimovichi_gravestone.jpg',
    caption: 'מצבה #325 — ר׳ יהושע זעליג ב״ר שמעון הכהן ריבקין',
    credit: 'סקר בית העלמין בקלימוביץ׳ 2021, מצבה 325',
  },
  {
    src: 'images/sima_rachel_prostakov_klimovichi_gravestone.jpg',
    caption: 'מצבה #152a — סימא רחל בת שלמה זלמן',
    credit: 'סקר בית העלמין בקלימוביץ׳ 2021',
  },
]

interface RootsResearchPageProps {
  onBackToTree: () => void
}

export function RootsResearchPage({ onBackToTree }: RootsResearchPageProps) {
  const [diagramTab, setDiagramTab] = useState<DiagramTab>('map')
  const [factFilter, setFactFilter] = useState<FactFilter>('all')

  const visibleFacts = useMemo(
    () => FACTS.filter((fact) => factFilter === 'all' || fact.status === factFilter),
    [factFilter],
  )

  return (
    <article className="roots-page">
      <div className="roots-hero">
        <button type="button" className="ghost-btn roots-back" onClick={onBackToTree}>
          חזרה לעץ המשפחה
        </button>
        <p className="eyebrow">דף מחקר עצמאי · עודכן 30 בדצמבר 2026</p>
        <h2>{PAGE_TITLE}</h2>
        <p className="roots-summary"><BidiText text={PAGE_SUMMARY} /></p>
        <nav className="roots-toc" aria-label="תוכן עניינים">
          <p>קפיצה מהירה לסעיפים</p>
          <ol>
            {TOC_ITEMS.map((item) => (
              <li key={item.id}>
                <button
                  type="button"
                  className="linkish"
                  onClick={() => document.getElementById(item.id)?.scrollIntoView({ behavior: 'auto', block: 'start' })}
                >
                  {item.label}
                </button>
              </li>
            ))}
          </ol>
        </nav>
      </div>

      <section id="snapshot" className="roots-section">
        <h3>תמונת מצב והתפנית במחקר (28–30 בדצמבר 2026)</h3>
        <aside className="roots-callout">
          <p className="diagram-kicker">תפנית מאומתת בעדות ובמצבות</p>
          <p>
            <BidiText text="הקלטת פריידא לוין (״פרוסטקוב זה מצד אמא שלי ולא מצד אבא שלי״) מיקמה את הקשר לפרוסטקוב בצד אמה (משה ניסן וחיה שרה אזימוב) ולא בצד ריבקין של חוטימסק. מצבה #134 רושמת את חיה שרה כבת ר׳ צבי. התשורה ״מיר זיינען פון קלימוביץ׳״ אומרת שהיא בת ברוך צדוק פבזנר. השערת העבודה, שאינה מוכחת: ברוך צדוק היה אב חורג, ור׳ צבי היה בעלה הראשון של רישא. מצבה #244 היא מצבת אב ובן משותפת של משה ניסן ור׳ צבי הירש אזימוב." />
          </p>
        </aside>
        <div className="stat-grid">
          {STAT_CARDS.map((card) => (
            <article key={card.label} className="stat-card">
              <strong>{card.value}</strong>
              <span>{card.label}</span>
              <em><BidiText text={card.note} /></em>
            </article>
          ))}
        </div>
        <div className="grave-strip">
          {GRAVE_PHOTOS.map((photo) => (
            <figure key={photo.src}>
              <img src={assetUrl(photo.src)} alt={photo.caption} />
              <figcaption>
                <BidiText text={photo.caption} />
                <span>{photo.credit}</span>
              </figcaption>
            </figure>
          ))}
        </div>
      </section>

      <section id="cemetery-survey" className="roots-section">
        <h3>סקר בית הקברות בקלימוביץ׳ — דצמבר 2026</h3>
        <aside className="roots-callout">
          <p className="diagram-kicker">{CEMETERY_SURVEY.title}</p>
          <p><BidiText text={CEMETERY_SURVEY.body} /></p>
        </aside>
        <aside className="roots-callout">
          <p className="diagram-kicker">מצבה 325 — שם המשפחה אומת</p>
          <p>
            <BidiText text="מצבה 325 היא ר׳ יהושע זעליג הכהן ריבקין, בן ר׳ שמעון וגנעשא (איידלה), בעל שיינא באשא בת ר׳ מרדכי ומאשא מאלה פבזנר (תשורה עמ׳ 32–33). מאשא מאלה היא אחותה או אחותה־למחצה של חיה שרה לפי התשורה, ומכאן מסורת הקשר לבית ריבקין: ענף ריבקין זה יורד מאחותה של חיה שרה. הכרטיסים נוספו כענף צדדי." />
          </p>
        </aside>
        <h4>קצוות חוט שנבדקו ולא אומתו</h4>
        <p className="section-lead">
          אלה קצוות חוט שנבדקו ולא אומתו. הם לא נוספו לעץ המשפחה, ואינם משפחה.
        </p>
        <div className="lead-stack">
          {CHECKED_LEADS.map((lead) => (
            <article key={lead.id} className="info-card checked-lead-card">
              <span className="badge">נבדק · לא אומת · לא משפחה</span>
              <h4><BidiText text={lead.title} /></h4>
              <p><BidiText text={lead.body} /></p>
              <ul className="source-list">
                <li>
                  <a href={lead.photoUrl} target="_blank" rel="noreferrer">{lead.photoLabel}</a>
                  <span className="source-url">{lead.photoUrl}</span>
                </li>
              </ul>
            </article>
          ))}
        </div>
      </section>

      <section id="diagrams" className="roots-section">
        <h3>תרשימי הענפים והחיבור המשוער</h3>
        <p className="section-lead">
          שלוש לשוניות: מפת החיבור וההשערות, ענף פרוסטק / פרוסטקוב, וענף אזימוב ← ריבקין. קו רציף מסמן קשר מאומת; קו מקווקו מסמן השערה.
        </p>
        <div className="diagram-tabs" role="tablist" aria-label="תרשימי המחקר">
          <button
            type="button"
            role="tab"
            aria-selected={diagramTab === 'map'}
            className={diagramTab === 'map' ? 'tab active' : 'tab'}
            onClick={() => setDiagramTab('map')}
          >
            מפת החיבור וההשערות
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={diagramTab === 'prostak'}
            className={diagramTab === 'prostak' ? 'tab active' : 'tab'}
            onClick={() => setDiagramTab('prostak')}
          >
            ענף פרוסטק / פרוסטקוב
          </button>
          <button
            type="button"
            role="tab"
            aria-selected={diagramTab === 'azimov'}
            className={diagramTab === 'azimov' ? 'tab active' : 'tab'}
            onClick={() => setDiagramTab('azimov')}
          >
            ענף אזימוב ← ריבקין
          </button>
        </div>
        <div role="tabpanel">
          {diagramTab === 'map' && <ConnectionMapDiagram />}
          {diagramTab === 'prostak' && <ProstakBranchDiagram />}
          {diagramTab === 'azimov' && <AzimovBranchDiagram />}
        </div>
      </section>

      <section id="facts" className="roots-section">
        <h3>עובדות מאומתות, מחלוקות וטענות שנשללו</h3>
        <div className="filters" role="group" aria-label="סינון עובדות">
          {([
            ['all', 'הכול'],
            ['verified', 'מאומת'],
            ['disputed', 'מחלוקת פתוחה'],
            ['rejected', 'נשלל ולא אמין'],
          ] as const).map(([id, label]) => (
            <button
              key={id}
              type="button"
              className={factFilter === id ? 'filter-pill active' : 'filter-pill'}
              onClick={() => setFactFilter(id)}
            >
              {label}
            </button>
          ))}
        </div>
        <div className="roots-table-wrap">
          <table className="roots-table">
            <thead>
              <tr>
                <th>סטטוס</th>
                <th>טענה</th>
                <th>פירוט</th>
              </tr>
            </thead>
            <tbody>
              {visibleFacts.map((fact) => (
                <tr key={fact.id} className={fact.status}>
                  <td>
                    <span className={`status-chip ${fact.status}`}>
                      {factStatusLabel(fact.status)}
                    </span>
                  </td>
                  <td><BidiText text={fact.title} /></td>
                  <td><BidiText text={fact.detail} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="fact-cards">
          {visibleFacts.map((fact) => (
            <article key={fact.id} className={`info-card fact-card ${fact.status}`}>
              <span className={`status-chip ${fact.status}`}>
                {factStatusLabel(fact.status)}
              </span>
              <h4><BidiText text={fact.title} /></h4>
              <p><BidiText text={fact.detail} /></p>
            </article>
          ))}
        </div>
      </section>

      <section id="open-leads" className="roots-section">
        <h3>קצות חוט פתוחים להמשך החקירה</h3>
        <div className="lead-stack">
          {OPEN_LEADS.map((lead) => (
            <article key={lead.priority} className="info-card open-lead-card">
              <span className="badge">{lead.badge}</span>
              <h4><BidiText text={lead.title} /></h4>
              <p><BidiText text={lead.body} /></p>
            </article>
          ))}
        </div>
      </section>

      <section id="archives" className="roots-section">
        <h3>מפת הארכיונים וזמינות המסמכים</h3>
        <div className="roots-table-wrap">
          <table className="roots-table">
            <thead>
              <tr>
                <th>מקור</th>
                <th>זמינות</th>
                <th>פירוט</th>
              </tr>
            </thead>
            <tbody>
              {ARCHIVE_ROWS.map((row) => (
                <tr key={row.source}>
                  <td><BidiText text={row.source} /></td>
                  <td><BidiText text={row.availability} /></td>
                  <td><BidiText text={row.detail} /></td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
        <div className="archive-cards">
          {ARCHIVE_ROWS.map((row) => (
            <article key={row.source} className="info-card">
              <h4><BidiText text={row.source} /></h4>
              <p className="badge"><BidiText text={row.availability} /></p>
              <p><BidiText text={row.detail} /></p>
            </article>
          ))}
        </div>
      </section>

      <section id="next-steps" className="roots-section">
        <h3>צעדי המשך</h3>
        <ol className="next-steps">
          {NEXT_STEPS.map((step) => (
            <li key={step.n}>
              <strong>{step.title}</strong>
              <p><BidiText text={step.body} /></p>
            </li>
          ))}
        </ol>
        <h4>קישורי מקור ישירים</h4>
        <ul className="source-list roots-sources">
          {SOURCE_LINKS.map((link) => (
            <li key={link.url}>
              <a href={link.url} target="_blank" rel="noreferrer">{link.label}</a>
              <span className="source-url">{link.url}</span>
            </li>
          ))}
        </ul>
        <button type="button" className="primary-btn roots-back-bottom" onClick={onBackToTree}>
          חזרה לעץ המשפחה
        </button>
      </section>
    </article>
  )
}
