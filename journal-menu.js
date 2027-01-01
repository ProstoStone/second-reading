(() => {
  // Shared consent-gated analytics; no vendor request before consent.
  if(location.origin==='https://prostostone.github.io'&&!window.ecosystemAnalytics&&!document.getElementById('mf-ecosystem-analytics-loader')){
    const analytics=document.createElement('script');analytics.id='mf-ecosystem-analytics-loader';analytics.src='/assets/ecosystem-analytics.js';analytics.async=true;document.head.appendChild(analytics);
  }
  const viewport = window.matchMedia('(max-width: 560px)');
  document.querySelectorAll('header[data-journal-menu]').forEach(header => {
    const actions = header.querySelector('.journal-header-actions');
    const nav = header.querySelector('#journal-navigation');
    if (!actions || !nav) return;
    // Create after parsing: early experiments bind to their original first button.
    const button = document.createElement('button');
    const label = document.documentElement.lang === 'en' ? 'Menu' : 'Меню';
    button.type = 'button';
    button.className = 'journal-menu-toggle';
    button.setAttribute('aria-controls', nav.id);
    button.setAttribute('aria-label', label);
    button.title = label;
    button.innerHTML = '<svg class="menu-open-icon" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg><svg class="menu-close-icon" aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"><path d="m6 6 12 12M18 6 6 18"/></svg>';
    actions.append(button);
    function setOpen(open) {
      open = !!open && viewport.matches;
      header.dataset.menuOpen = String(open);
      button.setAttribute('aria-expanded', String(open));
    }
    button.addEventListener('click', event => {
      setOpen(header.dataset.menuOpen !== 'true');
      // Keyboard activation starts at the menu links, which precede the toggle in the DOM.
      if (event.detail === 0 && header.dataset.menuOpen === 'true') {
        const firstLink = nav.querySelector('a[href]');
        if (firstLink) firstLink.focus();
      }
    });
    nav.addEventListener('click', event => {
      if (event.target.closest('a')) setOpen(false);
    });
    document.addEventListener('click', event => {
      if (!header.contains(event.target)) setOpen(false);
    });
    document.addEventListener('keydown', event => {
      if (event.key === 'Escape' && header.dataset.menuOpen === 'true') {
        setOpen(false);
        button.focus();
      }
    });
    const closeOnWide = () => { if (!viewport.matches) setOpen(false); };
    if (viewport.addEventListener) viewport.addEventListener('change', closeOnWide);
    else viewport.addListener(closeOnWide);
    setOpen(false);
    header.dataset.menuReady = '';
  });
})();
