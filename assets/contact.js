/* Progressive enhancement: preserve mailto until delivery + spam checks are configured. */
(function () {
  'use strict';
  function accepted(status, data) {
    return status === 202 && data && data.ok === true &&
      typeof data.reference === 'string' && data.reference.trim().length > 0;
  }
  if (typeof module !== 'undefined' && module.exports) module.exports = {accepted};
  if (typeof document === 'undefined') return;
  const form = document.querySelector('#inquiry-form');
  if (!form || !window.fetch || !window.crypto || !crypto.randomUUID) return;
  const status = document.querySelector('#inquiry-status');
  const button = form.querySelector('button[type=submit]');
  const security = document.querySelector('#inquiry-security');
  let widget, token = '', busy = false, submissionId = '', lastPayload = '';
  let enhanced = false;
  function say(message, error) {
    status.textContent = message;
    status.setAttribute('role', error ? 'alert' : 'status');
  }
  function resetChallenge() {
    token = '';
    button.disabled = true;
    if (window.turnstile && widget !== undefined) window.turnstile.reset(widget);
  }
  async function activate(config) {
    window.bpnyContactReady = function () {
      if (!window.turnstile || enhanced) return;
      button.disabled = true;
      widget = window.turnstile.render(security, {
        sitekey: config.siteKey,
        action: 'contact',
        callback: function (value) { token = value; if (!busy) button.disabled = false; },
        'expired-callback': function () { token = ''; button.disabled = true; say('Please complete the security check again.'); },
        'error-callback': function () { token = ''; button.disabled = true; say('The security check could not load. You can still email or call us directly.', true); }
      });
      enhanced = true;
      button.textContent = 'Send inquiry';
      form.action = '/api/contact/';
      const message = form.querySelector('#message');
      message.required = true;
      message.minLength = 10;
      message.maxLength = 5000;
      form.querySelector('#name').maxLength = 100;
      form.querySelector('#email').maxLength = 254;
      form.querySelector('#company').maxLength = 200;
      document.querySelector('#contact-mode').textContent = 'Tell us about your team and what is slowing you down. The secure form submits directly; email and phone remain available if you prefer. Please do not include confidential records.';
      document.querySelector('#contact-privacy-mode').textContent = 'This form uses Cloudflare Turnstile for spam checks, Vercel to process your request, and Resend to deliver an email notification.';
      say('Complete the security check, then send your inquiry.');
      form.addEventListener('submit', async function (event) {
        event.preventDefault();
        if (busy || !form.reportValidity()) return;
        if (!token) { say('Please complete the security check.', true); return; }
        const fields = new FormData(form);
        const content = {
          name: String(fields.get('Name') || ''), email: String(fields.get('Email') || ''),
          company: String(fields.get('Organization') || ''), teamSize: String(fields.get('Organization size') || ''),
          issues: fields.getAll('Main issues').map(String), message: String(fields.get('Message') || '')
        };
        const signature = JSON.stringify(content);
        if (signature !== lastPayload || !submissionId) { submissionId = crypto.randomUUID(); lastPayload = signature; }
        let succeeded = false;
        busy = true; button.disabled = true; button.textContent = 'Submitting…';
        say('Submitting your inquiry…');
        try {
          const response = await fetch('/api/contact/', {
            method: 'POST', headers: {'Content-Type':'application/json'},
            body: JSON.stringify({...content, website:String(fields.get('website') || ''), turnstileToken:token, submissionId}),
            signal: AbortSignal.timeout(25000)
          });
          const result = await response.json();
          if (!accepted(response.status, result)) throw new Error(result.code || 'delivery_unavailable');
          succeeded = true;
          form.reset(); lastPayload = ''; submissionId = '';
          say('Your inquiry was accepted for email processing. This is not a guarantee of inbox delivery. If you need to follow up, please email or call us directly. Reference: ' + result.reference);
        } catch (error) {
          if (error.message === 'validation_error') say('Please check your details. A name, valid email, team size and a message of at least 10 characters are required. Your entries have been kept.', true);
          else if (error.message === 'challenge_failed') say('The security check expired or could not be verified. Please try it again. Your entries have been kept.', true);
          else say('We could not confirm acceptance. Your entries have been kept. You can retry, email info@bpnyitai.com or call (716) 579-8965.', true);
        } finally {
          busy = false; button.textContent = succeeded ? 'Send another inquiry' : 'Send inquiry'; resetChallenge();
        }
      });
    };
    const script = document.createElement('script');
    script.src = 'https://challenges.cloudflare.com/turnstile/v0/api.js?onload=bpnyContactReady&render=explicit';
    script.async = true;
    script.onerror = function () { say('The security check could not load. The form still opens an email; you can also call us.', true); };
    document.head.appendChild(script);
  }
  fetch('/api/contact-config/', {cache:'no-store'})
    .then(response => response.ok ? response.json() : null)
    .then(config => { if (config && config.available === true && typeof config.siteKey === 'string' && config.siteKey) return activate(config); })
    .catch(function () { /* Original email action remains usable. No false success. */ });
})();
