<?php
// Minimal branded page shell for the calculator endpoints (result, errors).
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === 'page.php') { http_response_code(404); exit; }
function calc_page(string $lang, string $title, string $body): void {
    header('Content-Type: text/html; charset=utf-8');
    header('Cache-Control: private, no-store');
    header('X-Robots-Tag: noindex');
    header('Referrer-Policy: no-referrer');   // the result URL carries the receipt id
    $home = $lang === 'fr' ? '/' : '/en/';
    echo '<!DOCTYPE html><html lang="' . ($lang === 'fr' ? 'fr-CA' : 'en-CA') . '"><head><meta charset="utf-8">'
       . '<meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">'
       . '<title>' . h($title) . ' · GNS Inspect</title>'
       . '<link rel="icon" href="/assets/img/favicon-48.png" sizes="48x48">'
       . '<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;700;800;900&display=swap" rel="stylesheet">'
       . '<link rel="stylesheet" href="/assets/style.css"></head><body class="calc-page">'
       . '<header class="calc-head"><div class="wrap"><a href="' . $home . '" class="calc-brand"><img src="/assets/img/logo-icon.png" alt="" width="36" height="36"> GNS Inspect</a>'
       . '<span class="calc-head-note">' . tr($lang, 'Outils pour professionnels', 'Tools for professionals') . '</span></div></header>'
       . '<main class="wrap calc-main">' . $body . '</main>'
       . '<footer class="calc-foot"><div class="wrap">GNS Inspect · <a href="mailto:' . GNS_EMAIL . '">' . GNS_EMAIL . '</a> · <a href="' . $home . '">gnsinspect.ca</a></div></footer>'
       . '</body></html>';
}
function calc_message(string $lang, string $title, string $text, string $back = ''): void {
    $b = $back ? '<p><a class="btn ghost" href="' . h($back) . '">' . tr($lang, 'Retour au calculateur', 'Back to the calculator') . '</a></p>' : '';
    calc_page($lang, $title, '<h1>' . h($title) . '</h1><p class="calc-lead">' . $text . '</p>' . $b);
}
