/* KZT Forex Forecast v2.0 — GitHub Pages static build */

// Backend URL: set to Railway/Render URL after deploy, leave empty for same-origin
const BACKEND = '';

// Static currency data (updated weekly)
const STATIC_DATA = {
  USD: {
    code:'USD', name:'Доллар США', flag:'🇺🇸',
    current_rate:510.0, rate_change_7d:3.2, expected_value:519.8,
    macro_indicators:[
      {name:'Нефть Brent',value:'$72.4/барр.',trend:'down'},
      {name:'Ставка ФРС',value:'4.25%',trend:'neutral'},
      {name:'Ставка НБ РК',value:'15.25%',trend:'down'},
      {name:'Инфляция США (CPI)',value:'3.1%',trend:'down'},
      {name:'Инфляция РК',value:'8.7%',trend:'down'},
      {name:'Резервы НБ РК',value:'$34.2 млрд',trend:'neutral'},
    ],
    scenarios:[
      {id:'s1',label:'Сильное укрепление тенге',probability:7,range_low:450,range_high:478,central:464,conditions:'Нефть >$90, ужесточение НБ РК до 16.5%'},
      {id:'s2',label:'Умеренное укрепление тенге',probability:17,range_low:478,range_high:498,central:488,conditions:'Нефть $80–90, снижение инфляции РК'},
      {id:'s3',label:'Базовый (стабильность)',probability:35,range_low:498,range_high:525,central:511.5,conditions:'Нефть $65–80, НБ РК держит ставку'},
      {id:'s4',label:'Умеренное ослабление тенге',probability:21,range_low:525,range_high:560,central:542.5,conditions:'Нефть $55–65, отток капитала из EM'},
      {id:'s5',label:'Значительное ослабление',probability:13,range_low:560,range_high:612,central:586,conditions:'Нефть <$55, рецессия в США'},
      {id:'s6',label:'Хвостовой риск / кризисный',probability:7,range_low:612,range_high:720,central:666,conditions:'Геополитический шок, обвал нефти'},
    ],
  },
  EUR: {
    code:'EUR', name:'Евро', flag:'🇪🇺',
    current_rate:552.0, rate_change_7d:1.8, expected_value:562.4,
    macro_indicators:[
      {name:'EUR/USD',value:'1.082',trend:'neutral'},
      {name:'Ставка ЕЦБ',value:'3.00%',trend:'down'},
      {name:'Инфляция ЕС (HICP)',value:'2.4%',trend:'down'},
      {name:'ВВП еврозоны',value:'+0.4% кв/кв',trend:'neutral'},
      {name:'Нефть Brent',value:'$72.4/барр.',trend:'down'},
      {name:'Ставка НБ РК',value:'15.25%',trend:'down'},
    ],
    scenarios:[
      {id:'s1',label:'Сильное укрепление тенге',probability:7,range_low:488,range_high:518,central:503,conditions:'Нефть >$90, снижение ставки ЕЦБ'},
      {id:'s2',label:'Умеренное укрепление тенге',probability:17,range_low:518,range_high:540,central:529,conditions:'Нефть $80–90, замедление экономики ЕС'},
      {id:'s3',label:'Базовый (стабильность)',probability:35,range_low:540,range_high:568,central:554,conditions:'EUR/USD в диапазоне 1.06–1.10'},
      {id:'s4',label:'Умеренное ослабление тенге',probability:21,range_low:568,range_high:608,central:588,conditions:'Укрепление EUR, ослабление нефтяных доходов'},
      {id:'s5',label:'Значительное ослабление',probability:13,range_low:608,range_high:664,central:636,conditions:'Нефть <$55, рост EUR >1.15'},
      {id:'s6',label:'Хвостовой риск / кризисный',probability:7,range_low:664,range_high:780,central:722,conditions:'Энергетический кризис в ЕС'},
    ],
  },
  RUB: {
    code:'RUB', name:'Российский рубль', flag:'🇷🇺',
    current_rate:5.75, rate_change_7d:-0.08, expected_value:5.88,
    macro_indicators:[
      {name:'USD/RUB',value:'88.7',trend:'up'},
      {name:'Ставка ЦБ РФ',value:'21.0%',trend:'neutral'},
      {name:'Инфляция России',value:'9.2%',trend:'up'},
      {name:'Нефть Urals',value:'$61.8/барр.',trend:'down'},
      {name:'Товарооборот РК–РФ',value:'$2.1 млрд/мес.',trend:'up'},
      {name:'Статус санкций',value:'Активные',trend:'neutral'},
    ],
    scenarios:[
      {id:'s1',label:'Сильное укрепление тенге',probability:7,range_low:4.90,range_high:5.25,central:5.08,conditions:'Urals >$80, укрепление рубля'},
      {id:'s2',label:'Умеренное укрепление тенге',probability:17,range_low:5.25,range_high:5.60,central:5.43,conditions:'Urals $70–80, стабилизация рубля'},
      {id:'s3',label:'Базовый (стабильность)',probability:35,range_low:5.60,range_high:5.92,central:5.76,conditions:'USD/RUB в диапазоне 85–95'},
      {id:'s4',label:'Умеренное ослабление тенге',probability:21,range_low:5.92,range_high:6.35,central:6.14,conditions:'Urals $45–55, ослабление рубля'},
      {id:'s5',label:'Значительное ослабление',probability:13,range_low:6.35,range_high:6.95,central:6.65,conditions:'USD/RUB >110, усиление санкций'},
      {id:'s6',label:'Хвостовой риск / кризисный',probability:7,range_low:6.95,range_high:9.00,central:7.98,conditions:'Вторичные санкции, коллапс рубля'},
    ],
  },
  CNY: {
    code:'CNY', name:'Китайский юань', flag:'🇨🇳',
    current_rate:70.2, rate_change_7d:0.5, expected_value:71.6,
    macro_indicators:[
      {name:'USD/CNY',value:'7.28',trend:'up'},
      {name:'Ставка PBOC (1Y LPR)',value:'3.10%',trend:'down'},
      {name:'ВВП Китая',value:'+5.1% г/г',trend:'neutral'},
      {name:'Экспорт КНР',value:'+8.7% г/г',trend:'up'},
      {name:'Нефть Brent',value:'$72.4/барр.',trend:'down'},
      {name:'Товарооборот РК–КНР',value:'$1.8 млрд/мес.',trend:'up'},
    ],
    scenarios:[
      {id:'s1',label:'Сильное укрепление тенге',probability:7,range_low:61.0,range_high:65.0,central:63,conditions:'Нефть >$90, укрепление юаня'},
      {id:'s2',label:'Умеренное укрепление тенге',probability:17,range_low:65.0,range_high:69.0,central:67,conditions:'Стимулирование экономики КНР'},
      {id:'s3',label:'Базовый (стабильность)',probability:35,range_low:69.0,range_high:72.0,central:70.5,conditions:'USD/CNY 7.1–7.4, нефть $65–80'},
      {id:'s4',label:'Умеренное ослабление тенге',probability:21,range_low:72.0,range_high:77.0,central:74.5,conditions:'USD/CNY >7.4, снижение спроса КНР'},
      {id:'s5',label:'Значительное ослабление',probability:13,range_low:77.0,range_high:85.0,central:81,conditions:'Девальвация юаня, ослабление тенге'},
      {id:'s6',label:'Хвостовой риск / кризисный',probability:7,range_low:85.0,range_high:100.0,central:92.5,conditions:'Торговая война США–КНР'},
    ],
  },
  GBP: {
    code:'GBP', name:'Британский фунт', flag:'🇬🇧',
    current_rate:648.0, rate_change_7d:2.1, expected_value:660.3,
    macro_indicators:[
      {name:'GBP/USD',value:'1.271',trend:'neutral'},
      {name:'Ставка Банка Англии',value:'4.75%',trend:'down'},
      {name:'Инфляция UK (CPI)',value:'2.8%',trend:'down'},
      {name:'ВВП UK',value:'+0.3% кв/кв',trend:'neutral'},
      {name:'Нефть Brent',value:'$72.4/барр.',trend:'down'},
      {name:'Ставка НБ РК',value:'15.25%',trend:'down'},
    ],
    scenarios:[
      {id:'s1',label:'Сильное укрепление тенге',probability:7,range_low:572,range_high:608,central:590,conditions:'Нефть >$90, снижение ставки Банка Англии'},
      {id:'s2',label:'Умеренное укрепление тенге',probability:17,range_low:608,range_high:636,central:622,conditions:'GBP/USD <1.25, замедление инфляции'},
      {id:'s3',label:'Базовый (стабильность)',probability:35,range_low:636,range_high:662,central:649,conditions:'GBP/USD 1.24–1.30, нефть $65–80'},
      {id:'s4',label:'Умеренное ослабление тенге',probability:21,range_low:662,range_high:706,central:684,conditions:'GBP/USD >1.30, ослабление тенге'},
      {id:'s5',label:'Значительное ослабление',probability:13,range_low:706,range_high:774,central:740,conditions:'Усиление фунта >1.35'},
      {id:'s6',label:'Хвостовой риск / кризисный',probability:7,range_low:774,range_high:908,central:841,conditions:'Кризис EM, коллапс тенге'},
    ],
  },
  TRY: {
    code:'TRY', name:'Турецкая лира', flag:'🇹🇷',
    current_rate:14.8, rate_change_7d:0.3, expected_value:15.6,
    macro_indicators:[
      {name:'USD/TRY',value:'34.4',trend:'up'},
      {name:'Ставка ЦБ Турции',value:'50.0%',trend:'neutral'},
      {name:'Инфляция Турции',value:'52.4%',trend:'down'},
      {name:'Дефицит бюджета',value:'-5.8% ВВП',trend:'neutral'},
      {name:'Экспорт Турции',value:'$23.1 млрд/мес.',trend:'up'},
      {name:'Нефть Brent',value:'$72.4/барр.',trend:'down'},
    ],
    scenarios:[
      {id:'s1',label:'Сильное укрепление тенге',probability:6,range_low:11.5,range_high:13.0,central:12.25,conditions:'Обвал лиры >USD/TRY 40'},
      {id:'s2',label:'Умеренное укрепление тенге',probability:14,range_low:13.0,range_high:14.2,central:13.6,conditions:'Ускорение дезинфляции в Турции'},
      {id:'s3',label:'Базовый (стабильность)',probability:35,range_low:14.2,range_high:15.4,central:14.8,conditions:'USD/TRY 33–36, умеренное ослабление лиры'},
      {id:'s4',label:'Умеренное ослабление тенге',probability:23,range_low:15.4,range_high:17.2,central:16.3,conditions:'USD/TRY 36–40'},
      {id:'s5',label:'Значительное ослабление',probability:15,range_low:17.2,range_high:20.0,central:18.6,conditions:'Ослабление тенге >20%'},
      {id:'s6',label:'Хвостовой риск / кризисный',probability:7,range_low:20.0,range_high:28.0,central:24,conditions:'Коллапс тенге, стабилизация лиры'},
    ],
  },
};

