/* Unlisted appointment form: steps, package-driven questions, photo shrinking. */
(function () {
  'use strict';
  var root = document.getElementById('af');
  if (!root) return;
  var data = JSON.parse(document.getElementById('af-data').textContent);
  var form = root.querySelector('form');
  var $ = function (s) { return root.querySelector(s); };
  var $$ = function (s, el) { return Array.prototype.slice.call((el || root).querySelectorAll(s)); };
  var steps = $$('.qf-step');
  var next = $('[data-next]'), back = $('[data-back]'), send = $('[data-submit]'), formErr = $('[data-form-err]');
  var current = 0, photos = [], busy = 0;
  var SHOP = 'Dropping off at the shop';

  function picked(name) {
    return $$('input[name="' + name + '"]:checked').map(function (i) { return i.value; });
  }
  function toggle(el, on) {
    el.hidden = !on;
    // Disabled fields are neither validated nor sent.
    $$('input,textarea', el).forEach(function (i) { i.disabled = !on; });
  }

  // Everything that depends on earlier answers.
  function sync() {
    var slug = picked('service')[0], svc = data.services[slug];
    $$('.af-scope').forEach(function (el) { el.hidden = el.dataset.for !== slug; });
    $('[data-addons]').hidden = !(svc && svc.addons.length);
    $$('[data-addon]').forEach(function (el) { toggle(el, !!svc && svc.addons.indexOf(el.dataset.addon) > -1); });
    $$('[data-ask]').forEach(function (el) { toggle(el, !!svc && svc.asks.indexOf(el.dataset.ask) > -1); });
    var size = picked('size')[0];
    if (size) $('[data-clay]').textContent = '$' + data.clay[size];
    var shopOnly = !!svc && svc.where === 'shop', place = picked('place')[0];
    toggle($('[data-place-pick]'), !shopOnly);
    $('[data-shop]').hidden = !(shopOnly || place === SHOP);
    toggle($('[data-mobile]'), !shopOnly && !!place && place !== SHOP);
    var hz = picked('hazards');
    toggle($('[data-hazard-notes]'), hz.length > 0 && hz.indexOf(data.none) < 0);
  }

  function digits(v) { return v.replace(/\D/g, '').replace(/^1(?=\d{10}$)/, ''); }
  function fieldOk(i) {
    var v = i.value.trim(), ok = true;
    if (i.required && !v) ok = false;
    else if (i.name === 'phone') ok = digits(v).length === 10;
    else if (i.name === 'email' && v) ok = /^[^@\s]+@[^@\s]+\.[A-Za-z]{2,}$/.test(v);
    i.closest('.fld').classList.toggle('err', !ok);
    i.setAttribute('aria-invalid', String(!ok));
    return ok;
  }
  function check(n) {
    var bad = null;
    $$('[data-need], .fld input', steps[n]).forEach(function (el) {
      var ok;
      if (el.dataset.need) {
        var first = el.querySelector('input');
        ok = first.disabled || picked(el.dataset.need).length > 0;
        el.classList.toggle('err', !ok);
        if (!ok) bad = bad || first;
      } else if (!el.disabled && !fieldOk(el)) bad = bad || el;
    });
    if (bad) {
      bad.focus({ preventScroll: true });
      (bad.closest('.grp,.fld') || bad).scrollIntoView({ block: 'center' });
    }
    return !bad;
  }
  function show(n, focus) {
    current = n;
    steps.forEach(function (s, i) { s.classList.toggle('active', i === n); });
    back.hidden = n === 0;
    next.hidden = n === steps.length - 1;
    send.hidden = n !== steps.length - 1;
    formErr.hidden = true;
    $('.qf-bar i').style.width = (n + 1) / steps.length * 100 + '%';
    $('[data-title-el]').textContent = steps[n].dataset.title;
    $('[data-num]').textContent = n + 1;
    if (focus) {
      window.scrollTo(0, root.getBoundingClientRect().top + window.pageYOffset - 90);
      steps[n].querySelector('legend').focus({ preventScroll: true });
    }
  }

  // ── Photos: shrink to about 1400px so six fit under the upload limit ──
  var msg = $('[data-photo-msg]');
  function shrink(file) {
    return new Promise(function (resolve, reject) {
      var url = URL.createObjectURL(file), img = new Image();
      img.onload = function () {
        var out = '', side = 1400;
        for (var tries = 0; tries < 4; tries++, side *= 0.75) {
          var k = Math.min(1, side / Math.max(img.width, img.height));
          var c = document.createElement('canvas');
          c.width = Math.round(img.width * k); c.height = Math.round(img.height * k);
          c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
          out = c.toDataURL('image/jpeg', 0.72);
          if (out.length < 640000) break;
        }
        URL.revokeObjectURL(url);
        out.length < 640000 ? resolve(out) : reject();
      };
      img.onerror = function () { URL.revokeObjectURL(url); reject(); };
      img.src = url;
    });
  }
  function drawThumbs() {
    var box = $('[data-thumbs]');
    box.textContent = '';
    photos.forEach(function (src, i) {
      var b = document.createElement('button'), im = document.createElement('img'), x = document.createElement('span');
      b.type = 'button'; b.setAttribute('aria-label', 'Remove photo ' + (i + 1));
      im.src = src; im.alt = ''; x.textContent = '×';
      b.appendChild(im); b.appendChild(x);
      b.onclick = function () { photos.splice(photos.indexOf(src), 1); msg.textContent = ''; drawThumbs(); };
      box.appendChild(b);
    });
  }
  $('[data-photos]').addEventListener('change', function () {
    var input = this, max = +input.dataset.max, files = Array.prototype.slice.call(input.files);
    var room = max - photos.length - busy, over = files.length > room, failed = 0;
    files = files.slice(0, Math.max(0, room));
    input.value = '';
    busy += files.length;
    msg.textContent = files.length ? 'Adding photos…' : '';
    Promise.all(files.map(function (f) {
      return shrink(f).then(function (p) { photos.push(p); }, function () { failed++; })
        .then(function () { busy--; });
    })).then(function () {
      drawThumbs();
      msg.textContent = (failed ? "Some photos couldn't be added. You can text those to us. " : '') +
        (over ? 'You can add up to ' + max + ' photos.' : '');
    });
  });

  form.addEventListener('change', function (e) {
    var t = e.target;
    if (t.name === 'hazards' && t.checked) {
      $$('input[name="hazards"]').forEach(function (i) {
        if (i !== t && (t.value === data.none || i.value === data.none)) i.checked = false;
      });
    }
    var need = t.closest('[data-need]');
    if (need) need.classList.remove('err');
    sync();
  });
  form.addEventListener('input', function (e) {
    var f = e.target.closest('.fld.err');
    if (f && e.target.tagName === 'INPUT') fieldOk(e.target);
  });
  form.addEventListener('keydown', function (e) {
    if (e.key === 'Enter' && e.target.tagName === 'INPUT' && current < steps.length - 1) { e.preventDefault(); next.click(); }
  });
  next.addEventListener('click', function () { if (check(current)) show(current + 1, true); });
  back.addEventListener('click', function () { show(current - 1, true); });

  function fail(text) {
    formErr.textContent = text; formErr.hidden = false;
    send.disabled = false; send.textContent = 'Sign and Send';
  }
  form.addEventListener('submit', function (e) {
    e.preventDefault();
    if (send.disabled) return;
    for (var i = 0; i < steps.length; i++) {
      if (!check(i)) { show(i, true); check(i); return; }
    }
    if (busy) return fail('Your photos are still loading. Try again in a second.');
    var body = new FormData(form);
    photos.forEach(function (p) { body.append('photos', p); });
    formErr.hidden = true; send.disabled = true; send.textContent = 'Sending…';
    fetch(form.action, { method: 'POST', body: body })
      .then(function (r) { return r.json(); })
      .then(function (j) {
        if (j.ok) {
          $('[data-photos-lost]').hidden = !j.photos_lost;
          root.classList.add('done');
          root.querySelector('.qf-progress').hidden = true;
          window.scrollTo(0, 0);
        } else if (j.errors) fail(Object.keys(j.errors).map(function (k) { return j.errors[k]; }).join(' '));
        else throw new Error('delivery');
      })
      .catch(function () {
        fail("That didn't send. Your answers are still here, so try again, or call or text us at (216) 903-4783.");
      });
  });

  sync();
  show(0, false);
})();
