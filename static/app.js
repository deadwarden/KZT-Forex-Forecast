/* KZT Forex Forecast v2.0 — No API key required */
const App = (() => {
  // ── State ─────────────────────────────────────────────────────────────────
  let _data = null;     // full currencies snapshot from /api/currencies
  let _cur = 'USD';
  let _horizon = '1m';
  let _chart = null;
  let _abortCtrl = null;

  const HORIZON_LABELS = {
    '1w': '1 неделя', '1m': '1 месяц', '3m': '3 месяца',
    '6m': '6 месяцев', '1y': '1 год',
  };

  const HORIZON_POINTS = {
    '1w': [0, 2, 5, 7], '1m': [0, 10, 20, 30],
    '3m': [0, 30, 60, 90], '6m': [0, 60, 120, 180], '1y': [0, 90, 180, 365],
  };

  const SCENARIO_STYLES = [
    { color: '#27a060', dash: [] },
    { color: '#5cb85c', dash: [6,3] },
    { color: '#4d9ee8', dash: [] },
    { color: '#e8a030', dash: [6,3] },
    { color: '#e05050', dash: [4,4] },
    { color: '#7b6fd4', dash: [2,4] },
  ];

  const BACKEND = '';   // same origin; for GitHub Pages set to 'https://your-railway-app.up.railway.app'

  // ── Boot ──────────────────────────────────────────────────────────────────
  async function init() {
    bindEvents();
    await loadSnapshot();
    renderAll();
    autoForecast();
  }

  async function loadSnapshot() {
    try {
      const r = await fetch(`${BACKEND}/api/currencies`);
      if (r.ok) _data = await r.json();
    } catch (_) {}
    if (!_data) _data = {};
  }

  function bindEvents() {
    document.querySelectorAll('.btn-horizon').forEach(btn => {
      btn.addEventListener('click', () => setHorizon(btn));
    });
    document.querySelectorAll('.tab').forEach(btn => {
      btn.addEventListener('click', () => setCurrency(btn));
    });
  }

  // ── User actions ───────────────────────────────────────────────────────────
  function setHorizon(btn) {
    document.querySelectorAll('.btn-horizon').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    _horizon = btn.dataset.h;
    renderAll();
    autoForecast();
  }

  function setCurrency(btn) {
    document.querySelectorAll('.tab').forEach(b => b.classList.remove('active'));
    btn.classList.add('active');
    _cur = btn.dataset.c;
    renderAll();
    loadMacro();
    autoForecast();
  }

  // ── Render ─────────────────────────────────────────────────────────────────
  function renderAll() {
    const meta = _data[_cur];
    if (!meta) return;
    renderEV(meta);
    renderScenarios(meta);
    renderChart(meta);
  }

  function renderEV(meta) {
    const s3 = meta.scenarios[2];
    document.getElementById('evCurrent').textContent = fmt(meta.current_rate);
    document.getElementById('evExpected').textContent = fmt(meta.expected_value);
    document.getElementById('evRange').textContent = `${fmt(s3.range_low)} – ${fmt(s3.range_high)}`;
  }

  function renderScenarios(meta) {
    const tbody = document.getElementById('scenariosTbody');
    const tfoot = document.getElementById('scenariosTfoot');
    tbody.innerHTML = '';

    meta.scenarios.forEach((s, i) => {
      const cls = `s${i + 1}`;
      const barW = Math.round(s.probability * 2);
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td><span class="s-badge ${cls}">${s.label}</span></td>
        <td>
          <div class="prob-bar-wrap ${cls}">
            <div class="prob-bar" style="width:${barW}px"></div>
            <span class="prob-val">${s.probability}%</span>
          </div>
        </td>
        <td>${fmt(s.range_low)} – ${fmt(s.range_high)}</td>
        <td><strong>${fmt(s.central)}</strong></td>
        <td style="color:var(--text-2);font-size:.82rem">${s.conditions}</td>
      `;
      tbody.appendChild(tr);
    });

    const ev = meta.expected_value;
    const delta = (ev - meta.current_rate).toFixed(2);
    const sign = delta >= 0 ? '+' : '';
    tfoot.innerHTML = `<tr>
      <td colspan="3">Математическое ожидание</td>
      <td><strong>${fmt(ev)} KZT</strong></td>
      <td style="color:var(--text-2)">${sign}${delta} к текущему курсу</td>
    </tr>`;
  }

  function renderChart(meta) {
    const ctx = document.getElementById('forecastChart').getContext('2d');
    if (_chart) { _chart.destroy(); _chart = null; }

    const pts = HORIZON_POINTS[_horizon] || [0, 10, 20, 30];
    const base = meta.current_rate;

    const datasets = meta.scenarios.map((s, i) => {
      const style = SCENARIO_STYLES[i];
      const end = s.central;
      const data = pts.map(t => {
        const ratio = t / pts[pts.length - 1];
        const ease = ratio < 0.5
          ? 2 * ratio * ratio
          : -1 + (4 - 2 * ratio) * ratio;
        return +(base + (end - base) * ease).toFixed(2);
      });
      return {
        label: s.label,
        data,
        borderColor: style.color,
        borderDash: style.dash,
        borderWidth: i === 2 ? 2.5 : 1.5,
        pointRadius: 3,
        tension: 0.4,
        fill: false,
      };
    });

    _chart = new Chart(ctx, {
      type: 'line',
      data: { labels: pts.map(String), datasets },
      options: {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
          legend: { position: 'bottom', labels: { font: { size: 11 }, boxWidth: 20 } },
          tooltip: { callbacks: { label: ctx => `${ctx.dataset.label}: ${ctx.parsed.y} KZT` } },
        },
        scales: {
          x: { title: { display: true, text: 'дней' } },
          y: { title: { display: true, text: 'KZT' } },
        },
      },
    });
  }

  // ── Macro load ─────────────────────────────────────────────────────────────
  async function loadMacro() {
    const grid = document.getElementById('macroGrid');
    grid.innerHTML = '<div class="macro-loading">Обновляем данные…</div>';
    try {
      const r = await fetch(`${BACKEND}/api/macro/${_cur}`, { signal: AbortSignal.timeout(8000) });
      if (!r.ok) throw new Error();
      const d = await r.json();
      renderMacroGrid(d.indicators);
      const ago = minutesAgo(d.updated_at);
      document.getElementById('macroUpdated').textContent =
        `Обновлено ${ago < 2 ? 'только что' : ago + ' мин. назад'}`;
    } catch (_) {
      // fall back to snapshot data
      const meta = _data[_cur];
      if (meta) renderMacroGrid(meta.macro_indicators);
      else grid.innerHTML = '<div class="macro-loading">Нет данных</div>';
    }
  }

  function renderMacroGrid(indicators) {
    const grid = document.getElementById('macroGrid');
    grid.innerHTML = indicators.map(m => `
      <div class="macro-card">
        <div class="m-name">${m.name}</div>
        <div class="m-val">${m.value}<span class="m-trend ${m.trend}"></span></div>
      </div>
    `).join('');
  }

  // ── Auto forecast (no API key) ─────────────────────────────────────────────
  async function autoForecast() {
    if (_abortCtrl) _abortCtrl.abort();
    _abortCtrl = new AbortController();

    setAiState('loading', 'ИИ анализирует макроданные…');

    try {
      const r = await fetch(`${BACKEND}/api/forecast`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ currency: _cur, horizon: _horizon }),
        signal: AbortSignal.timeout(30000),
      });

      if (!r.ok) throw new Error(`HTTP ${r.status}`);
      const d = await r.json();

      showAnalysis(d.analysis, d.conclusion, d.cached_at);
    } catch (err) {
      if (err.name === 'AbortError') return;
      setAiState('error', 'Не удалось получить анализ.');
    }
  }

  function showAnalysis(analysis, conclusion, cachedAt) {
    document.getElementById('aiStatus').style.display = 'none';
    document.getElementById('aiRetryBtn').style.display = 'none';

    const body = document.getElementById('aiAnalysis');
    body.innerHTML = formatText(analysis);
    body.style.display = 'block';

    if (cachedAt) {
      const badge = document.getElementById('aiCachedBadge');
      badge.textContent = `Обновлено ${minutesAgo(cachedAt)} мин. назад`;
      badge.style.display = 'inline-block';
    }

    if (conclusion) {
      const sec = document.getElementById('conclusionSection');
      document.getElementById('conclusionBody').innerHTML = formatText(conclusion);
      sec.style.display = 'block';
    }
  }

  function setAiState(state, msg) {
    document.getElementById('aiAnalysis').style.display = 'none';
    document.getElementById('conclusionSection').style.display = 'none';
    document.getElementById('aiCachedBadge').style.display = 'none';

    const status = document.getElementById('aiStatus');
    const retry = document.getElementById('aiRetryBtn');
    const txt = document.getElementById('aiStatusText');

    if (state === 'loading') {
      status.style.display = 'flex';
      retry.style.display = 'none';
      txt.textContent = msg;
    } else if (state === 'error') {
      status.style.display = 'flex';
      status.querySelector('.spinner').style.display = 'none';
      txt.textContent = msg;
      retry.style.display = 'inline-block';
    }
  }

  function retry() {
    autoForecast();
  }

  // ── Helpers ────────────────────────────────────────────────────────────────
  function fmt(n) {
    if (n === undefined || n === null) return '—';
    return Number(n).toLocaleString('ru-RU', { minimumFractionDigits: 2, maximumFractionDigits: 2 });
  }

  function minutesAgo(iso) {
    const d = new Date(iso);
    return Math.round((Date.now() - d.getTime()) / 60000);
  }

  function formatText(text) {
    if (!text) return '';
    return text
      .replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
      .split('\n')
      .map(line => {
        line = line.trim();
        if (!line) return '';
        if (line.startsWith('**') && line.endsWith('**'))
          return `<h3>${line.slice(2, -2)}</h3>`;
        return `<p>${line}</p>`;
      })
      .join('');
  }

  // ── Public API ─────────────────────────────────────────────────────────────
  return { init, retry };
})();

document.addEventListener('DOMContentLoaded', App.init);
