const REPO = 'shmuelse/family-roots-archive'
const TOKEN_KEY = 'family-roots-gh-token'
const API = 'https://api.github.com'

export interface RepoAuth {
  login: string
  push: boolean
}

function headers(token: string): HeadersInit {
  return {
    Accept: 'application/vnd.github+json',
    Authorization: `Bearer ${token}`,
    'X-GitHub-Api-Version': '2022-11-28',
  }
}

export function readStoredToken(): string {
  return sessionStorage.getItem(TOKEN_KEY) || localStorage.getItem(TOKEN_KEY) || ''
}

export function storeToken(token: string, persist: boolean) {
  sessionStorage.setItem(TOKEN_KEY, token)
  if (persist) localStorage.setItem(TOKEN_KEY, token)
  else localStorage.removeItem(TOKEN_KEY)
}

export function clearToken() {
  sessionStorage.removeItem(TOKEN_KEY)
  localStorage.removeItem(TOKEN_KEY)
}

export async function verifyPushAccess(token: string): Promise<RepoAuth> {
  const response = await fetch(`${API}/repos/${REPO}`, { headers: headers(token) })
  if (response.status === 401) {
    throw new Error('האסימון אינו תקף. בדקו שהעתקתם אותו במלואו.')
  }
  if (response.status === 403 || response.status === 404) {
    throw new Error('אין גישה למאגר. יש להשתמש באסימון Fine-Grained המוגבל למאגר family-roots-archive.')
  }
  if (!response.ok) {
    throw new Error('בדיקת ההרשאות מול GitHub נכשלה. נסו שוב.')
  }
  const payload = (await response.json()) as {
    permissions?: { push?: boolean }
    owner?: { login?: string }
  }
  if (payload.permissions?.push !== true) {
    throw new Error('האסימון אומת, אך אין הרשאת כתיבה (push) למאגר. רק בעל המאגר ומשתפי פעולה שהוזמנו במפורש רשאים לערוך.')
  }
  const userResponse = await fetch(`${API}/user`, { headers: headers(token) })
  const user = userResponse.ok ? ((await userResponse.json()) as { login?: string }) : {}
  return { login: user.login || payload.owner?.login || 'editor', push: true }
}

function toBase64(text: string): string {
  const bytes = new TextEncoder().encode(text)
  let binary = ''
  bytes.forEach((byte) => {
    binary += String.fromCharCode(byte)
  })
  return btoa(binary)
}

export async function fetchFamilyFileSha(token: string, path: string): Promise<string> {
  const current = await fetch(`${API}/repos/${REPO}/contents/${path}?ref=main`, {
    headers: headers(token),
  })
  if (!current.ok) {
    throw new Error('לא ניתן לקרוא את קובץ הנתונים הנוכחי מ־GitHub.')
  }
  const currentJson = (await current.json()) as { sha: string }
  return currentJson.sha
}

export async function saveFamilyJson(
  token: string,
  path: string,
  content: string,
  message: string,
  expectedSha: string,
): Promise<{ url: string; sha: string }> {
  const currentSha = await fetchFamilyFileSha(token, path)
  if (currentSha !== expectedSha) {
    throw new Error('קובץ הנתונים ב־main השתנה מאז פתיחת העריכה. רעננו את הדף, טענו מחדש את הנתונים, ואז שמרו שוב.')
  }
  const response = await fetch(`${API}/repos/${REPO}/contents/${path}`, {
    method: 'PUT',
    headers: {
      ...headers(token),
      'Content-Type': 'application/json',
    },
    body: JSON.stringify({
      message,
      content: toBase64(content),
      sha: expectedSha,
      branch: 'main',
    }),
  })
  if (!response.ok) {
    const error = (await response.json().catch(() => ({}))) as { message?: string }
    throw new Error(error.message || 'השמירה ל־GitHub נכשלה.')
  }
  const result = (await response.json()) as {
    commit?: { html_url?: string }
    content?: { sha?: string }
  }
  return {
    url: result.commit?.html_url || `https://github.com/${REPO}`,
    sha: result.content?.sha || expectedSha,
  }
}
