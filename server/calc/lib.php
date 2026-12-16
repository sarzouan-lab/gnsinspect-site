<?php
// GNS Inspect online calculators: input definitions, validation and the
// calculations themselves. Everything is computed here, on the server, only after
// Stripe confirms payment, so the results cannot be read from the page source.
// Built into dist/calc/ by build.py; {{...}} placeholders are filled at build time.
if (basename($_SERVER['SCRIPT_FILENAME'] ?? '') === 'lib.php') { http_response_code(404); exit; }

const GNS_EMAIL = '{{EMAIL}}';
const GNS_SITE  = '{{DOMAIN}}';
define('CALC_PRICES', json_decode('{{PRICES}}', true));   // cents (CAD), from content.py
define('CALC_PAGES', json_decode('{{PAGES}}', true));     // tool page URL per tool and language

// ------------------------------------------------------------------ config
// The Stripe secret key lives OUTSIDE the website folder, in a file the owner
// creates through cPanel (see DEPLOY.md). Nothing secret is ever in the repo.
function calc_config(): array {
    static $cfg = null;
    if ($cfg !== null) return $cfg;
    $cfg = [];
    $root = rtrim($_SERVER['DOCUMENT_ROOT'] ?? __DIR__ . '/..', '/');
    foreach ([dirname($root) . '/gns-private/calc-config.php', getenv('GNS_CALC_CONFIG') ?: ''] as $f) {
        if ($f && is_file($f)) { $c = include $f; if (is_array($c)) { $cfg = $c; break; } }
    }
    // Test mode without Stripe: only ever honoured on the developer's own machine.
    $host = parse_url('http://' . ($_SERVER['HTTP_HOST'] ?? ''), PHP_URL_HOST);
    if (!empty($cfg['mock']) && !in_array($host, ['localhost', '127.0.0.1'], true)) $cfg['mock'] = false;
    return $cfg;
}
function payments_ready(): bool { $c = calc_config(); return !empty($c['mock']) || !empty($c['stripe_secret_key']); }

// ------------------------------------------------------------------ helpers
function h($s) { return htmlspecialchars((string)$s, ENT_QUOTES, 'UTF-8'); }
function tr($lang, $fr, $en) { return $lang === 'fr' ? $fr : $en; }
function num($lang, $x, $d = 2) {
    if (!is_numeric($x)) return h($x);
    $s = number_format((float)$x, $d, $lang === 'fr' ? ',' : '.', $lang === 'fr' ? "\u{202F}" : ',');
    return $s === '-0' || preg_match('/^-0[.,]0+$/', $s) ? substr($s, 1) : $s;
}
function money_cad($lang, $cents) { $v = num($lang, $cents / 100, $cents % 100 ? 2 : 0); return $lang === 'fr' ? "$v\u{00A0}\$" : "CA\$$v"; }

// ------------------------------------------------------------------ input definitions
// tools.json is shared with build.py, which draws the input forms from it.
// Each input: [key, label FR, label EN, unit, default, min, max]
//          or [key, label FR, label EN, unit, default, {value: [label FR, label EN]}]
function calc_tools(): array {
    static $t = null;
    return $t ??= json_decode(file_get_contents(__DIR__ . '/tools.json'), true);
}
const BARS = ['10M' => 11.3, '15M' => 16.0, '20M' => 19.5, '25M' => 25.2, '30M' => 29.9, '35M' => 35.7, '45M' => 43.7, '55M' => 56.4];

