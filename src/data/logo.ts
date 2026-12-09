// The Sede Vacante emblem. It lives as a real file at public/logo.png
// (uploaded through the GitHub web UI, because snapshot push cannot
// carry binary files) instead of an inline base64 data URI, so the
// browser downloads it once and caches it instead of carrying ~139 KB
// inside every page. BASE_URL may or may not end with a slash, so
// normalise it before joining.
const base = import.meta.env.BASE_URL;
export const LOGO_URL = (base.endsWith('/') ? base : base + '/') + 'logo.png';
