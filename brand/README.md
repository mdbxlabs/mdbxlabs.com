# Logo mdbxlabs

Direzione «Moduli»: quattro tessere, una per lettera.

- **M**: un quadrato con una V incisa dall'alto.
- **D**: un mezzo disco arancio, l'unico colore del segno.
- **B**: un fusto con due curve uguali.
- **X**: due triangoli che si toccano al centro.

Il nome è in Outfit 600 (SIL Open Font License) e sta sulla stessa griglia del simbolo: le minuscole sono alte quanto una tessera. Nei file le lettere sono già convertite in tracciati, quindi il font non serve per usarli.

## Colori

| Nome | Hex | Uso |
|---|---|---|
| Inchiostro | `#101418` | segno e testo su chiaro, fondo scuro |
| Arancio | `#F26B1D` | solo la D e pochi punti forti; sopra, testo sempre inchiostro |
| Carta | `#F3F4F1` | fondo chiaro, segno su scuro |

## File

| File | Quando usarlo |
|---|---|
| `svg/mdbxlabs-logo.svg` | logo orizzontale su fondo chiaro |
| `svg/mdbxlabs-logo-negativ.svg` | logo orizzontale su fondo scuro |
| `svg/mdbxlabs-logo-verticale*.svg` | logo verticale, chiaro e scuro |
| `svg/mdbxlabs-simbol*.svg` | solo il simbolo, chiaro e scuro |
| `svg/mdbxlabs-avatar*.svg`, `png/mdbxlabs-avatar*-1024.png` | profili social: GitHub, X, LinkedIn |
| `svg/mdbxlabs-favicon.svg`, `png/mdbxlabs-favicon-*.png` | favicon 32, apple-touch-icon 180, PWA 512 |
| `svg/mdbxlabs-semnatura.svg` | firma «un proiect mdbxlabs» per i siti dei progetti |

I PNG hanno fondo trasparente, tranne gli avatar.

## Rigenerare

`genera-logo.py` ricostruisce tutti gli SVG. Richiede Python 3 con `fonttools` e i file del font Outfit; per i PNG serve `rsvg-convert`.