// Returns [clean values, list of error messages].
function calc_validate(string $tool, array $raw, string $lang): array {
    $defs = calc_tools()[$tool] ?? null;
    if (!$defs) return [[], [tr($lang, 'Calculateur inconnu.', 'Unknown calculator.')]];
    $v = []; $err = [];
    foreach ($defs['inputs'] as $d) {
        [$k, $fr, $en] = $d; $label = tr($lang, $fr, $en);
        $x = trim((string)($raw[$k] ?? ''));
        if (is_array($d[5])) {
            if (!array_key_exists($x, $d[5])) $err[] = tr($lang, "Choix invalide : $label", "Invalid choice: $label"); else $v[$k] = $x;
        } else {
            $x = str_replace([' ', "\u{202F}", "\u{00A0}", ','], ['', '', '', '.'], $x);
            if (!is_numeric($x)) { $err[] = tr($lang, "Valeur manquante ou invalide : $label", "Missing or invalid value: $label"); continue; }
            $x = (float)$x;
            if ($x < $d[5] || $x > $d[6]) $err[] = tr($lang, "$label : entre {$d[5]} et {$d[6]}", "$label: between {$d[5]} and {$d[6]}");
            $v[$k] = $x;
        }
    }
    if (!$err && $tool === 'beam' && $v['a'] > $v['L']) $err[] = tr($lang, 'La position a doit être comprise entre 0 et L.', 'Position a must be between 0 and L.');
    if (!$err && $tool === 'snow' && $v['l'] < $v['w']) $err[] = tr($lang, 'l doit être au moins égal à w.', 'l must be at least w.');
    return [$v, $err];
}

// ------------------------------------------------------------------ calculations
// Each returns ['steps' => [[label, expression, value, unit, decimals]], 'results' => [...same...], 'notes' => [fr, en]]
function S($lang, $fr, $en, $expr, $val, $unit = '', $d = 3) { return [tr($lang, $fr, $en), $expr, $val, $unit, $d]; }

function calc_run(string $tool, array $v, string $lang): array {
    return ('calc_' . $tool)($v, $lang);
}

function imp($cat, $vals) { return $vals[array_search($cat, ['Low', 'Normal', 'High', 'Post-disaster'], true)]; }

