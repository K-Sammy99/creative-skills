// The form's behaviour, the same in every scene. The design is finished; the real sign-in is not included.
// Connect it by setting window.signIn before this file loads:
//   window.signIn = async ({ email, password, remember }) => ({ ok: true, go: '/home' })   or   ({ ok: false, message: 'That password does not match.' })
// Never check passwords in this page, never store them, and always serve it over https.
const F = document.querySelector('form.login'), $ = s => F.querySelector(s), email = $('#email'), pass = $('#password'), go = $('.go'), say = $('.say'), label = go.textContent;
const tell = name => document.body.dispatchEvent(new CustomEvent('login', { detail: name }));   // scenes listen: hide, show, wrong, right
const mark = (el, msg) => { el.setAttribute('aria-invalid', !!msg); document.getElementById(el.id + '-err').textContent = msg || '' };
$('.eye').onclick = e => { const on = pass.type === 'password'; pass.type = on ? 'text' : 'password'; e.target.textContent = on ? 'Hide' : 'Show'; e.target.setAttribute('aria-pressed', on); pass.focus() };
pass.addEventListener('focus', () => tell('hide')); pass.addEventListener('blur', () => tell('show'));
for (const el of [email, pass]) el.addEventListener('input', () => { if (el.getAttribute('aria-invalid') === 'true') mark(el) });
F.noValidate = true;
F.addEventListener('submit', async e => {
  e.preventDefault(); say.textContent = ''; const okMail = /^\S+@\S+\.\S+$/.test(email.value.trim());
  mark(email, okMail ? '' : email.value ? 'Check the email address. It should look like name@example.com.' : 'Type your email address.'); mark(pass, pass.value ? '' : 'Type your password.');
  if (!okMail || !pass.value) { tell('wrong'); (okMail ? pass : email).focus(); return }
  go.disabled = true; go.textContent = 'Checking…';
  try { const r = window.signIn ? await window.signIn({ email: email.value.trim(), password: pass.value, remember: $('#remember')?.checked }) : (await new Promise(r => setTimeout(r, 700)), { ok: true, message: 'Sample only. Connect your own sign-in here.' }); if (r.ok) { tell('right'); say.textContent = r.message || 'Signed in.'; if (r.go) location.href = r.go } else { tell('wrong'); mark(pass, r.message || 'That email and password do not match.'); pass.focus() } }
  catch { tell('wrong'); say.textContent = 'We could not reach the server. Check your connection and try again.' }
  go.disabled = false; go.textContent = label;
});
