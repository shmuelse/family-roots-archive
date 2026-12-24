import type { FamilyData } from '../types'

export function ResearchSection({ data }: { data: FamilyData }) {
  return (
    <section className="content-section">
      <div className="section-intro">
        <h2>קצוות חוט ומחקר פתוח</h2>
        <p>כאן מוסבר איך הגענו למסקנות על יסל (יוסף) פרוסטק ועל שם המשפחה פרוסטק / פרוסטקוב, ומה עדיין פתוח בקשר ריבקין–פרוסטקוב. לפי עץ סנטרופה, רישא רחל ריבקין נפטרה ב־1920 בחוטימסק; שם נעוריה טרם אומת במסמך ראשוני. שבעת ילדי נחמן יהושע ורישא רחל, ויומן הבדיקות מ־24.12.2026, מפורטים בכרטיסים נפרדים. באותו יום התקבלו גם תצלום מנחם מענדל לייב סופר פרוסטקוב, סריקת שינוי השם בעתון הרשמי משנת 1936, ושתי תמונות חתונת ריבקין בכפר חב״ד. תצלום הדיוקן מארכיון דוד תדהר נמצא והתקבל ב־24.12.2026, ונותר רק תיקון שנת הפטירה בקטלוג הספרייה הלאומית.</p>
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