function calc_beam($v, $lang) {
    extract($v); $b = $L - $a;
    $cases = [1 => [1.4 * $wD, 1.4 * $PD], 2 => [1.25 * $wD + 1.5 * $wL, 1.25 * $PD + 1.5 * $PL]];
    $st = [S($lang, 'Distance b', 'Distance b', 'b = L − a', $b, 'm'),
           S($lang, 'Réaction gauche spécifiée (D + L)', 'Specified left reaction (D + L)', 'RA = (wD+wL)·L/2 + (PD+PL)·b/L', ($wD + $wL) * $L / 2 + ($PD + $PL) * $b / $L, 'kN', 2),
           S($lang, 'Réaction droite spécifiée (D + L)', 'Specified right reaction (D + L)', 'RB = (wD+wL)·L/2 + (PD+PL)·a/L', ($wD + $wL) * $L / 2 + ($PD + $PL) * $a / $L, 'kN', 2)];
    $Mf = 0; $Vf = 0;
    foreach ($cases as $k => [$w, $P]) {
        $RA = $w * $L / 2 + $P * $b / $L; $RB = $w * $L / 2 + $P * $a / $L;
        $M = function ($x) use ($RA, $w, $P, $a) { return $RA * $x - $w * $x * $x / 2 - $P * max($x - $a, 0); };
        $cand = [$a];
        if ($w > 0) { $cand[] = min(max($RA / $w, 0), $a); $cand[] = max(min(($RA - $P) / $w, $L), $a); }
        $m = max(array_map($M, $cand)); $V = max($RA, $RB);
        $lbl = $k === 1 ? '1,4D' : '1,25D + 1,5L'; $lblE = $k === 1 ? '1.4D' : '1.25D + 1.5L';
        $st[] = S($lang, "Charge répartie pondérée, cas $lbl", "Factored UDL, case $lblE", $k === 1 ? 'wf = 1.4·wD' : 'wf = 1.25·wD + 1.5·wL', $w, 'kN/m', 2);
        $st[] = S($lang, "Charge ponctuelle pondérée, cas $lbl", "Factored point load, case $lblE", $k === 1 ? 'Pf = 1.4·PD' : 'Pf = 1.25·PD + 1.5·PL', $P, 'kN', 2);
        $st[] = S($lang, "Réactions pondérées, cas $lbl (gauche / droite)", "Factored reactions, case $lblE (left / right)", 'RA = wf·L/2 + Pf·b/L ; RB = wf·L/2 + Pf·a/L', num($lang, $RA, 2) . ' / ' . num($lang, $RB, 2), 'kN');
        $st[] = S($lang, "Moment pondéré max., cas $lbl", "Max factored moment, case $lblE", 'max M(x) at x = a and where V(x) = 0', $m, 'kN·m', 2);
        $Mf = max($Mf, $m); $Vf = max($Vf, $V);
    }
    // deflections (mm): superposition of UDL and point load, sampled finely along the span
    $EI = $E * $I * 1e6; $Lm = $L * 1000; $am = $a * 1000; $bm = $Lm - $am;
    $defl = function ($w, $P) use ($EI, $Lm, $am, $bm) {
        $mx = 0;
        for ($i = 0; $i <= 2000; $i++) {
            $x = $Lm * $i / 2000;
            $u = $w * $x * ($Lm ** 3 - 2 * $Lm * $x * $x + $x ** 3) / (24 * $EI);
            $p = ($x <= $am ? $P * 1e3 * $bm * $x * ($Lm ** 2 - $bm ** 2 - $x ** 2) : $P * 1e3 * $am * ($Lm - $x) * (2 * $Lm * $x - $x * $x - $am * $am)) / (6 * $Lm * $EI);
            $mx = max($mx, $u + $p);
        }
        return $mx;
    };
    $dL = $defl($wL, $PL); $dT = $defl($wD + $wL, $PD + $PL); $aL = $Lm / $limL; $aT = $Lm / $limT;
    $st[] = S($lang, 'Rigidité EI', 'Stiffness EI', 'EI = E·I', $EI / 1e12, '×10¹² N·mm²', 3);
    $st[] = S($lang, 'Flèche, charge répartie', 'Deflection, uniform load', 'Δ(x) = w·x·(L³ − 2Lx² + x³) / (24EI)', '—');
    $st[] = S($lang, 'Flèche, charge ponctuelle', 'Deflection, point load', 'Δ(x) = P·b·x·(L² − b² − x²) / (6LEI), x ≤ a', '—');
    $ok = $dL <= $aL && $dT <= $aT;
    $res = [S($lang, 'Moment pondéré déterminant', 'Governing factored moment', 'Mf', $Mf, 'kN·m', 1),
            S($lang, 'Effort tranchant pondéré déterminant', 'Governing factored shear', 'Vf', $Vf, 'kN', 1),
            S($lang, 'Flèche max., surcharge', 'Max deflection, live load', 'ΔL', $dL, 'mm', 2),
            S($lang, 'Flèche max., charge totale', 'Max deflection, total load', 'ΔT', $dT, 'mm', 2),
            S($lang, 'Flèches admissibles (surcharge / totale)', 'Allowable deflections (live / total)', 'L/' . (int)$limL . ' ; L/' . (int)$limT, num($lang, $aL, 1) . ' / ' . num($lang, $aT, 1), 'mm'),
            S($lang, 'Vérification de la flèche', 'Deflection check', '', $ok ? tr($lang, 'CONFORME', 'OK') : tr($lang, 'DÉPASSE', 'EXCEEDS'))];
    if ($Mr > 0) $res[] = S($lang, 'Taux d’utilisation en flexion', 'Moment utilization', 'Mf / Mr', $Mf / $Mr, '', 2);
    if ($Vr > 0) $res[] = S($lang, 'Taux d’utilisation en cisaillement', 'Shear utilization', 'Vf / Vr', $Vf / $Vr, '', 2);
    return ['steps' => $st, 'results' => $res, 'notes' => [
        'Membrure prismatique simplement appuyée, comportement élastique linéaire, charges gravitaires seulement. La résistance, le déversement, l’appui, les vibrations et la flèche à long terme ne sont pas calculés.',
        'Prismatic simply supported member, linear elastic behaviour, gravity loads only. Member resistance, lateral-torsional buckling, bearing, vibration and long-term deflection are not computed.']];
}

