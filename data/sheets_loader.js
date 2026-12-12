// Carrega a matriz curricular direto do Google Sheets.
//
// A planilha precisa estar com "Qualquer pessoa com o link: Leitor"
// (ou publicada na Web). Quem EDITA continua sendo só quem você autorizar.
//
// Para trocar de planilha, mude só SHEET_ID e SHEET_NAME abaixo.
// Se o Google não responder, a página usa data/curriculo.js como reserva.
(function () {
  const SHEET_ID = '1nR3TSLrDQlF4n5ghVmKSDi4-I5kvVyA_B6V9reliRBE';
  const SHEET_NAME = 'raw';
  // Faixa lida: começa na linha do cabeçalho (Item, NATUREZA, CÓDIGO...).
  // Se inserir linhas ACIMA do cabeçalho, ajuste aqui (ex.: 'A4:S').
  const SHEET_RANGE = 'A3:S';

  const CODE_RE = /^[A-Z]{3}\d{3}$/;
  const HOURS_RE = /^(\d+)h$/i;

  const GROUPS = {
    basico: { label: 'Núcleo Básico', color: '#ffff00' },
    prof: { label: 'Profissionalizante', color: '#00b050' },
    eletiva: { label: 'Eletivas', color: '#f8cbad' },
    atividade: { label: 'Atividades', color: '#9dc3e6' }
  };
  const TIPO_TO_GROUP = { BASICO: 'basico', PROFISSIONALIZANTE: 'prof' };
  const THEME_LABELS = {
    CONTROLE: 'Controle',
    SEP: 'Sistemas Elétricos de Potência',
    TELECOM: 'Telecomunicações'
  };

  function sheetUrl() {
    return 'https://docs.google.com/spreadsheets/d/' + SHEET_ID +
      '/gviz/tq?tqx=out:csv&headers=1&sheet=' + encodeURIComponent(SHEET_NAME) +
      '&range=' + encodeURIComponent(SHEET_RANGE) +
      '&_=' + Date.now();
  }

  // CSV simples (aspas, vírgulas e quebras de linha dentro de aspas).
  function parseCsv(text) {
    const rows = [];
    let row = [], field = '', quoted = false;
    for (let i = 0; i < text.length; i++) {
      const ch = text[i];
      if (quoted) {
        if (ch === '"' && text[i + 1] === '"') { field += '"'; i++; }
        else if (ch === '"') quoted = false;
        else field += ch;
      } else if (ch === '"') quoted = true;
      else if (ch === ',') { row.push(field); field = ''; }
      else if (ch === '\n' || ch === '\r') {
        if (ch === '\r' && text[i + 1] === '\n') i++;
        row.push(field); rows.push(row); row = []; field = '';
      } else field += ch;
    }
    if (field || row.length) { row.push(field); rows.push(row); }
    return rows;
  }

  const clean = v => (v == null ? '' : String(v).trim());
  const toInt = v => { const n = parseInt(clean(v), 10); return Number.isNaN(n) ? null : n; };
  const norm = v => clean(v).toUpperCase().normalize('NFD').replace(/[̀-ͯ]/g, '');

  // Converte as linhas da aba no mesmo formato que o extract.py gerava.
  function buildCurriculum(rows) {
    const headerIndex = rows.findIndex(r => r.some(c => norm(c) === 'CODIGO'));
    if (headerIndex < 0) throw new Error('Cabeçalho com a coluna CÓDIGO não encontrado.');
    const header = rows[headerIndex].map(norm);
    const col = name => header.indexOf(name);
    const C = {
      nat: col('NATUREZA'), hab: col('HABILITACAO'), code: col('CODIGO'),
      name: col('DISCIPLINA'), tipo: col('TIPO'), chs: col('CHS (HORAS)'),
      t: col('TEORIA'), p: col('PRATICA'), per: col('PER'),
      short: col('NOME CURTO'), summary: col('FRASE'), link: col('LINK EMENTA')
    };
    const missing = Object.entries(C).filter(([, i]) => i < 0).map(([k]) => k);
    if (missing.length) throw new Error('Colunas não encontradas na planilha: ' + missing.join(', '));
    const prereqCols = header.map((h, i) => (/^P\d$/.test(h) ? i : -1)).filter(i => i >= 0);

    const courses = [], seen = new Set(), problems = [];
    rows.slice(headerIndex + 1).forEach((r, k) => {
      const code = clean(r[C.code]).toUpperCase();
      if (!CODE_RE.test(code)) return;
      if (seen.has(code)) { problems.push(code + ' repetida (linha ' + (headerIndex + k + 2) + ').'); return; }
      seen.add(code);

      const nat = norm(r[C.nat]), hab = norm(r[C.hab]), tipo = norm(r[C.tipo]);
      let group, theme = '';
      if (hab === 'ATIVIDADE') group = 'atividade';
      else if (nat === 'ELETIVA') { group = 'eletiva'; theme = hab; }
      else group = TIPO_TO_GROUP[tipo] || 'prof';

      const prereqs = [], parts = [];
      let minHours = null, minExtensionHours = null;
      prereqCols.forEach(i => {
        const cell = clean(r[i]);
        if (!cell) return;
        parts.push(cell);
        const tokens = cell.split(/\s+/);
        const hours = tokens[0].match(HOURS_RE);
        if (hours) {
          if (tokens[1] && tokens[1].toUpperCase() === 'EX') minExtensionHours = +hours[1];
          else minHours = +hours[1];
          return;
        }
        tokens.forEach(tk => { tk = tk.toUpperCase(); if (CODE_RE.test(tk) && !prereqs.includes(tk)) prereqs.push(tk); });
      });

      let syllabus = clean(r[C.link]);
      if (syllabus.endsWith('/')) syllabus += code;
      let summary = clean(r[C.summary]);
      if (summary.toLowerCase() === 'frase') summary = '';

      courses.push({
        code,
        name: clean(r[C.name]),
        shortName: clean(r[C.short]) || clean(r[C.name]),
        group,
        legend: tipo,
        theme,
        period: toInt(r[C.per]),
        theoryClasses: toInt(r[C.t]),
        practiceClasses: toInt(r[C.p]),
        hours: toInt(r[C.chs]),
        prereqs,
        prereqText: parts.join(' '),
        minHours,
        minExtensionHours,
        summary,
        syllabusUrl: syllabus,
        required: nat === 'OBRIGATORIA',
        order: courses.length + 1
      });
    });

    courses.forEach(c => c.prereqs.forEach(p => {
      if (!seen.has(p)) problems.push(c.code + ': pré-requisito ' + p + ' não existe na planilha.');
    }));
    if (!courses.length) throw new Error('Nenhuma disciplina encontrada na planilha.');

    const themes = [];
    courses.forEach(c => {
      if (c.theme && !themes.some(t => t.id === c.theme)) {
        themes.push({ id: c.theme, label: THEME_LABELS[c.theme] || c.theme.charAt(0) + c.theme.slice(1).toLowerCase() });
      }
    });

    return {
      meta: { source: 'Google Sheets', generatedAt: new Date().toISOString(), total: courses.length, problems },
      groups: GROUPS,
      themes,
      courses
    };
  }

  async function loadCurriculum() {
    try {
      const res = await fetch(sheetUrl(), { cache: 'no-store' });
      if (!res.ok) throw new Error('HTTP ' + res.status);
      const text = await res.text();
      if (/^\s*</.test(text)) throw new Error('A planilha não está acessível (verifique o compartilhamento).');
      const data = buildCurriculum(parseCsv(text));
      if (data.meta.problems.length) console.warn('[matriz] Avisos da planilha:\n' + data.meta.problems.join('\n'));
      return data;
    } catch (err) {
      console.error('[matriz] Falha ao ler o Google Sheets:', err);
      if (window.CURRICULUM_DATA) {
        console.warn('[matriz] Usando a cópia de reserva data/curriculo.js.');
        return window.CURRICULUM_DATA;
      }
      throw err;
    }
  }

  window.loadCurriculum = loadCurriculum;
  window.buildCurriculumFromRows = buildCurriculum; // útil para testes
})();
