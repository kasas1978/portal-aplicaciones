"""Guarda los totales acumulados de GoatCounter (contadores públicos) en estadisticas/historial.json, una foto por día."""
import json, re, sys, datetime, urllib.request, urllib.error, os

B = 'https://kasas1978.goatcounter.com/counter/'
APPS = [('Residencias','residencias'),('Portal','portal'),('TGCF','tgcf'),('Conciliación','conciliacion'),
        ('Desvinculación','desvinculacion'),('Compensación','compensacion'),('Baremo permanencia','baremo'),
        ('Calc. permanencia (físicas)','fisicas'),('Vacantes','vacantes'),('Cuadro médico Adeslas','sanidad'),('ISFAS.APP','isfas')]
RUTA = 'estadisticas/historial.json'

def cuenta(ruta):
    fin = (datetime.date.today() + datetime.timedelta(days=1)).isoformat()
    req = urllib.request.Request(B + ruta + '.json?start=2020-01-01&end=' + fin, headers={'User-Agent': 'estadisticas-bot'})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            j = json.load(r)
    except urllib.error.HTTPError as e:
        if e.code == 404:
            return 0
        raise
    return int(re.sub(r'\D', '', str(j.get('count', '0'))) or 0)

foto = {}
for nombre, k in APPS:
    foto[nombre] = [cuenta('%2F' + k), cuenta('instalacion-' + k)]
v, i = cuenta('%2F'), cuenta('instalacion')
if v or i:
    foto['Vacantes + Adeslas (antiguo)'] = [v, i]

if sum(x[0] for x in foto.values()) == 0:
    sys.exit('Todos los contadores a 0: no se guarda la foto.')

hist = {}
if os.path.exists(RUTA):
    hist = json.load(open(RUTA, encoding='utf-8'))
hoy = datetime.datetime.now(datetime.timezone.utc).strftime('%Y-%m-%d')
hist[hoy] = foto
for k in sorted(hist)[:-400]:
    del hist[k]
with open(RUTA, 'w', encoding='utf-8') as f:
    json.dump(hist, f, ensure_ascii=False, indent=1, sort_keys=True)
print('Foto', hoy, foto)
