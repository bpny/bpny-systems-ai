'use strict';
function makeHandler(env) {
  return function contactConfig(req, res) {
    res.setHeader('Cache-Control', 'no-store');
    res.setHeader('X-Content-Type-Options', 'nosniff');
    if (req.method !== 'GET') {
      res.setHeader('Allow', 'GET');
      return res.status(405).json({available:false});
    }
    const available = env.CONTACT_FORM_ENABLED === 'true' && Boolean(env.TURNSTILE_SITE_KEY && env.TURNSTILE_SECRET_KEY && env.RESEND_API_KEY);
    return res.status(200).json(available ? {available:true,siteKey:env.TURNSTILE_SITE_KEY} : {available:false});
  };
}
module.exports = makeHandler(process.env);
module.exports.makeHandler = makeHandler;
