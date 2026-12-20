/* Progressive enhancements for native, bilingual article figures. */
(() => {
  'use strict';
  const article = document.querySelector('.royale-article');
  if (!article) return;

  // Keep figure links useful even when their technical context is folded away.
  const revealHash = () => {
    let id;
    try { id = decodeURIComponent(location.hash.slice(1)); } catch { return; }
    const target = id && document.getElementById(id);
    if (!target || !article.contains(target)) return;
    let opened = false;
    for (let parent = target.parentElement; parent && parent !== article; parent = parent.parentElement) {
      if (parent.tagName === 'DETAILS' && !parent.open) {
        parent.open = true;
        opened = true;
      }
    }
    if (opened) requestAnimationFrame(() => target.scrollIntoView({ block: 'start' }));
  };
  revealHash();
  window.addEventListener('hashchange', revealHash);

  // Print the complete article, then restore the reader's disclosure choices.
  const printStates = new Map();
  window.addEventListener('beforeprint', () => {
    article.querySelectorAll('.royale-depth, .rn-data').forEach(details => {
      if (!printStates.has(details)) printStates.set(details, details.open);
      details.open = true;
    });
  });
  window.addEventListener('afterprint', () => {
    printStates.forEach((open, details) => { details.open = open; });
    printStates.clear();
  });

  article.querySelectorAll('[data-native="atlas"]').forEach(figure => {
    const places = window.SZLandmarks;
    if (!Array.isArray(places) || places.length !== 52) return;
    const lang = article.lang === 'zh-CN' ? 'zh' : 'en';
    const controls = figure.querySelector('.rn-controls');
    const buttons = Array.from(controls.querySelectorAll('button'));
    const cards = figure.querySelectorAll('.rn-landmarks a');
    const select = button => {
      const rank = button.textContent;
      // The game indexes each suit from 2 to A. The gallery starts with aces.
      const offset = (buttons.indexOf(button) + 12) % 13;
      buttons.forEach(item => {
        item.tabIndex = item === button ? 0 : -1;
        item.setAttribute('aria-pressed', String(item === button));
      });
      cards.forEach((link, suit) => {
        const face = link.querySelector('.rn-card');
        const url = new URL(link.href);
        const key = url.searchParams.get('card').split('-')[0] + '-' + rank;
        url.searchParams.set('card', key);
        link.href = url.href;
        face.dataset.rank = rank;
        face.setAttribute('aria-label', rank + face.dataset.suit);
        face.querySelector('b').textContent = rank;
        face.style.setProperty('--plate', 'url(/3card-royale/v3/landmarks/' + key + '.svg)');
        link.lastElementChild.textContent = places[suit * 13 + offset][lang];
      });
    };
    controls.hidden = false;
    select(buttons[0]);
    buttons.forEach(button => button.addEventListener('click', () => select(button)));
    controls.addEventListener('keydown', event => {
      const index = buttons.indexOf(event.target);
      const dest = { ArrowLeft: index - 1, ArrowRight: index + 1, Home: 0, End: buttons.length - 1 }[event.key];
      if (!Number.isInteger(dest)) return;
      event.preventDefault();
      const button = buttons[(dest + buttons.length) % buttons.length];
      select(button);
      button.focus();
    });
  });

  article.querySelectorAll('[data-native="theme"]').forEach(figure => {
    const controls = figure.querySelector('.rn-controls');
    controls.hidden = false;
    controls.addEventListener('click', event => {
      const button = event.target.closest('button[data-tone]');
      if (!button) return;
      figure.dataset.tone = button.dataset.tone;
      controls.querySelectorAll('button').forEach(item => {
        item.setAttribute('aria-pressed', String(item === button));
      });
    });
    const convert = figure.querySelector('.rn-convert');
    if (!convert) return;
    const initialLabel = convert.textContent;
    convert.parentElement.hidden = false;
    convert.addEventListener('click', () => {
      const active = figure.classList.toggle('is-wild');
      convert.setAttribute('aria-pressed', String(active));
      convert.textContent = active ? convert.dataset.revert : initialLabel;
    });
  });

  article.querySelectorAll('[data-native="sharing"]').forEach(figure => {
    const controls = figure.querySelector('.rn-share-tabs');
    const panels = Array.from(figure.querySelectorAll('.rn-share-panel'));
    const select = name => {
      panels.forEach(panel => { panel.hidden = panel.dataset.share !== name; });
      controls.querySelectorAll('button').forEach(button => {
        button.setAttribute('aria-pressed', String(button.dataset.share === name));
      });
    };
    const selectHash = () => {
      const panel = panels.find(item => '#' + item.id === location.hash);
      if (panel) select(panel.dataset.share);
    };
    controls.hidden = false;
    select('recap');
    selectHash();
    window.addEventListener('hashchange', selectHash);
    controls.addEventListener('click', event => {
      const button = event.target.closest('button[data-share]');
      if (button) select(button.dataset.share);
    });
  });

})();
