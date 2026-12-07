(function () {
  var overlay = document.createElement('div');
  overlay.className = 'shot-lightbox';

  var img = document.createElement('img');
  overlay.appendChild(img);

  var closeButton = document.createElement('button');
  closeButton.type = 'button';
  closeButton.className = 'shot-lightbox-close';
  closeButton.setAttribute('aria-label', 'Close zoomed image');
  closeButton.textContent = '✕';
  overlay.appendChild(closeButton);

  document.body.appendChild(overlay);

  var lastFocused = null;

  function close() {
    overlay.classList.remove('open');
    img.src = '';
    if (lastFocused) { lastFocused.focus(); }
  }

  function open(source) {
    lastFocused = source;
    img.src = source.src;
    img.alt = source.alt;
    overlay.classList.add('open');
    closeButton.focus();
  }

  document.addEventListener('click', function (event) {
    var shotImg = event.target.closest ? event.target.closest('figure.shot img') : null;
    if (shotImg) {
      open(shotImg);
      return;
    }
    if (event.target === overlay || event.target === img) {
      close();
    }
  });

  document.addEventListener('keydown', function (event) {
    if (event.key === 'Escape' && overlay.classList.contains('open')) {
      close();
      return;
    }
    if (event.key !== 'Enter' && event.key !== ' ') { return; }
    var shotImg = event.target.closest ? event.target.closest('figure.shot img') : null;
    if (shotImg) {
      event.preventDefault();
      open(shotImg);
    }
  });

  closeButton.addEventListener('click', close);
})();
