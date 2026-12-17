/**
 * functions/_middleware.js
 * Root Cloudflare Pages Edge Middleware
 * 
 * 1. Normalizes www.omnioperand.com -> omnioperand.com (301 Permanent Redirect)
 * 2. Normalizes duplicate slashes (e.g. // -> /)
 * 3. 301 Redirects translated slug variants & legacy language prefixes (/es/*, /de/*, etc.) to canonical English paths
 * 4. Normalizes legacy /calculators/ prefixes
 */

export async function onRequest(context) {
  const url = new URL(context.request.url);

  // 1. WWW to Non-WWW 301 Permanent Redirect
  if (url.hostname.startsWith("www.")) {
    const nonWwwHost = url.hostname.replace(/^www\./, "");
    return Response.redirect(`https://${nonWwwHost}${url.pathname}${url.search}`, 301);
  }

  // 2. Double-slash path normalization
  if (url.pathname.includes("//")) {
    const cleanPath = url.pathname.replace(/\/+/g, "/");
    return Response.redirect(`${url.origin}${cleanPath}${url.search}`, 301);
  }

  // 3. Normalize legacy /calculators/ prefix (protecting valid high-ticket commercial calculators in /calculators/)
  const VALID_CALCULATORS_PATHS = new Set([
    "", "1031-exchange", "bank-statement-mortgage", "business-valuation-multiple",
    "chattel-vs-land-home", "commercial-real-estate-cap-rate", "commercial-solar-tax-credit",
    "cost-segregation", "dscr-loan", "hard-money-loan", "locum-tenens-tax-calculator",
    "personal-injury-settlement", "rd-tax-credit", "sba-loan", "section-179-equipment",
    "structured-settlement-lump-sum", "therapy-private-practice-breakeven", "videos"
  ]);

  if (url.pathname.startsWith("/calculators/")) {
    const sub = url.pathname.replace(/^\/calculators\/?/, "").split("/")[0];
    if (!VALID_CALCULATORS_PATHS.has(sub)) {
      const normalized = url.pathname.replace(/^\/calculators/, "");
      return Response.redirect(`${url.origin}${normalized || "/"}${url.search}`, 301);
    }
  }

  // 4. Specific slug typo & translated slug redirects
  if (url.pathname.includes("/solar-panel-payback")) {
    return Response.redirect(`${url.origin}/energy/solar-payback/${url.search}`, 301);
  }
  if (url.pathname.includes("/pallet-load")) {
    return Response.redirect(`${url.origin}/logistics/pallet-ti-hi-optimizer/${url.search}`, 301);
  }
  if (url.pathname.includes("/air-freight-volumetric")) {
    return Response.redirect(`${url.origin}/logistics/air-freight-chargeable-weight/${url.search}`, 301);
  }
  if (url.pathname.startsWith("/it/ingegneria/dimensionamento-gruppo-elettrogeno") || url.pathname.startsWith("/ingegneria/dimensionamento-gruppo-elettrogeno")) {
    return Response.redirect(`${url.origin}/engineering/generator-sizing/${url.search}`, 301);
  }
  if (url.pathname.startsWith("/it/ingegneria")) {
    return Response.redirect(`${url.origin}/engineering/${url.search}`, 301);
  }

  // 5. Translated finance slugs normalization
  if (/rule-(?:de|di|av|z|van|von|n)-72/.test(url.pathname)) {
    return Response.redirect(`${url.origin}/finance/rule-of-72/${url.search}`, 301);
  }
  if (/saas-rule-(?:de|di|av|z|van|von|n)-40/.test(url.pathname)) {
    return Response.redirect(`${url.origin}/finance/saas-rule-of-40/${url.search}`, 301);
  }
  if (/internal-rate-(?:de|di|av|z|van|von|n)-return/.test(url.pathname)) {
    return Response.redirect(`${url.origin}/finance/internal-rate-of-return/${url.search}`, 301);
  }
  if (/fsa-use-it-(?:o|ou|eller|oder|lub|tai|sau|van)-lose-it/.test(url.pathname)) {
    return Response.redirect(`${url.origin}/finance/fsa-use-it-or-lose-it/${url.search}`, 301);
  }

  // 6. Consolidate all legacy localized prefixes (/de/*, /es/*, etc.) to canonical English paths via 301
  const langPrefixMatch = url.pathname.match(/^\/(de|es|fi|fr|it|nl|no|pl|pt|ro|sv)(\/.*)?$/);
  if (langPrefixMatch) {
    const rest = langPrefixMatch[2] || "/";
    const targetPath = rest.startsWith("/") ? rest : `/${rest}`;
    return Response.redirect(`${url.origin}${targetPath}${url.search}`, 301);
  }

  return context.next();
}
