import { isolateLtrRuns } from '../lib/family'

export function BidiText({ text }: { text: string }) {
  return <>{isolateLtrRuns(text)}</>
}