function calc_snow($v, $lang) {
    extract($v);
    $IsU = imp($cat, [0.8, 1.0, 1.15, 1.25]); $IsS = 0.9;
    $lc = 2 * $w - $w * $w / $l;
    $Cb = $lc <= 70 / ($Cw * $Cw) ? 0.8 : (1 / $Cw) * (1 - (1 - 0.8 * $Cw) * exp(-($lc * $Cw * $Cw - 70) / 100));
    $Cs = $slip === 'Yes' ? ($alpha <= 15 ? 1 : ($alpha <= 60 ? (60 - $alpha) / 45 : 0)) : ($alpha <= 30 ? 1 : ($alpha <= 70 ? (70 - $alpha) / 40 : 0));
    $base = $Ss * $Cb * $Cw * $Cs * $Ca; $Srx = min($Sr, $base);
    $S = $IsU * ($base + $Srx); $SS = $IsS * ($base + $Srx);
    return ['steps' => [
        S($lang, 'Coefficient de risque, ÉLU', 'Importance factor, ULS', 'Is (Table 4.1.6.2.-A)', $IsU, '', 2),
        S($lang, 'Coefficient de risque, ÉLS', 'Importance factor, SLS', 'Is (Table 4.1.6.2.-A)', $IsS, '', 2),
        S($lang, 'Longueur caractéristique', 'Characteristic length', 'lc = 2w − w²/l', $lc, 'm', 2),
        S($lang, 'Coefficient de base Cb', 'Basic roof snow load factor Cb', $lc <= 70 / ($Cw * $Cw) ? 'lc ≤ 70/Cw² → Cb = 0.8' : 'Cb = (1/Cw)·[1 − (1 − 0.8Cw)·exp(−(lc·Cw² − 70)/100)]', $Cb, '', 4),
        S($lang, 'Coefficient de pente Cs', 'Slope factor Cs', $slip === 'Yes' ? 'Cs = (60° − α)/45°, 15° < α ≤ 60°' : 'Cs = (70° − α)/40°, 30° < α ≤ 70°', $Cs, '', 4),
        S($lang, 'Charge de base Ss·Cb·Cw·Cs·Ca', 'Base load Ss·Cb·Cw·Cs·Ca', '', $base, 'kPa', 3),
        S($lang, 'Pluie retenue', 'Rain load used', 'Sr* = min(Sr, Ss·Cb·Cw·Cs·Ca)', $Srx, 'kPa', 3),
    ], 'results' => [
        S($lang, 'Charge de neige spécifiée, ÉLU', 'Specified snow load, ULS', 'S = Is·[Ss·(Cb·Cw·Cs·Ca) + Sr]', $S, 'kPa', 2),
        S($lang, 'Charge pondérée (principale)', 'Factored load (principal)', '1.5·S', 1.5 * $S, 'kPa', 2),
        S($lang, 'Charge de neige spécifiée, ÉLS', 'Specified snow load, SLS', 'S (Is = 0.9)', $SS, 'kPa', 2),
        S($lang, 'Charge ÉLU en lb/pi²', 'ULS load in psf', '× 20.885', $S * 20.885, 'psf', 1),
    ], 'notes' => [
        'Charge uniforme équilibrée seulement. Les accumulations (parapets, dénivellations), le glissement, les noues et les charges déséquilibrées doivent être vérifiés séparément. Ss et Sr proviennent du tableau C-2 du CNB pour la municipalité.',
        'Balanced uniform load only. Drifts at parapets and steps, sliding snow, valleys and unbalanced loads must be checked separately. Ss and Sr come from NBCC Table C-2 for the municipality.']];
}

