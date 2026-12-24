import { useEffect, useState } from 'react'

const DISMISS_KEY = 'family-roots-install-dismissed'

interface BeforeInstallPromptEvent extends Event {
  prompt: () => Promise<void>
  userChoice: Promise<{ outcome: 'accepted' | 'dismissed' }>
}

export function InstallBanner() {
  const [deferred, setDeferred] = useState<BeforeInstallPromptEvent | null>(null)
  const [visible, setVisible] = useState(false)

  useEffect(() => {
    if (window.matchMedia('(display-mode: standalone)').matches) return
    if (localStorage.getItem(DISMISS_KEY) === '1') return

    const onPrompt = (event: Event) => {
      event.preventDefault()
      setDeferred(event as BeforeInstallPromptEvent)
      setVisible(true)
    }
    window.addEventListener('beforeinstallprompt', onPrompt)
    return () => window.removeEventListener('beforeinstallprompt', onPrompt)
  }, [])

  if (!visible || !deferred) return null

  const dismiss = () => {
    localStorage.setItem(DISMISS_KEY, '1')
    setVisible(false)
    setDeferred(null)
  }

  const install = async () => {
    await deferred.prompt()
    await deferred.userChoice
    dismiss()
  }

  return (
    <div className="install-banner" role="dialog" aria-label="התקנת האפליקציה">
      <p>אפשר להתקין את ארכיון המשפחה כאפליקציה במסך הבית, לקריאה נוחה גם בלי דפדפן.</p>
      <div>
        <button type="button" className="primary-btn" onClick={install}>
          התקן כאפליקציה
        </button>
        <button type="button" className="ghost-btn" onClick={dismiss}>
          לא עכשיו
        </button>
      </div>
    </div>
  )
}
