// Evaluates the page's policies with the Rego Playground, the same service
// the openpolicyagent.org home page calls from its Evaluate buttons.
(function () {
  var ENDPOINT = 'https://play.openpolicyagent.org/v1/data';

  function evaluate(query, input, module) {
    return fetch(ENDPOINT, {
      method: 'POST',
      headers: { 'content-type': 'text/plain;charset=UTF-8' },
      body: JSON.stringify({ rego: query, input: input, data: {}, rego_modules: { 'module.rego': module } })
    }).then(function (r) {
      return r.json().then(function (j) {
        if (!r.ok) throw new Error((j && j.message) || ('status ' + r.status));
        return j;
      });
    }).then(function (j) {
      if (!j.result || !j.result.length) return undefined;
      return j.result[0].expressions[0].value;
    });
  }

  function pretty(v) {
    if (v === undefined) return 'undefined';
    return JSON.stringify(v).replace(/":/g, '": ').replace(/,"/g, ', "');
  }

  function queryFor(module) {
    var m = /^\s*package\s+([A-Za-z_][\w.]*)/m.exec(module);
    return m ? 'data.' + m[1] : 'data';
  }

  // Highlighting by weight and one slate tone: keywords heavier, strings and numbers slate, comments muted.
  var KW = /\b(package|import|default|if|else|contains|some|every|in|not|with|as)\b/;
  function esc(s) { return s.replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;'); }
  function highlight(src) {
    var out = '';
    var re = /(#[^\n]*)|(\$?"(?:[^"\\\n]|\\.)*")|(`[^`\n]*`)|(\b\d+(?:\.\d+)?\b)|([A-Za-z_][\w]*)|([\s\S])/g;
    var m;
    while ((m = re.exec(src))) {
      if (m[1]) out += '<span class="tk-c">' + esc(m[1]) + '</span>';
      else if (m[2] || m[3]) out += '<span class="tk-s">' + esc(m[2] || m[3]) + '</span>';
      else if (m[4]) out += '<span class="tk-n">' + m[4] + '</span>';
      else if (m[5]) out += KW.test(m[5]) && m[5].match(KW)[0] === m[5] ? '<span class="tk-k">' + m[5] + '</span>' : m[5];
      else out += esc(m[6]);
    }
    return out;
  }
  document.querySelectorAll('pre.rego:not(.hl), pre.json').forEach(function (p) {
    p.innerHTML = highlight(p.textContent);
  });

  // Editable policies: a textarea over a highlighted copy
  document.querySelectorAll('.editor').forEach(function (ed) {
    var ta = ed.querySelector('textarea');
    var pre = ed.querySelector('pre.hl');
    function sync() { pre.innerHTML = highlight(ta.value) + '\n'; }
    ta.addEventListener('input', sync);
    ta.addEventListener('keydown', function (e) {
      if (e.key === 'Tab' && !e.shiftKey) {
        e.preventDefault();
        var s = ta.selectionStart;
        ta.setRangeText('\t', s, ta.selectionEnd, 'end');
        sync();
      }
    });
    sync();
  });

  function wire(cfg) {
    var form = document.getElementById(cfg.form);
    var out = document.getElementById(cfg.out);
    var hint = document.getElementById(cfg.hint);
    var rego = document.getElementById(cfg.rego);
    var btn = document.getElementById(cfg.button);
    function stale() {
      out.dataset.stale = 'true';
      hint.textContent = 'The request changed. Evaluate to ask OPA again.';
    }
    form.addEventListener('input', stale);
    rego.addEventListener('input', stale);
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      out.dataset.busy = 'true';
      btn.disabled = true;
      var module = rego.value;
      evaluate(queryFor(module), cfg.input(), module).then(function (v) {
        out.textContent = pretty(v);
        var allowed = v === true || (v && v.allow === true);
        out.dataset.kind = allowed ? 'allow' : 'deny';
        hint.textContent = cfg.say(v, allowed);
      }).catch(function (err) {
        out.textContent = 'error';
        out.dataset.kind = 'deny';
        hint.textContent = 'OPA could not evaluate this policy. Check the Rego, or open it in the Playground for the full error.';
      }).finally(function () {
        delete out.dataset.busy;
        delete out.dataset.stale;
        btn.disabled = false;
      });
    });
  }

  // 1. The payments policy in the first screen
  wire({
    form: 'pay-form', out: 'pay-out', hint: 'pay-hint', rego: 'pay-rego', button: 'pay-eval',
    input: function () {
      return {
        account: { state: document.getElementById('pay-state').value },
        user: { risk_score: document.getElementById('pay-risk').value },
        transaction: { amount: Number(document.getElementById('pay-amount').value) }
      };
    },
    say: function (v, allowed) {
      if (v === undefined) return 'Undefined: no rule matched and there is no default.';
      return allowed ? 'Allowed. Your service goes ahead.' : 'Refused. Your service stops here.';
    }
  });

  // 2. The visitor's own policy at the end
  wire({
    form: 'mine-form', out: 'mine-out', hint: 'mine-hint', rego: 'mine-rego', button: 'mine-eval',
    input: function () { return {}; },
    say: function (v, allowed) {
      if (v === undefined) return 'Undefined: no rule matched and there is no default.';
      return allowed ? 'Allowed. Your rule matched an empty input.' : 'Nothing is allowed until a rule says so.';
    }
  });

  // 3. The agent's tool calls at the peak
  var agentForm = document.getElementById('agent-form');
  var agentOut = document.getElementById('agent-out');
  var agentEmpty = document.getElementById('agent-empty');
  var agentRego = document.getElementById('agent-rego').textContent;

  function agentInput() {
    var calls = [];
    if (document.getElementById('c-bash').checked) {
      calls.push({ tool: 'Bash', params: { command: 'ls -la', timeout: 5000 } });
    }
    if (document.getElementById('c-fetch').checked) {
      calls.push({ tool: 'WebFetch', params: { url: document.getElementById('c-fetch-url').value, timeout: 5000 } });
    }
    if (document.getElementById('c-search').checked) {
      calls.push({ tool: 'WebSearch', params: { query: 'open policy agent latest release', num_results: Number(document.getElementById('c-search-n').value) } });
    }
    return { tool_calls: calls };
  }

  agentForm.addEventListener('input', function () { agentOut.dataset.stale = 'true'; });
  agentForm.addEventListener('submit', function (e) {
    e.preventDefault();
    evaluate('data.coding.tools.deny', agentInput(), agentRego).then(function (v) {
      var reasons = Array.isArray(v) ? v : [];
      agentOut.innerHTML = '';
      reasons.forEach(function (r) {
        var li = document.createElement('li');
        li.textContent = r;
        agentOut.appendChild(li);
      });
      agentEmpty.textContent = 'An empty set. The harness runs the tools.';
      agentEmpty.hidden = reasons.length > 0;
    }).catch(function () {
      agentEmpty.hidden = false;
      agentEmpty.textContent = 'The Rego Playground could not be reached, so nothing was decided.';
    }).finally(function () { delete agentOut.dataset.stale; });
  });

  // 4. Light and dark
  var buttons = document.querySelectorAll('.theme');
  function setTheme(t) {
    document.documentElement.dataset.theme = t;
    buttons.forEach(function (b) { b.setAttribute('aria-pressed', t === 'dark' ? 'true' : 'false'); });
    try { localStorage.setItem('opa-theme', t); } catch (err) {}
  }
  buttons.forEach(function (b) { b.setAttribute('aria-pressed', document.documentElement.dataset.theme === 'dark' ? 'true' : 'false'); });
  buttons.forEach(function (b) {
    b.addEventListener('click', function () {
      setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark');
    });
  });
})();
