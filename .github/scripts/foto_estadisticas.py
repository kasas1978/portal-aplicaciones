"""Guarda los totales acumulados de GoatCounter (contadores públicos) en estadisticas/historial.json, una foto por día."""
import json, re, sys, datetime, random, urllib.request, urllib.error, os

B = 'https://kasas1978.goatcounter.com/counter/'
APPS = [('Residencias','residencias'),('Portal','portal'),('TGCF','tgcf'),('Conciliación','conciliacion'),
        ('Desvinculación','desvinculacion'),('Compensación','compensacion'),('Baremo permanencia','baremo'),
        ('Calc. permanencia (físicas)','fisicas'),('Vacantes','vacantes'),('Cuadro médico Adeslas','sanidad'),('ISFAS.APP','isfas')]
RUTA = 'estadisticas/historial.json'

def cuenta(ruta, fin):
    req = urllib.request.Request(B + ruta + '.json?start=2020-01-01&end=' + fin, headers={'User-Agent': 'estadisticas-bot'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            j = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return 0
        raise
    return int(re.sub(r'\D', '', str(j.get('count', '0'))) or 0)

def fotografia(fin):
    """Totales acumulados hasta la fecha «fin» (con fin = un día D salen los totales al empezar D)."""
    foto = {}
    for nombre, k in APPS:
        foto[nombre] = [cuenta('%2F' + k, fin), cuenta('instalacion-' + k, fin)]
    v, i = cuenta('%2F', fin), cuenta('instalacion', fin)
    if v or i:
        foto['Vacantes + Adeslas (antiguo)'] = [v, i]
    return foto

dia = datetime.timedelta(days=1)
ahora = datetime.datetime.now(datetime.timezone.utc).date()
# GoatCounter guarda cada respuesta hasta 4 horas: una fecha final distinta cada vez trae el dato al momento.
foto = fotografia((ahora + dia * random.randint(1, 3000)).isoformat())

if sum(x[0] for x in foto.values()) == 0:
    sys.exit('Todos los contadores a 0: no se guarda la foto.')

hist = {}
if os.path.exists(RUTA):
    hist = json.load(open(RUTA, encoding='utf-8'))
hoy = ahora.isoformat()
# Si alguna madrugada no se ejecutó la tarea, se reconstruyen los días que falten.
if hist:
    d = datetime.date.fromisoformat(min(hist)) + dia
    while d < ahora:
        if d.isoformat() not in hist:
            hist[d.isoformat()] = fotografia(d.isoformat())
            print('Recuperado', d.isoformat())
        d += dia
hist[hoy] = foto
for k in sorted(hist)[:-400]:
    del hist[k]
with open(RUTA, 'w', encoding='utf-8') as f:
    json.dump(hist, f, ensure_ascii=False, indent=1, sort_keys=True)
print('Foto', hoy, foto)
