/* 시연: 자료 A 1,447장을 이름표 없이 무리 짓기 — 더미 → 엔진으로 재서 놓기 → 한 걸음 → 무리로 모으기 */
(function () {
  var A = DEMO_A, N = A.n, K = 9;
  var COL = ['#2458d6', '#e8590c', '#0f8f84', '#9c36b5', '#c9302c', '#b08900', '#5c6b7a', '#d6336c', '#2b8a3e'];
  var WHO = { haru: ['조수 하루', '#e86fa0'], sia: ['시아', '#2b2f3a'], moa: ['모아', '#c9a77a'], doctor: ['박사', '#0f8f84'], jupanbot: ['주판봇', '#e8590c'], fruitfly: ['초파리', '#9c36b5'], x1: ['X1', '#868e96'], x2: ['X2', '#adb5bd'], x3: ['X3', '#495057'] };
  var host = document.getElementById('demoA'), out = document.getElementById('demoA-out'), ctl = document.getElementById('demoA-ctl');
  var sp = new Space3D(host, { axes: ['특징 축 1', '특징 축 2', '특징 축 3'], label: '자료 A 그림 1,447장을 특징 공간에 놓고 무리 짓기' });
  var r = Space3D.rng(11), pile = [], target = [], cardSet = {};
  for (var i = 0; i < N; i++) { pile.push([(r() - 0.5) * 0.6, -0.95 + r() * 0.25, (r() - 0.5) * 0.6]); target.push([A.z[i][0] * 0.95, A.z[i][1] * 0.95, A.z[i][2] * 0.95]); }
  var rc = Space3D.rng(3); while (Object.keys(cardSet).length < 170) cardSet[Math.floor(rc() * N)] = 1;
  var st = { u: 0, gt: 0, placed: false, it: 0, dim: 16, a: null, cs: null };
  function sq(x, y, d) { var s = 0; for (var j = 0; j < d; j++) s += (x[j] - y[j]) * (x[j] - y[j]); return s; }
  function init() { // 정해진 씨앗의 k-평균++ 시작(이름표를 쓰지 않음)
    var d = st.dim, rr = Space3D.rng(7), cs = [A.z[Math.floor(rr() * N)].slice(0, d)];
    while (cs.length < K) { var D = A.z.map(function (z) { return Math.min.apply(null, cs.map(function (c) { return sq(z, c, d); })); }), tot = D.reduce(function (a, b) { return a + b; }, 0), x = rr() * tot, k = 0; while ((x -= D[k]) > 0 && k < N - 1) k++; cs.push(A.z[k].slice(0, d)); }
    st.cs = cs; st.a = assign(); st.it = 0;
  }
  function assign() { var d = st.dim; return A.z.map(function (z) { var b = 0, bd = 1e9; st.cs.forEach(function (c, k) { var v = sq(z, c, d); if (v < bd) { bd = v; b = k; } }); return b; }); }
  function update() { var d = st.dim; return st.cs.map(function (c, k) { var g = [], s = new Array(d).fill(0), n = 0; A.z.forEach(function (z, i) { if (st.a[i] === k) { n++; for (var j = 0; j < d; j++) s[j] += z[j]; } }); return n ? s.map(function (v) { return v / n; }) : c; }); }
  function J() { var d = st.dim; return A.z.reduce(function (s, z, i) { return s + sq(z, st.cs[st.a[i]], d); }, 0); }
  function purity(lab) { var h = 0; for (var k = 0; k < K; k++) { var c = {}; st.a.forEach(function (x, i) { if (x === k) c[lab[i]] = (c[lab[i]] || 0) + 1; }); var m = 0; for (var w in c) m = Math.max(m, c[w]); h += m; } return h; }
  function centers3() { return st.cs.map(function (c, k) { var g = 0, s = [0, 0, 0]; A.z.forEach(function (z, i) { if (st.a[i] === k) { g++; s[0] += z[0]; s[1] += z[1]; s[2] += z[2]; } }); return g ? s.map(function (v) { return v / g * 0.95; }) : [0, 0, 0]; }); }
  function pos(i, c3) { var t = st.u, p = [pile[i][0] + (target[i][0] - pile[i][0]) * t, pile[i][1] + (target[i][1] - pile[i][1]) * t, pile[i][2] + (target[i][2] - pile[i][2]) * t]; if (st.gt && c3) { var c = c3[st.a[i]]; p = [p[0] + (c[0] - p[0]) * st.gt * 0.65, p[1] + (c[1] - p[1]) * st.gt * 0.65, p[2] + (c[2] - p[2]) * st.gt * 0.65]; } return p; }
  function draw() {
    var name = ctl.querySelector('[name=name]').checked, dots = ctl.querySelector('[name=dots]').checked, c3 = st.placed ? centers3() : null;
    sp.items = A.z.map(function (z, i) {
      var col = !st.placed && st.u < 0.01 ? '#c3cbd3' : name ? WHO[A.ch[i]][1] : COL[st.a[i]];
      return { p: pos(i, c3), img: 'shared/demo_cards/' + A.file[i], card: !dots && !!cardSet[i], color: col, r: 2.6, title: name ? WHO[A.ch[i]][0] + ' · ' + A.kind[i] : '' };
    });
    sp.extras = function (api, layer) { if (layer === 'front' && st.placed && !st.gt) c3.forEach(function (c, k) { api.flag(c, COL[k]); }); };
    sp.render(); tell();
  }
  function tell() {
    if (!st.placed) { out.innerHTML = st.u < 0.01 ? '연구실 그림 1,447장이 이름표 없이 한 더미로 쌓여 있습니다. <b>‘엔진으로 재서 놓기’</b>를 눌러 보세요.' : '엔진(ImageNet으로 미리 학습된 ResNet-50)이 그림마다 특징을 재서 그 자리로 옮기는 중입니다…'; return; }
    var nx = update(), moved = nx.some(function (c, k) { return sq(c, st.cs[k], st.dim) > 1e-10; }), n = [];
    for (var k = 0; k < K; k++) n.push(st.a.filter(function (x) { return x === k; }).length);
    out.innerHTML = '특징 축 <b>' + st.dim + '개</b>로 무리 9개 · 반복 <b>' + st.it + '번</b> · 거리 제곱의 합 <b>' + J().toFixed(1) + '</b> · 무리 크기 ' + n.join('·') +
      '<br>실제 인물과 맞는 그림 <b>' + purity(A.ch) + '/' + N + '</b> · 그림 종류(동작·표정·시트 등)와 맞는 그림 <b>' + purity(A.kind) + '/' + N + '</b>' +
      '<br>' + (st.gt ? '무리마다 깃발 쪽으로 카드를 모아 보여 줍니다. 보기 좋게 당긴 것이고 특징값은 그대로입니다.' : moved ? '아직 깃발이 움직입니다. ‘한 걸음’을 더 누르거나 ‘끝까지’를 눌러 보세요.' : '깃발이 멈췄습니다. ‘이름표 색으로 보기’를 켜면 무리가 실제로 누구였는지 보입니다.');
  }
  function on(a, f) { ctl.querySelector('[data-a=' + a + ']').addEventListener('click', f); }
  function place(cb) { if (st.placed) { if (cb) cb(); return; } sp.tween(function (t) { st.u = t; draw(); }, 1100, function () { st.placed = true; draw(); if (cb) cb(); }); }
  on('place', function () { place(); });
  on('step', function () { st.gt = 0; place(function () { st.cs = update(); st.a = assign(); st.it++; draw(); }); });
  on('run', function () { st.gt = 0; place(function () { for (var q = 0; q < 100; q++) { var nx = update(), mv = nx.some(function (c, k) { return sq(c, st.cs[k], st.dim) > 1e-10; }); st.cs = nx; st.a = assign(); st.it++; if (!mv) break; } draw(); }); });
  on('group', function () { place(function () { sp.tween(function (t) { st.gt = t; draw(); }, 900); }); });
  on('reset', function () { st.u = 0; st.gt = 0; st.placed = false; init(); draw(); });
  ctl.querySelector('[name=dim]').addEventListener('change', function (e) { st.dim = +e.target.value; st.gt = 0; init(); draw(); });
  ['name', 'dots'].forEach(function (n) { ctl.querySelector('[name=' + n + ']').addEventListener('change', draw); });
  init(); draw();
})();
