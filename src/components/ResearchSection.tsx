import type { FamilyData } from '../types'

export function ResearchSection({ data }: { data: FamilyData }) {
  return (
    <section className="content-section">
      <div className="section-intro">
        <h2>קצוות חוט ומחקר פתוח</h2>
        <p>כאן מוסבר איך הגענו שני דורות אחורה בבית פרוסטק, עד יוסל הראשון משומיאץ׳ בסביבות 1790, לפי רשימות הרביזיה של 1851 ו־1858. עוד מפורטים רישום הנישואין של 1893, מצבת סימא רחל בקלימוביץ׳, האח שלמה פרוסטקוב מלנינגרד, ותיק החיפוש 96403. בקשר ריבקין–פרוסטקוב מופרדים מסמכים ראשוניים משאלות פתוחות, כולל כרטיס יצחק ריפקין מזלצבורג ב־1947 ותיקי המשרד הארצישראלי בפריז מ־1949. לפי עץ סנטרופה, רישא רחל ריבקין נפטרה ב־1920 בחוטימסק; שם נעוריה טרם אומת במסמך ראשוני.</p>
      </div>
      <div className="card-grid research-grid">
        {data.researchLeads.map((lead) => (
          <article
            key={lead.id}
            className={`info-card research-card ${lead.points && lead.points.length > 0 ? 'research-card-wide' : ''}`}
          >
            <span className="badge">{lead.badge}</span>
            <h3>{lead.title}</h3>
            <p>{lead.body}</p>
            {lead.points && lead.points.length > 0 && (
              <ol className="research-points">
                {lead.points.map((point) => (
                  <li key={point}>{point}</li>
                ))}
              </ol>
            )}
            {lead.links.length > 0 && (
              <ul className="source-list">
                {lead.links.map((link) => (
                  <li key={link.url}>
                    <a href={link.url} target="_blank" rel="noreferrer">{link.label}</a>
                  </li>
                ))}
              </ul>
            )}
          </article>
        ))}
      </div>
    </section>
  )
}
