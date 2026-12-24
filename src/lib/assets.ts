export function assetUrl(path: string): string {
  const clean = path.replace(/^\//, '')
  return `${import.meta.env.BASE_URL}${clean}`
}

export function dataUrl(): string {
  return assetUrl('data/family-tree.json')
}
