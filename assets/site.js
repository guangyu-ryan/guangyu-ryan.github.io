'use strict';
document.body.classList.add('js');
const menuButton = document.querySelector('.menu-toggle');
const nav = document.querySelector('.main-nav');
const closeMenu = () => {
  nav?.classList.remove('is-open');
  menuButton?.setAttribute('aria-expanded', 'false');
};
menuButton?.addEventListener('click', () => {
  const open = menuButton.getAttribute('aria-expanded') !== 'true';
  menuButton.setAttribute('aria-expanded', String(open));
  nav.classList.toggle('is-open', open);
});
nav?.addEventListener('click', event => {
  if (event.target.closest('a')) closeMenu();
});
document.addEventListener('keydown', event => {
  if (event.key === 'Escape' && menuButton?.getAttribute('aria-expanded') === 'true') {
    closeMenu();
    menuButton.focus();
  }
});
document.addEventListener('click', event => {
  if (!event.target.closest('.header-inner')) closeMenu();
});
window.matchMedia('(max-width: 590px)').addEventListener('change', closeMenu);

// Publications are rendered in HTML; search progressively enhances the archive.
const search = document.querySelector('#publication-search');
const year = document.querySelector('#publication-year');
const clear = document.querySelector('#clear-filters');
const count = document.querySelector('#result-count');
const empty = document.querySelector('#empty-state');
if (search && year) {
  const rows = [...document.querySelectorAll('[data-publication]')];
  const groups = [...document.querySelectorAll('[data-year-group]')];
  const params = new URLSearchParams(location.search);
  search.value = params.get('q') || '';
  const requestedYear = params.get('year');
  if ([...year.options].some(option => option.value === requestedYear)) year.value = requestedYear;
  const filter = (updateUrl = true) => {
    const terms = search.value.trim().toLocaleLowerCase().split(/\s+/).filter(Boolean);
    let shown = 0;
    for (const row of rows) {
      const text = row.textContent.toLocaleLowerCase();
      const matches = terms.every(term => text.includes(term)) && (!year.value || row.dataset.year === year.value);
      row.hidden = !matches;
      if (matches) shown++;
    }
    for (const group of groups) group.hidden = ![...group.querySelectorAll('[data-publication]')].some(row => !row.hidden);
    count.textContent = `Showing ${shown} of ${rows.length} publications`;
    empty.hidden = shown > 0;
    if (updateUrl) {
      const url = new URL(location.href);
      if (search.value.trim()) url.searchParams.set('q', search.value.trim());
      else url.searchParams.delete('q');
      if (year.value) url.searchParams.set('year', year.value);
      else url.searchParams.delete('year');
      history.replaceState(null, '', url.pathname + url.search + url.hash);
    }
  };
  search.addEventListener('input', () => filter());
  year.addEventListener('change', () => filter());
  clear.addEventListener('click', () => {
    search.value = '';
    year.value = '';
    filter();
    search.focus();
  });
  filter(false);
  document.querySelector('.filter-bar').hidden = false;
}

const copyButton = document.querySelector('#copy-citation');
copyButton?.addEventListener('click', async () => {
  try {
    await navigator.clipboard.writeText(document.querySelector('#citation').textContent.trim());
    copyButton.textContent = 'Copied';
  } catch {
    const selection = window.getSelection();
    const range = document.createRange();
    range.selectNodeContents(document.querySelector('#citation'));
    selection.removeAllRanges();
    selection.addRange(range);
    copyButton.textContent = 'Selected — press Ctrl/Cmd+C';
  }
});
