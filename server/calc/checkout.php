<?php
// Receives the calculator form, checks the inputs and sends the visitor to Stripe
// Checkout. Nothing is calculated here: results are computed in result.php only
// once Stripe confirms the payment.
require __DIR__ . '/lib.php';
require __DIR__ . '/page.php';

$lang = ($_POST['lang'] ?? 'fr') === 'en' ? 'en' : 'fr';
$tool = (string)($_POST['tool'] ?? '');
$tools = calc_tools();
$back = CALC_PAGES[$tool][$lang] ?? ($lang === 'fr' ? '/' : '/en/');

if ($_SERVER['REQUEST_METHOD'] !== 'POST' || !isset($tools[$tool])) { header('Location: ' . $back, true, 303); exit; }
if (!empty($_POST['botcheck'])) { header('Location: ' . $back, true, 303); exit; }

// a few checkouts per visitor per hour is plenty for a real person
function allow($name, $max) {
    $file = sys_get_temp_dir() . '/gns_calc_' . $name; $now = time();
    $hits = array_filter(array_map('intval', @file($file) ?: []), fn($t) => $t > $now - 3600);
    if (count($hits) >= $max) return false;
    $hits[] = $now; @file_put_contents($file, implode("\n", $hits), LOCK_EX); return true;
}
if (!allow(md5($_SERVER['REMOTE_ADDR'] ?? ''), 30) || !allow('all', 300)) {
    calc_message($lang, tr($lang, 'Trop de demandes', 'Too many requests'), tr($lang, 'Veuillez réessayer dans quelques minutes.', 'Please try again in a few minutes.'), $back); exit;
}

[$v, $err] = calc_validate($tool, (array)($_POST['in'] ?? []), $lang);
if ($err) {
    calc_message($lang, tr($lang, 'Vérifiez vos données', 'Please check your inputs'), '<ul><li>' . implode('</li><li>', array_map('h', $err)) . '</li></ul>', $back); exit;
}
$meta = json_encode($v, JSON_UNESCAPED_UNICODE | JSON_PRESERVE_ZERO_FRACTION);
$name = tr($lang, ...$tools[$tool]['name']);

if (!payments_ready()) {
    $mail = 'mailto:' . GNS_EMAIL . '?subject=' . rawurlencode(tr($lang, 'Calcul en ligne : ', 'Online calculation: ') . $name);
    calc_message($lang, tr($lang, 'Le paiement en ligne ouvre bientôt', 'Online payment opens soon'),
        tr($lang, 'Le paiement par carte n’est pas encore actif. Écrivez-nous à ', 'Card payment is not active yet. Write to us at ')
        . '<a href="' . h($mail) . '">' . GNS_EMAIL . '</a>' . tr($lang, ' et nous vous enverrons le calcul.', ' and we will send you the calculation.'), $back);
    exit;
}
$cfg = calc_config();

if (!empty($cfg['mock'])) {   // local testing only (see lib.php)
    header('Location: result.php?mock=' . rawurlencode(base64_encode(json_encode(['tool' => $tool, 'lang' => $lang, 'inputs' => $meta]))), true, 303); exit;
}

$price = (int)(CALC_PRICES[$tool] ?? 0);
$params = [
    'mode' => 'payment',
    'locale' => $lang,
    'line_items[0][quantity]' => 1,
    'line_items[0][price_data][currency]' => 'cad',
    'line_items[0][price_data][unit_amount]' => $price,
    'line_items[0][price_data][product_data][name]' => tr($lang, 'Calcul en ligne : ', 'Online calculation: ') . $name,
    'line_items[0][price_data][product_data][description]' => tr($lang, 'Résultats et calculs détaillés, GNS Inspect', 'Results and detailed calculations, GNS Inspect'),
    'billing_address_collection' => 'required',
    'allow_promotion_codes' => 'true',
    'metadata[tool]' => $tool,
    'metadata[lang]' => $lang,
    'metadata[inputs]' => $meta,
    'payment_intent_data[description]' => 'GNS calc ' . $tool,
    'success_url' => GNS_SITE . '/calc/result.php?session_id={CHECKOUT_SESSION_ID}',
    'cancel_url' => GNS_SITE . $back . '#calculer',
];
// Sales tax: Stripe Tax (0.5% of a sale, only where the business is registered) works out
// GST/HST and QST from the buyer's billing address; buyers outside Canada pay none.
// Turned on by 'stripe_tax' => true in the private config once the registrations are
// entered in the Stripe dashboard (see DEPLOY.md).
if (!empty($cfg['stripe_tax'])) {
    $params['automatic_tax[enabled]'] = 'true';
    $params['line_items[0][price_data][tax_behavior]'] = 'exclusive';
    $params['line_items[0][price_data][product_data][tax_code]'] = 'txcd_10000000';  // electronically supplied services
}

if ($price < 50 || strlen($meta) > 500) {
    calc_message($lang, tr($lang, 'Erreur', 'Error'), tr($lang, 'Ce calcul ne peut pas être payé en ligne pour le moment. Écrivez-nous à ', 'This calculation cannot be paid online right now. Write to us at ') . GNS_EMAIL . '.', $back); exit;
}

$ch = curl_init('https://api.stripe.com/v1/checkout/sessions');
curl_setopt_array($ch, [CURLOPT_POST => true, CURLOPT_POSTFIELDS => http_build_query($params), CURLOPT_RETURNTRANSFER => true,
    CURLOPT_USERPWD => $cfg['stripe_secret_key'] . ':', CURLOPT_TIMEOUT => 20]);
$res = json_decode((string)curl_exec($ch), true);
$code = curl_getinfo($ch, CURLINFO_RESPONSE_CODE);
curl_close($ch);

if ($code === 200 && !empty($res['url']) && str_starts_with($res['url'], 'https://checkout.stripe.com/')) {
    header('Location: ' . $res['url'], true, 303); exit;
}
error_log('GNS calc checkout failed: HTTP ' . $code . ' ' . ($res['error']['message'] ?? ''));
calc_message($lang, tr($lang, 'Le paiement n’a pas pu démarrer', 'Payment could not start'),
    tr($lang, 'Aucun montant n’a été prélevé. Réessayez dans un moment ou écrivez-nous à ', 'Nothing was charged. Please try again shortly or write to us at ') . GNS_EMAIL . '.', $back);
