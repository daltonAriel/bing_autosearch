# python_autoSearch 🔎 (Brave)

**Automates Bing searches using Brave and Selenium.**

---

## 🇬🇧 English

### Short description
Automates Bing searches in the Brave browser using Selenium. The script simulates human-like behavior (typing with random pauses and corrections, and scrolling) using search terms listed in `search_terms.py`.

### Features ✅
- Opens Brave with a user profile and runs searches on Bing.
- Simulates human typing (random delays, occasional backspaces).
- Scrolls randomly after each search.
- Reads search terms from `search_terms.py`.
- Specially configured to run with Brave (paths and profile set in `driver_setup.py`).

### Requirements 🔧
- Windows (tested on Windows 10/11)
- Python 3.8+
- Brave browser installed
- Python packages: `selenium`, `webdriver-manager`

Quick install:
```bash
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
Or install directly:
```bash
pip install selenium webdriver-manager
```

### Configuration ⚙️
- Confirm or update `BRAVE_PATH` in `driver_setup.py` if Brave is installed in a different location:
```py
BRAVE_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
```
- Optionally adjust `USER_PROFILE_DIR` to point to a dedicated Brave profile to avoid altering your main profile.
- **Add your search terms in `search_terms.py`:** open the file and modify the `SEARCH_TERMS` list, adding each term as a string inside the list. Example:
```py
SEARCH_TERMS = [
    "ideas de emprendimiento digital",
    "como automatizar tareas repetitivas",
    "mejores plataformas de aprendizaje online",
]
```
Make sure each item is a string (in quotes) and separated by commas.

### Usage 🚀
Run:
```bash
python main.py
```
Behavior:
- The script will close previous Brave instances, launch Brave, and perform searches from `search_terms.py`, simulating natural typing and scrolling.

> ⚠️ Note: Use a separate Brave profile for testing to avoid modifying your primary browsing session.

### Troubleshooting 🐞
- If the browser doesn't start: check `BRAVE_PATH` and ensure Brave is installed.
- Update `webdriver-manager` if WebDriver errors occur:
```bash
pip install --upgrade webdriver-manager
```
- The script tries a ChromeDriver fallback if Brave WebDriver fails.

### Ethical considerations 🛡️
- Automating actions on third-party services may violate their terms of use. Use responsibly and for testing or educational purposes only.

### Contributing 🤝
- Pull requests welcome. Suggested improvements: add better error handling, headless mode, or more realistic human behaviour.

### License 📄
See `licence.txt` for license terms.

---

## 🇪🇸 Español

### Descripción breve
Automatiza búsquedas en Bing usando Brave y Selenium. El script simula comportamiento humano (tipeo con pausas aleatorias y correcciones, y scroll) usando los términos definidos en `search_terms.py`.

### Características ✅
- Abre Brave con un perfil de usuario y realiza búsquedas en Bing.
- Simula tipeo humano (pausas aleatorias y backspaces).
- Realiza scroll aleatorio después de cada búsqueda.
- Lee los términos desde `search_terms.py`.
- Especializado para Brave (ruta y perfil en `driver_setup.py`).

### Requisitos 🔧
- Windows (probado en Windows 10/11)
- Python 3.8+
- Brave instalado
- Paquetes Python: `selenium`, `webdriver-manager`

Instalación rápida:
```bash
python -m venv venv
venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
O instalar paquetes directamente:
```bash
pip install selenium webdriver-manager
```

### Configuración ⚙️
- Revisa y ajusta `BRAVE_PATH` en `driver_setup.py` si Brave está en otra ruta:
```py
BRAVE_PATH = r"C:\Program Files\BraveSoftware\Brave-Browser\Application\brave.exe"
```
- Puedes usar un `USER_PROFILE_DIR` separado para evitar afectar tu sesión principal.
- **Agrega los términos de búsqueda en `search_terms.py`:** abre el archivo y edita la lista `SEARCH_TERMS`, colocando cada término como una cadena dentro de la lista. Ejemplo:
```py
SEARCH_TERMS = [
    "ideas de emprendimiento digital",
    "como automatizar tareas repetitivas",
    "mejores plataformas de aprendizaje online",
]
```
Asegúrate de que cada elemento sea una cadena entre comillas y esté separado por comas.

### Uso 🚀
Ejecuta:
```bash
python main.py
```
Comportamiento:
- El script cerrará instancias previas de Brave, lanzará Brave y ejecutará las búsquedas desde `search_terms.py`, simulando tipeo y scroll.

> ⚠️ Nota: Se recomienda usar un perfil de Brave separado para pruebas y no usar el perfil principal.

### Solución de problemas 🐞
- Si el navegador no inicia: verifica la ruta `BRAVE_PATH` y que Brave esté instalado.
- Actualiza `webdriver-manager` si hay errores de WebDriver:
```bash
pip install --upgrade webdriver-manager
```
- El script intenta usar ChromeDriver como fallback si falla el controlador específico de Brave.

### Consideraciones éticas 🛡️
- Automatizar acciones en servicios externos puede violar sus términos de uso. Usa el proyecto de forma responsable y solo con fines educativos o de prueba.

### Contribuciones 🤝
- Pull requests bienvenidos. Ideas: mejorar manejo de errores, añadir modo headless o hacer la simulación de comportamiento humano más realista.

### Licencia 📄
Consulta `licence.txt` para los términos de la licencia.