/* Animación "un proceso a la vez": Entender, Elegir, Construir, Entregar.
   Sin librerías. Estado calculado por tiempo; ciclo de 12 s. */
(function () {
  var fig = document.querySelector('.flow');
  if (!fig) return;
  var steps = fig.getAttribute('data-steps').split('|');
  var num = fig.querySelector('.flow-n');
  var name = fig.querySelector('.flow-name');
  var q = function (s) { return fig.querySelector(s); };
  var A = q('#fA'), D = q('#fD'), B = q('#fB'), S = q('#fS');
  var dot = q('#fDot'), nodes = fig.querySelectorAll('.fn');
  var corners = fig.querySelectorAll('.fc');
  var today = q('#fToday'), after = q('#fAfter'), tLbl = q('#fTodayL'), aLbl = q('#fAfterL');
  var L = function (p) { return p.getTotalLength(); };
  var lA = L(A), lD = L(D), lB = L(B), lS = L(S);
  [A, D, B, S].forEach(function (p) { var l = L(p); p.style.strokeDasharray = l; p.style.strokeDashoffset = l; });
  var TOTAL = 12, BAR_T = 160, BAR_A = 88;
  var clamp = function (x) { return x < 0 ? 0 : x > 1 ? 1 : x; };
  var ease = function (x) { x = clamp(x); return x < .5 ? 4 * x * x * x : 1 - Math.pow(-2 * x + 2, 3) / 2; };
  var seg = function (t, a, b) { return ease((t - a) / (b - a)); };
  function draw(p, len, k) { p.style.strokeDashoffset = len * (1 - clamp(k)); }
  function at(path, len, k) { return path.getPointAtLength(len * clamp(k)); }
  function place(pt) { dot.setAttribute('cx', pt.x.toFixed(1)); dot.setAttribute('cy', pt.y.toFixed(1)); }
  function label(i) {
    if (label.cur === i) return; label.cur = i;
    num.textContent = i + 1; name.textContent = steps[i];
  }
  // Recorrido del punto sobre varios tramos (lista de [path, len]).
  function along(parts, k) {
    var tot = parts.reduce(function (s, p) { return s + p[1]; }, 0), d = tot * clamp(k);
    for (var i = 0; i < parts.length; i++) {
      if (d <= parts[i][1] || i === parts.length - 1) return at(parts[i][0], parts[i][1], d / parts[i][1]);
      d -= parts[i][1];
    }
  }
  var oldRoute = [[A, lA], [D, lD]], newRoute = [[A, lA], [S, lS], [B, lB]];
  function render(t) {
    // 1 · Entender (0–3 s): nodos y línea de hoy; el punto se atora en el rodeo.
    nodes.forEach(function (n, i) { n.style.opacity = seg(t, .1 + i * .25, .5 + i * .25); });
    var dl = seg(t, .2, 2.2), tot = lA + lD + lB, d = dl * tot;
    draw(A, lA, d / lA); draw(B, lB, (d - lA - lD) / lB);
    var dOut = seg(t, 5.6, 6.6); // el rodeo se desvanece al construir
    draw(D, lD, (d - lA) / lD); D.style.opacity = 1 - dOut;
    // 2 · Elegir (3–5.5 s): corchetes rojos y barra "hoy".
    var close = seg(t, 3, 4), open = seg(t, 8.5, 9.4);
    corners.forEach(function (c) {
      var dx = +c.getAttribute('data-dx'), dy = +c.getAttribute('data-dy'), off = 18 * (1 - close) + 18 * open;
      c.setAttribute('transform', 'translate(' + (dx * off).toFixed(1) + ' ' + (dy * off).toFixed(1) + ')');
      c.style.opacity = close * (1 - open);
    });
    var tb = seg(t, 4, 5); today.setAttribute('width', (BAR_T * tb).toFixed(1)); tLbl.style.opacity = tb;
    // 3 · Construir (5.5–8.5 s): tramo recto y barra "después".
    draw(S, lS, seg(t, 6, 7.2));
    var ab = seg(t, 7, 8.2); after.setAttribute('width', (BAR_A * ab).toFixed(1)); aLbl.style.opacity = ab;
    // Punto
    if (t < 3) {
      dot.style.opacity = seg(t, 1.2, 1.5);
      var k = seg(t, 1.2, 2.9) * .62, jit = t > 2.6 ? Math.sin(t * 40) * .6 : 0;
      var p = along(oldRoute, k / 1); place({ x: p.x + jit, y: p.y });
    } else if (t < 8.5) {
      dot.style.opacity = 1 - seg(t, 5.4, 5.8);
      var p2 = along(oldRoute, .62); place({ x: p2.x + (t < 5.4 ? Math.sin(t * 40) * .6 : 0), y: p2.y });
    } else {
      // 4 · Entregar (8.5–12 s): los corchetes se abren; el punto recorre todo sin detenerse.
      dot.style.opacity = seg(t, 8.6, 9);
      place(along(newRoute, render.fin ? 1 : ((t - 8.6) / 1.7) % 1));
    }
    label(t < 3 ? 0 : t < 5.5 ? 1 : t < 8.5 ? 2 : 3);
  }
  var reduce = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (reduce) {
    render.fin = true;
    render(10.3);
    fig.classList.add('flow-static');
    return;
  }
  var start = null, raf = 0, visible = false, paused = 0;
  function frame(now) {
    if (start === null) start = now - paused * 1000;
    var t = ((now - start) / 1000) % TOTAL;
    paused = t; render(t);
    raf = requestAnimationFrame(frame);
  }
  render(0);
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) {
      if (e.isIntersecting && !visible) { visible = true; start = null; raf = requestAnimationFrame(frame); }
      else if (!e.isIntersecting && visible) { visible = false; cancelAnimationFrame(raf); }
    });
  }, { threshold: .25 });
  io.observe(fig);
})();
