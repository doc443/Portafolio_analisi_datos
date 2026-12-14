from selenium import webdriver
import time
import pathlib

ruta_actual = pathlib.Path(__file__).parent.resolve()
ruta_descargas = pathlib.Path.home().joinpath("Downloads")
ruta_base_datos = ruta_actual / "Base de datos"
ruta_base_datos.mkdir(exist_ok=True)
cligas = ruta_base_datos / "Ligas"
cligas.mkdir(exist_ok=True)
cexternas = ruta_base_datos / "Ligas externas"
cexternas.mkdir(exist_ok=True)

print(ruta_actual)
print(ruta_descargas)
driver = webdriver.Chrome()
liga=93
anos_ligas=27
i=1
while liga != anos_ligas:
    if liga ==99:
        anos = f"https://football-data.co.uk/mmz4281/{liga}00/data.zip"
    elif liga ==100:
        liga=00
        anos = f"https://football-data.co.uk/mmz4281/0{liga}{liga+1}/data.zip"
    elif liga >=1 and liga <=8:
        anos = f"https://football-data.co.uk/mmz4281/0{liga}0{liga+1}/data.zip"
    elif liga ==9:
        anos = f"https://football-data.co.uk/mmz4281/0{liga}{liga+1}/data.zip"
    else:
        anos = f"https://football-data.co.uk/mmz4281/{liga}{liga+1}/data.zip"

#    print(liga)
#    print(anos)
    driver.get(anos)
    time.sleep(5)
    archivos = [f for f in ruta_descargas.iterdir() if f.is_file() and f.suffix in ['.zip']]
    ultimo_descargado = max(archivos, key=lambda f: f.stat().st_mtime)
    nuevo_nombre = ultimo_descargado.with_stem(f"datos_{i}")
    ultimo_descargado.rename(cligas / nuevo_nombre.name)

    liga += 1
    i += 1
ligas_extra = ['ARG', 'AUT', 'BRA', 'CHN', 'DNK', 'FIN', 'IRL', 'JPN', 'MEX', 'NOR', 'POL', 'ROU', 'RUS', 'SWE', 'SWZ', 'USA']

for pais in ligas_extra:
    paises = f"https://football-data.co.uk//new//{pais}.csv"
    driver.get(paises)
    time.sleep(5)
    archivos = [f for f in ruta_descargas.iterdir() if f.is_file() and f.suffix in ['.csv']]
    ultimo_descargado = max(archivos, key=lambda f: f.stat().st_mtime)
    ultimo_descargado.rename(cexternas / ultimo_descargado.name)