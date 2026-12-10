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
      if (!r.ok) throw new Error('status ' + r.status);
      return r.json();
    }).then(function (j) {
      if (!j.result || !j.result.length) return undefined;
      return j.result[0].expressions[0].value;
    });
  }

  function pretty(v) {
    if (v === undefined) return 'undefined';
    return JSON.stringify(v).replace(/":/g, '": ').replace(/,"/g, ', "');
  }

  // 1. The payments policy in the first screen
  var payForm = document.getElementById('pay-form');
  var payOut = document.getElementById('pay-out');
  var payHint = document.getElementById('pay-hint');
  var payRego = document.getElementById('pay-rego').textContent;

  function payInput() {
    return {
      account: { state: document.getElementById('pay-state').value },
      user: { risk_score: document.getElementById('pay-risk').value },
      transaction: { amount: Number(document.getElementById('pay-amount').value) }
    };
  }

  payForm.addEventListener('input', function () {
    payOut.dataset.stale = 'true';
    payHint.textContent = 'The input changed. Evaluate to ask OPA again.';
  });

  payForm.addEventListener('submit', function (e) {
    e.preventDefault();
    payOut.dataset.busy = 'true';
    var btn = document.getElementById('pay-eval'); btn.disabled = true;
    evaluate('data.payments', payInput(), payRego).then(function (v) {
      payOut.textContent = pretty(v);
      payOut.dataset.kind = v && v.allow ? 'allow' : 'deny';
      payHint.textContent = v && v.allow ? 'Allowed. Your service goes ahead.' : 'Refused. Your service stops here.';
    }).catch(function () {
      payHint.textContent = 'The Rego Playground could not be reached. Open the policy in the Playground instead.';
    }).finally(function () {
      delete payOut.dataset.busy;
      btn.disabled = false;
      delete payOut.dataset.stale;
    });
  });

  // 2. The agent's tool calls at the peak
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
      agentEmpty.hidden = reasons.length > 0;
    }).catch(function () {
      agentEmpty.hidden = false;
      agentEmpty.textContent = 'The Rego Playground could not be reached, so nothing was decided.';
    }).finally(function () { delete agentOut.dataset.stale; });
  });

  // 3. Light and dark
  function setTheme(t) {
    document.documentElement.dataset.theme = t;
    try { localStorage.setItem('opa-theme', t); } catch (err) {}
  }
  document.querySelectorAll('.theme').forEach(function (b) {
    b.addEventListener('click', function () {
      setTheme(document.documentElement.dataset.theme === 'dark' ? 'light' : 'dark');
    });
  });
})();
