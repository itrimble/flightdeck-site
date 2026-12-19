// Enhance the prerendered page after the shared kit hydrates it.
(() => {
  function pauseOthers(current) {
    for (const movie of document.querySelectorAll('video')) {
      if (movie !== current && !movie.paused) movie.pause()
    }
  }
  const observer = new IntersectionObserver(entries => {
    for (const entry of entries) {
      if (!entry.isIntersecting && !entry.target.paused && !document.fullscreenElement) entry.target.pause()
    }
  })
  for (const video of document.querySelectorAll('video')) observer.observe(video)
  document.addEventListener('play', event => pauseOthers(event.target), true)
  document.addEventListener('visibilitychange', () => {
    if (document.hidden) pauseOthers()
  })
  const motion = matchMedia('(prefers-reduced-motion: reduce)')
  motion.addEventListener?.('change', event => {
    if (event.matches) pauseOthers()
  })
  function enhance() {
    for (const video of document.querySelectorAll('main video')) {
      const frame = video.parentElement
      const canExpand = document.fullscreenEnabled && frame.requestFullscreen
      if (!canExpand && !video.webkitEnterFullscreen) continue
      const expand = document.createElement('button')
      expand.type = 'button'
      expand.className = 'expand'
      expand.textContent = 'Full screen'
      expand.onclick = async () => {
        try {
          if (document.fullscreenElement === frame) await document.exitFullscreen()
          else if (canExpand) await frame.requestFullscreen()
          else video.webkitEnterFullscreen()
        } catch {
          // Retain the browser controls if an embedded browser blocks full screen.
          video.controls = true
          expand.hidden = true
        }
      }
      frame.addEventListener('fullscreenchange', () => {
        expand.textContent = document.fullscreenElement === frame ? 'Exit full screen' : 'Full screen'
      })
      frame.append(expand)
    }
    for (const link of document.querySelectorAll('a[href="#tour"]')) {
      link.addEventListener('click', event => {
        if (event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return
        const video = document.querySelector('#tour video')
        if (!video || !video.paused) return
        // Use the player's own loading state, so entering the viewport cannot
        // reset an explicit Play request when reduced motion is enabled.
        video.parentElement.querySelector('button[aria-label]')?.click()
      })
    }
    if (!window.HTMLDialogElement) return
    const items = [...document.querySelectorAll('main figure img')]
    if (!items.length) return
    const box = document.createElement('dialog')
    box.className = 'lightbox'
    box.setAttribute('aria-labelledby', 'photo-caption')
    const row = document.createElement('div')
    const image = document.createElement('img')
    const caption = document.createElement('p')
    caption.id = 'photo-caption'
    const close = document.createElement('button')
    close.textContent = 'Close ×'
    close.autofocus = true
    close.addEventListener('click', () => box.close())
    const prev = document.createElement('button')
    const next = document.createElement('button')
    prev.textContent = '← Previous'
    next.textContent = 'Next →'
    if (items.length > 1) row.append(prev, next)
    row.append(close)
    box.append(row, image, caption)
    document.body.append(box)
    let index = 0
    let trigger
    function show(at) {
      index = (at + items.length) % items.length
      const shot = items[index]
      image.src = shot.currentSrc || shot.src
      image.alt = shot.alt
      caption.textContent = shot.closest('figure').querySelector('figcaption')?.textContent || shot.alt
    }
    prev.onclick = () => show(index - 1)
    next.onclick = () => show(index + 1)
    box.addEventListener('keydown', e => {
      if (e.key === 'ArrowLeft') show(index - 1)
      if (e.key === 'ArrowRight') show(index + 1)
    })
    box.addEventListener('click', event => {
      if (event.target !== box) return
      const bounds = box.getBoundingClientRect()
      if (event.clientX < bounds.left || event.clientX > bounds.right ||
          event.clientY < bounds.top || event.clientY > bounds.bottom) box.close()
    })
    box.addEventListener('close', () => {
      document.documentElement.classList.remove('viewing')
      trigger?.focus({ preventScroll: true })
    })
    items.forEach((shot, i) => {
      shot.tabIndex = 0
      shot.setAttribute('role', 'button')
      shot.setAttribute('aria-label', 'Enlarge image. ' + shot.alt)
      shot.setAttribute('aria-haspopup', 'dialog')
      shot.addEventListener('click', () => {
        trigger = shot
        pauseOthers()
        show(i)
        document.documentElement.classList.add('viewing')
        box.showModal()
      })
      shot.addEventListener('keydown', event => {
        if (event.key === 'Enter' || event.key === ' ') {
          event.preventDefault()
          shot.click()
        }
      })
    })
  }
  enhance()
})()
