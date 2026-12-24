import type { FamilyData } from '../types'

export function ResearchSection({ data }: { data: FamilyData }) {
  return (
    <section className="content-section">
      <div className="section-intro">
        <h2>קצוות חוט ומחקר פתוח</h2>
        <p>הפריטים במדור זה מסומנים במפורש כמחקר פתוח שטרם אומת, ואינם חלק מהעובדות המאומתות בעץ.</p>
      </div>
      <div className="card-grid">
        {data.researchLeads.map((lead) => (
          <article key={lead.id} className="info-card research-card">
            <span className="badge">{lead.badge}</span>
            <h3>{lead.title}</h3>
            <p>{lead.body}</p>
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