function calc_wind($v, $lang) {
    extract($v);
    $IwU = imp($cat, [0.8, 1.0, 1.15, 1.25]); $IwS = 0.75;
    $ce = fn($z) => $ter === 'Open' ? max(0.9, ($z / 10) ** 0.2) : max(0.7, 0.7 * ($z / 12) ** 0.3);
    $Ce = $ce($h); $Cei = $cei === 'h' ? $Ce : $ce($h / 2);
    [$cmin, $cmax] = ['1' => [-0.15, 0], '2' => [-0.45, 0.30], '3' => [-0.70, 0.70]][$cpi];
    $net = fn($I, $cg, $cp) => $I * $q * $Ct * ($Ce * $cg - $Cei * $Cgi * $cp);
    $pin = $net($IwU, $CgCpP, $cmin); $pout = $net($IwU, $CgCpN, $cmax);
    $ceF = $ter === 'Open' ? 'Ce = (h/10)^0.2 ≥ 0.9' : 'Ce = 0.7·(h/12)^0.3 ≥ 0.7';
    return ['steps' => [
        S($lang, 'Coefficient de risque, ÉLU / ÉLS', 'Importance factor, ULS / SLS', 'Iw (Table 4.1.7.3.)', num($lang, $IwU, 2) . ' / ' . num($lang, $IwS, 2)),
        S($lang, 'Coefficient d’exposition à h', 'Exposure factor at h', $ceF, $Ce, '', 4),
        S($lang, 'Coefficient d’exposition intérieur', 'Internal exposure factor', "Cei at $cei", $Cei, '', 4),
        S($lang, 'Cpi min. / max.', 'Cpi min / max', 'Table 4.1.7.7.', num($lang, $cmin, 2) . ' / ' . num($lang, $cmax, 2)),
        S($lang, 'Pression nette', 'Net pressure', 'p = Iw·q·Ct·(Ce·CgCp − Cei·Cgi·Cpi)', '—'),
    ], 'results' => [
        S($lang, 'Pression nette vers l’intérieur, spécifiée', 'Net inward pressure, specified', 'CgCp+ with Cpi min', $pin, 'kPa', 3),
        S($lang, 'Pression nette vers l’extérieur (succion), spécifiée', 'Net outward pressure (suction), specified', 'CgCp− with Cpi max', $pout, 'kPa', 3),
        S($lang, 'Pressions pondérées 1,4W (int. / ext.)', 'Factored 1.4W (inward / outward)', '1.4·p', num($lang, 1.4 * $pin, 3) . ' / ' . num($lang, 1.4 * $pout, 3), 'kPa'),
        S($lang, 'Pressions ÉLS (int. / ext.)', 'SLS pressures (inward / outward)', 'Iw = 0.75', num($lang, $net($IwS, $CgCpP, $cmin), 3) . ' / ' . num($lang, $net($IwS, $CgCpN, $cmax), 3), 'kPa'),
        S($lang, 'Pression ÉLU déterminante en lb/pi²', 'Governing ULS pressure in psf', '× 20.885', max(abs($pin), abs($pout)) * 20.885, 'psf', 1),
    ], 'notes' => [
        'Méthode statique pour revêtements, fixations et éléments secondaires. q provient du tableau C-2 du CNB et CgCp de la figure 4.1.7.6 pour la zone et l’aire tributaire. Les bâtiments hors des limites de 4.1.7.2 exigent la méthode dynamique.',
        'Static procedure for cladding, fasteners and secondary members. q comes from NBCC Table C-2 and CgCp from Figure 4.1.7.6 for the zone and tributary area. Buildings outside the limits of 4.1.7.2 need the dynamic procedure.']];
}

function calc_rebar($v, $lang) {
    extract($v);
    $db = BARS[$bar]; $k1 = $top === 'Yes' ? 1.3 : 1.0; $k2 = ['Epoxy-A' => 1.5, 'Epoxy-B' => 1.2][$coat] ?? 1.0;
    $k12 = min($k1 * $k2, 1.7); $k3 = ['Low' => 1.3, 'Semi-low' => 1.2][$dens] ?? 1.0; $k4 = $db <= 19.5 ? 0.8 : 1.0;
    $rfc = min(sqrt($fc), 8); $coef = $case === 'a' ? 0.45 : 0.6;
    $ld = max(300, $coef * $k12 * $k3 * $k4 * $fy / $rfc * $db);
    $ldc = max(200, 0.24 * $fy / $rfc * $db, 0.044 * $fy * $db);
    $ldh = max(150, 8 * $db, 100 * $db / $rfc * $fy / 400);
    return ['steps' => [
        S($lang, 'Diamètre nominal', 'Nominal diameter', "db ($bar)", $db, 'mm', 1),
        S($lang, 'Coefficients k1, k2', 'Factors k1, k2', 'k1·k2 ≤ 1.7', num($lang, $k1, 2) . ' · ' . num($lang, $k2, 2) . ' → ' . num($lang, $k12, 2)),
        S($lang, 'Coefficients k3, k4', 'Factors k3, k4', 'k4 = 0.8 for 20M and smaller', num($lang, $k3, 2) . ' ; ' . num($lang, $k4, 2)),
        S($lang, '√f\'c retenu', '√f\'c used', '√f\'c ≤ 8 MPa (12.1.2)', $rfc, 'MPa', 3),
        S($lang, 'Coefficient du cas', 'Coefficient for the case', "case $case", $coef, '', 2),
    ], 'results' => [
        S($lang, 'Longueur de développement en traction', 'Tension development length', "ld = {$coef}·k1k2·k3·k4·fy/√f'c·db ≥ 300", $ld, 'mm', 0),
        S($lang, 'Chevauchement, classe A / classe B', 'Lap splice, Class A / Class B', '1.0·ld ; 1.3·ld (12.15)', num($lang, $ld, 0) . ' / ' . num($lang, 1.3 * $ld, 0), 'mm'),
        S($lang, 'Longueur de développement en compression', 'Compression development length', "ldc = max(0.24·fy/√f'c·db, 0.044·fy·db, 200)", $ldc, 'mm', 0),
        S($lang, 'Crochet normalisé', 'Standard hook', "ldh = 100·db/√f'c·fy/400 ≥ 8db, 150", $ldh, 'mm', 0),
        S($lang, 'ld en diamètres de barre', 'ld in bar diameters', 'ld / db', $ld / $db, '', 1),
    ], 'notes' => [
        'Méthode simplifiée du 12.2.3, valable seulement si l’enrobage net ≥ db et l’espacement net ≥ 1,4db; sinon utiliser l’équation générale du 12.2.2. Les coefficients de réduction du 12.3.3 et du 12.5.3 ne sont pas appliqués (prudent). Les paquets de barres ne sont pas traités.',
        'Simplified method of 12.2.3, valid only where clear cover ≥ db and clear spacing ≥ 1.4db; otherwise use the general equation of 12.2.2. Reduction factors of 12.3.3 and 12.5.3 are not applied (conservative). Bundled bars are not covered.']];
}