// ── App ───────────────────────────────────────────────────────────────────────
const App = (() => {
  let _cur = 'USD';
  let _horizon = '1m';
  let _chart = null;
  let _abortCtrl = null;

  const HORIZON_POINTS = {
    '1w':[0,2,5,7],'1m':[0,10,20,30],
    '3m':[0,30,60,90],'6m':[0,60,120,180],'1y':[0,90,180,365],
  };
  const SCENARIO_STYLES = [
    {color:'#27a060',dash:[]},{color:'#5cb85c',dash:[6,3]},
    {color:'#4d9ee8',dash:[]},{color:'#e8a030',dash:[6,3]},
    {color:'#e05050',dash:[4,4]},{color:'#7b6fd4',dash:[2,4]},
  ];

  function init() {
    bindEvents();
    renderAll();
    renderMacroGrid(STATIC_DATA[_cur].macro_indicators);
    autoForecast();
  }

  function bindEvents() {
    document.querySelectorAll('.btn-horizon').forEach(btn =>
      btn.addEventListener('click', () => setHorizon(btn)));
    document.querySelectorAll('.tab').forEach(btn =>
      btn.addEventListener('click', () => setCurrency(btn)));
  }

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
    renderMacroGrid(STATIC_DATA[_cur].macro_indicators);
    autoForecast();
  }

  function renderAll() {
    const meta = STATIC_DATA[_cur];
    renderEV(meta);
    renderScenarios(meta);
    renderChart(meta);
  }

  function renderEV(meta) {
    const s3 = meta.scenarios[2];
    document.getElementById('evCurrent').textContent = fmt(meta.current_rate);
    document.getElementById('evExpected').textContent = fmt(meta.expected_value);
    document.getElementById('evRange').textContent =
      `${fmt(s3.range_low)} – ${fmt(s3.range_high)}`;
  }

  function renderScenarios(meta) {
    const tbody = document.getElementById('scenariosTbody');
    const tfoot = document.getElementById('scenariosTfoot');
    tbody.innerHTML = '';
    meta.scenarios.forEach((s, i) => {
      const cls = `s${i+1}`;
      const tr = document.createElement('tr');
      tr.innerHTML = `
        <td><span class="s-badge ${cls}">${s.label}</span></td>
        <td><div class="prob-bar-wrap ${cls}">
          <div class="prob-bar" style="width:${s.probability*2}px"></div>
          <span class="prob-val">${s.probability}%</span>
        </div></td>
        <td>${fmt(s.range_low)} – ${fmt(s.range_high)}</td>
        <td><strong>${fmt(s.central)}</strong></td>
        <td style="color:var(--text-2);font-size:.82rem">${s.conditions}</td>`;
      tbody.appendChild(tr);
    });
    const delta = (meta.expected_value - meta.current_rate).toFixed(2);
    tfoot.innerHTML = `<tr>
      <td colspan="3">Математическое ожидание</td>
      <td><strong>${fmt(meta.expected_value)} KZT</strong></td>
      <td style="color:var(--text-2)">${delta >= 0 ? '+' : ''}${delta} к текущему курсу</td>
    </tr>`;
  }

  function renderChart(meta) {
    const ctx = document.getElementById('forecastChart').getContext('2d');
    if (_chart) { _chart.destroy(); _chart = null; }
    const pts = HORIZON_POINTS[_horizon] || [0,10,20,30];
    const base = meta.current_rate;
    const datasets = meta.scenarios.map((s, i) => {
      const style = SCENARIO_STYLES[i];
      const data = pts.map(t => {
        const r = t / pts[pts.length-1];
        const e = r < 0.5 ? 2*r*r : -1+(4-2*r)*r;
        return +(base + (s.central - base) * e).toFixed(2);
      });
      return {
        label: s.label, data,
        borderColor: style.color, borderDash: style.dash,
        borderWidth: i===2 ? 2.5 : 1.5,
        pointRadius: 3, tension: 0.4, fill: false,
      };
    });
    _chart = new Chart(ctx, {
      type: 'line',
      data: { labels: pts.map(String), datasets },
      options: {
        responsive: true, maintainAspectRatio: false,
        plugins: {
          legend: { position:'bottom', labels:{ font:{size:11}, boxWidth:20 } },
          tooltip: { callbacks:{ label: c => `${c.dataset.label}: ${c.parsed.y} KZT` } },
        },
        scales: {
          x: { title:{ display:true, text:'дней' } },
          y: { title:{ display:true, text:'KZT' } },
        },
      },
    });
  }

  function renderMacroGrid(indicators) {
    document.getElementById('macroGrid').innerHTML = indicators.map(m => `
      <div class="macro-card">
        <div class="m-name">${m.name}</div>
        <div class="m-val">${m.value}<span class="m-trend ${m.trend}"></span></div>
      </div>`).join('');
    document.getElementById('macroUpdated').textContent = 'Данные обновлены вручную · июнь 2026';
  }

  async function autoForecast() {
    if (_abortCtrl) _abortCtrl.abort();
    _abortCtrl = new AbortController();
    if (!BACKEND) {
      setAiState('nobackend');
      return;
    }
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
      setAiState('error', 'Не удалось получить анализ от сервера.');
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
      badge.textContent = `Обновлено ${Math.round((Date.now() - new Date(cachedAt)) / 60000)} мин. назад`;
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
    const spinner = status.querySelector('.spinner');
    if (state === 'loading') {
      status.style.display = 'flex'; spinner.style.display = 'block';
      retry.style.display = 'none'; txt.textContent = msg;
    } else if (state === 'error') {
      status.style.display = 'flex'; spinner.style.display = 'none';
      txt.textContent = msg; retry.style.display = 'inline-block';
    } else if (state === 'nobackend') {
      status.style.display = 'flex'; spinner.style.display = 'none';
      txt.innerHTML = 'ИИ-аналитика работает только с бэкенд-сервером. '
        + 'Таблица и график доступны прямо сейчас.';
    }
  }

  function retry() { autoForecast(); }

  function fmt(n) {
    if (n == null) return '—';
    return Number(n).toLocaleString('ru-RU', {minimumFractionDigits:2, maximumFractionDigits:2});
  }
  function formatText(text) {
    if (!text) return '';
    return text.replace(/\*\*([^*]+)\*\*/g, '<strong>$1</strong>')
      .split('\n').map(line => {
        line = line.trim();
        if (!line) return '';
        if (line.startsWith('<strong>') && line.endsWith('</strong>'))
          return `<h3>${line.replace(/<\/?strong>/g,'')}</h3>`;
        return `<p>${line}</p>`;
      }).join('');
  }

  return { init, retry };
})();

document.addEventListener('DOMContentLoaded', App.init);
