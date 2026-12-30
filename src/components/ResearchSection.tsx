import type { FamilyData } from '../types'
import { BidiText } from './BidiText'

export function ResearchSection({
  data,
  onOpenRootsResearch,
}: {
  data: FamilyData
  onOpenRootsResearch: () => void
}) {
  return (
    <section className="content-section">
      <div className="section-intro">
        <h2>קצוות חוט ומחקר פתוח</h2>
        <p><BidiText text="כאן מוסבר איך הגענו שני דורות אחורה בבית פרוסטק, עד יוסל הראשון משומיאץ׳ בסביבות 1790, לפי רשימות הרביזיה של 1851 ו־1858. עוד מפורטים רישום הנישואין של 1893, מצבת סימא רחל בקלימוביץ׳, מצבת חיה שרה אזימוב בת ר׳ צבי בקלימוביץ׳ (מצבה מס׳ 134), המצבה הכפולה של משה ניסן ב״ר זלמן אזימוב ובנו ר׳ צבי הירש אזימוב (מצבה מס׳ 244), מצבת ר׳ יהושע זעליג הכהן ריבקין (מצבה מס׳ 325), תשורת ״מיר זיינען פון קלימוביץ׳״ (קמינצקי, 2023), מפת הארכיון של ניאב מינסק פונד 2406 ופונד 2151, האח שלמה זלמן פרוסטקוב מלנינגרד, תיק החיפוש 96403, מצבות Gravlov בסנט פטרסבורג, ורשימות הפינוי של יד ושם לאוסה מ־1942. בקשר ריבקין–פרוסטקוב מופרדים מסמכים ראשוניים משאלות פתוחות, כולל כרטיס יצחק ריפקין מזלצבורג ב־1947, תיקי המשרד הארצישראלי בפריז מ־1949, זיהוי התמונה הצבעונית כחתונת מרדכי (מוטקה) ציבין ב־28.12.2026, וזיהוי התמונה בשחור־לבן עם ר' שלמה מנחם מענדל אזימוב ושיינא ריבקין לבית אזימוב. באותו יום נמסרה עדות פריידא לוין: ״פרוסטקוב זה מצד אמא שלי ולא מצד אבא שלי״. הכיוון המוביל עבר אל משפחת משה ניסן וחיה שרה אזימוב מקלימוביץ׳. ייחוס חיה שרה נשאר במחלוקת: התשורה אומרת בת ברוך צדוק, המצבה אומרת בת ר׳ צבי, והשערת העבודה היא שברוך צדוק היה אב חורג. ההשערה הישנה של רישא רחל אינה עוד הכיוון המוביל. לפי עץ סנטרופה, רישא רחל ריבקין נפטרה ב־1920 בחוטימסק; שם נעוריה טרם אומת במסמך ראשוני." /></p>
        <p>
          <button type="button" className="primary-btn" onClick={onOpenRootsResearch}>
            לדף מחקר השורשים: עובדות מול קצות חוט פתוחים
          </button>
        </p>
      </div>
      <div className="card-grid research-grid">
        {data.researchLeads.map((lead) => (
          <article
            key={lead.id}
            className={`info-card research-card ${lead.points && lead.points.length > 0 ? 'research-card-wide' : ''}`}
          >
            <span className="badge"><BidiText text={lead.badge} /></span>
            <h3><BidiText text={lead.title} /></h3>
            <p><BidiText text={lead.body} /></p>
            {lead.points && lead.points.length > 0 && (
              <ol className="research-points">
                {lead.points.map((point) => (
                  <li key={point}><BidiText text={point} /></li>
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