function calc_rsi($v, $lang) {
    extract($v);
    $sum = $fo + $fi; for ($i = 1; $i <= 6; $i++) $sum += $v["L$i"];
    $lay = 1 / ($ff / $Rf + (1 - $ff) / max($Rc, 1e-9));
    $Rpp = 1 / ($ff / ($sum + $Rf) + (1 - $ff) / ($sum + $Rc)); $Rip = $sum + $lay; $Rnom = $sum + $Rc;
    return ['steps' => [
        S($lang, 'Somme des couches continues et des films d’air', 'Sum of continuous layers and air films', 'ΣR', $sum, 'm²·K/W', 3),
        S($lang, 'Couche à ossature, conductance pondérée', 'Framed layer, area-weighted conductance', 'R = 1 / (f/Rf + (1 − f)/Rc)', $lay, 'm²·K/W', 3),
    ], 'results' => [
        S($lang, 'RSI effective, chemins parallèles', 'Effective RSI, parallel path', 'RSI = 1 / [f/(ΣR + Rf) + (1 − f)/(ΣR + Rc)]', $Rpp, 'm²·K/W', 2),
        S($lang, 'RSI effective, plans isothermes', 'Effective RSI, isothermal planes', 'RSI = ΣR + R(framed layer)', $Rip, 'm²·K/W', 2),
        S($lang, 'R effectif (impérial), chemins parallèles', 'Effective R (imperial), parallel path', 'RSI × 5.678', $Rpp * 5.678, 'ft²·°F·h/Btu', 1),
        S($lang, 'Coefficient U effectif', 'Effective U-value', 'U = 1 / RSI', 1 / $Rpp, 'W/(m²·K)', 3),
        S($lang, 'Réduction due à l’ossature', 'Reduction from framing', '1 − RSI / (ΣR + Rc)', 100 * (1 - $Rpp / $Rnom), '%', 1),
        S($lang, 'Vérification (chemins parallèles)', 'Check (parallel path)', 'RSI ≥ ' . num($lang, $req, 2), $Rpp >= $req ? tr($lang, 'CONFORME', 'MEETS') : tr($lang, 'INSUFFISANT', 'BELOW')),
    ], 'notes' => [
        'Assemblages opaques à ossature de bois seulement; ne s’applique pas aux ossatures d’acier. Les ponts thermiques linéaires et ponctuels (rives de dalle, balcons, fixations) ne sont pas inclus. Les exigences varient selon la zone climatique et la voie de conformité.',
        'Wood-frame opaque assemblies only; not valid for steel studs. Linear and point thermal bridges (slab edges, balconies, fasteners) are not included. Requirements vary by climate zone and compliance path.']];
}
