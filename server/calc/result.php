<?php
// Shows the results and the detailed calculation once Stripe confirms payment.
// The inputs travel in the Checkout Session's metadata and are validated again here.
require __DIR__ . '/lib.php';
require __DIR__ . '/page.php';

$cfg = calc_config();
$sid = (string)($_GET['session_id'] ?? '');
$paid = null;   // amount actually paid, in cents, for the receipt line
$data = null;

if (!empty($cfg['mock']) && isset($_GET['mock'])) {
    $data = json_decode((string)base64_decode((string)$_GET['mock']), true);
    $created = time(); $paid = 0;
} elseif (preg_match('/^cs_(test|live)_[A-Za-z0-9]{10,200}$/', $sid) && !empty($cfg['stripe_secret_key'])) {
    $ch = curl_init('https://api.stripe.com/v1/checkout/sessions/' . $sid);
    curl_setopt_array($ch, [CURLOPT_RETURNTRANSFER => true, CURLOPT_USERPWD => $cfg['stripe_secret_key'] . ':', CURLOPT_TIMEOUT => 20]);
    $s = json_decode((string)curl_exec($ch), true);
    $code = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
    curl_close($ch);
    if ($code === 200 && in_array($s['payment_status'] ?? '', ['paid', 'no_payment_required'], true)) {
        $data = ['tool' => $s['metadata']['tool'] ?? '', 'lang' => $s['metadata']['lang'] ?? 'fr', 'inputs' => $s['metadata']['inputs'] ?? ''];
        $created = (int)($s['created'] ?? time()); $paid = (int)($s['amount_total'] ?? 0);
    }
}

$lang = (($data['lang'] ?? ($_GET['lang'] ?? 'fr')) === 'en') ? 'en' : 'fr';
$tools = calc_tools();
if (!$data || !isset($tools[$data['tool']])) {
    http_response_code(404);
    calc_message($lang, tr($lang, 'Résultat introuvable', 'Result not found'),
        tr($lang, 'Ce lien ne correspond à aucun paiement confirmé. Si vous venez de payer, actualisez la page dans quelques secondes. Sinon, écrivez-nous à ', 'This link does not match a confirmed payment. If you have just paid, refresh the page in a few seconds. Otherwise, write to us at ') . GNS_EMAIL . '.');
    exit;
}
$tool = $data['tool'];
[$v, $err] = calc_validate($tool, (array)json_decode((string)$data['inputs'], true), $lang);
if ($err) { calc_message($lang, tr($lang, 'Erreur', 'Error'), tr($lang, 'Données invalides. Écrivez-nous à ', 'Invalid inputs. Write to us at ') . GNS_EMAIL . '.'); exit; }
$r = calc_run($tool, $v, $lang);
$def = $tools[$tool];

$cell = fn($x, $d) => is_numeric($x) ? num($lang, $x, $d) : h($x);
$rows = function ($list, $cls = '') use ($cell) {
    $o = '';
    foreach ($list as [$label, $expr, $val, $unit, $d]) {
        $o .= '<tr' . ($cls ? " class=\"$cls\"" : '') . '><th scope="row">' . h($label) . '</th><td class="expr">' . h($expr) . '</td><td class="val">' . $cell($val, $d) . '</td><td class="unit">' . h($unit) . '</td></tr>';
    }
    return $o;
};
$in = '';
foreach ($def['inputs'] as $d) {
    $x = $v[$d[0]];
    $shown = is_array($d[5]) ? h(tr($lang, ...$d[5][$x])) : num($lang, $x, abs($x) >= 1000 || $x == floor($x) ? 0 : (abs($x) < 1 ? 3 : 2));
    $in .= '<tr><th scope="row">' . h(tr($lang, $d[1], $d[2])) . '</th><td class="val">' . $shown . '</td><td class="unit">' . h($d[3]) . '</td></tr>';
}
$date = (new DateTime('@' . $created))->setTimezone(new DateTimeZone('America/Toronto'))->format('Y-m-d H:i');
$again = CALC_PAGES[$tool][$lang] ?? '/';
$receipt = $paid ? tr($lang, 'Payé ', 'Paid ') . money_cad($lang, $paid) . ' · ' : '';

$body = '<p class="calc-meta">' . h($def['ref']) . ' · ' . $receipt . h($date) . '</p>'
  . '<h1>' . h(tr($lang, ...$def['name'])) . '</h1>'
  . '<div class="calc-actions noprint"><button class="btn" onclick="window.print()">' . tr($lang, 'Imprimer ou enregistrer en PDF', 'Print or save as PDF') . '</button>'
  . '<a class="btn ghost" href="' . h($again) . '#calculer">' . tr($lang, 'Nouveau calcul', 'New calculation') . '</a></div>'
  . '<p class="calc-note noprint">' . tr($lang, 'Conservez cette page : enregistrez-la en PDF ou gardez le lien. Votre reçu Stripe vous est envoyé par courriel.', 'Keep this page: save it as a PDF or keep the link. Your Stripe receipt is sent to you by email.') . '</p>'
  . '<h2>' . tr($lang, 'Résultats', 'Results') . '</h2><table class="calc-table results">' . $rows($r['results'], 'res') . '</table>'
  . '<h2>' . tr($lang, 'Calcul détaillé', 'Detailed calculation') . '</h2><table class="calc-table">' . $rows($r['steps']) . '</table>'
  . '<h2>' . tr($lang, 'Données saisies', 'Inputs') . '</h2><table class="calc-table inputs">' . $in . '</table>'
  . '<h2>' . tr($lang, 'Hypothèses et limites', 'Assumptions and limits') . '</h2><p>' . h(tr($lang, ...$r['notes'])) . '</p>'
  . '<div class="callout">' . tr($lang,
      'Aide au calcul destinée aux professionnels qualifiés. Elle ne remplace ni le jugement d’un ingénieur, ni le texte intégral du code ou de la norme, ni une analyse propre au projet. L’utilisateur est responsable des données saisies et de la vérification des résultats.',
      'Calculation aid for qualified professionals. It does not replace an engineer’s judgment, the full text of the code or standard, or project-specific analysis. The user is responsible for the inputs and for checking the results.') . '</div>';
calc_page($lang, tr($lang, ...$def['name']), $body);
