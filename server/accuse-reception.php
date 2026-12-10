<?php
// Acknowledgement email sent to the visitor right after a quote request.
// Called in the background by the quote form (navigator.sendBeacon); the request
// itself still goes to Web3Forms, so a failure here never loses a lead.
// The message is fixed text: nothing typed by the visitor is copied into it.

const FROM_EMAIL = '{{EMAIL}}';
const PHONE      = '{{PHONE}}';
const HOSTS      = ['gnsinspect.ca', 'www.gnsinspect.ca'];
const PER_IP_PER_HOUR = 3;
const TOTAL_PER_HOUR  = 40;

http_response_code(204);
header('Cache-Control: no-store');

if ($_SERVER['REQUEST_METHOD'] !== 'POST') exit;
if (!empty($_POST['botcheck'])) exit;                      // honeypot

// only accept calls coming from our own pages
$src = $_SERVER['HTTP_ORIGIN'] ?? ($_SERVER['HTTP_REFERER'] ?? '');
if (!in_array(parse_url($src, PHP_URL_HOST), HOSTS, true)) exit;

$to = trim($_POST['email'] ?? '');
if (strlen($to) > 120 || preg_match('/[\r\n,;]/', $to) || !filter_var($to, FILTER_VALIDATE_EMAIL)) exit;

// rate limit: a few per visitor, and a ceiling for the whole site
function allow($name, $max) {
    $file = sys_get_temp_dir() . '/gns_ack_' . $name;
    $now = time();
    $hits = array_filter(array_map('intval', @file($file) ?: []), fn($t) => $t > $now - 3600);
    if (count($hits) >= $max) return false;
    $hits[] = $now;
    @file_put_contents($file, implode("\n", $hits), LOCK_EX);
    return true;
}
if (!allow(md5($_SERVER['REMOTE_ADDR'] ?? ''), PER_IP_PER_HOUR) || !allow('all', TOTAL_PER_HOUR)) exit;

// Always bilingual: French first, English below, whatever page the visitor used.
$subject = 'Nous avons bien reçu votre demande / We received your request - GNS Inspect';
$body = "Bonjour,\n\n"
      . "Merci d’avoir communiqué avec GNS Inspect. Nous avons bien reçu votre demande et un ingénieur vous répondra dans les 24 heures ouvrables.\n\n"
      . "Si votre situation est urgente (condition dangereuse, chute de matériaux, avis de la Ville ou de la RBQ), appelez-nous directement au " . PHONE . ".\n\n"
      . "Pour accélérer le traitement, vous pouvez répondre à ce courriel en joignant les documents que vous avez sous la main : plans, rapports antérieurs, factures d’énergie ou photos.\n\n"
      . "L’équipe GNS Inspect\n" . PHONE . "\nhttps://gnsinspect.ca/\n"
      . "\n------------------------------------------------------------\n\n"
      . "Hello,\n\n"
      . "Thank you for contacting GNS Inspect. We have received your request and an engineer will get back to you within 24 business hours.\n\n"
      . "If your situation is urgent (dangerous condition, falling material, notice from the City or the RBQ), please call us directly at " . PHONE . ".\n\n"
      . "To speed things up, you can reply to this email with any document you have on hand: drawings, previous reports, energy bills or photos.\n\n"
      . "The GNS Inspect team\n" . PHONE . "\nhttps://gnsinspect.ca/en/\n";

$headers = 'From: GNS Inspect <' . FROM_EMAIL . ">\r\n"
         . 'Reply-To: ' . FROM_EMAIL . "\r\n"
         . "MIME-Version: 1.0\r\nContent-Type: text/plain; charset=UTF-8\r\nContent-Transfer-Encoding: 8bit\r\n"
         . "Auto-Submitted: auto-replied\r\n";
@mail($to, '=?UTF-8?B?' . base64_encode($subject) . '?=', $body, $headers, '-f' . FROM_EMAIL);
