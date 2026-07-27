# Agente de atención al cliente con IA


![Pantalla principal del agente](AgentePantallaPrincipal.jpg)
Agente conversacional desarrollado en **Python** y desplegado en una instancia de **Oracle Cloud Infrastructure (OCI)** con **Linux**.

La aplicación utiliza documentos PDF como fuente de conocimiento. La interfaz fue construida con **Streamlit**, las respuestas se generan mediante **Groq** y la lectura de los PDF se realiza con **pypdf**.

## Tecnologías utilizadas

- Oracle Cloud Infrastructure (OCI)
- Linux
- Python
- Streamlit
- Groq
- pypdf

## Flujo general

```text
Usuario
   ↓
Interfaz Streamlit
   ↓
Consulta del usuario
   ↓
Búsqueda de información en los PDF
   ↓
Groq genera una respuesta usando el contexto recuperado
```

# Instalación y ejecución

## 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd TU_REPOSITORIO
```

Ejemplo:

```bash
cd ~/AgentBimBamBuy
```

Comprueba los archivos:

```bash
ls -la
```

Deberías encontrar archivos similares a:

```text
App.py
requirements.txt
README.md
documentos/
```

> En Linux, `App.py` y `app.py` son nombres diferentes. Usa exactamente el nombre real del archivo.

## 2. Instalar los requisitos del sistema

### Oracle Linux, Rocky Linux o RHEL

```bash
sudo dnf install -y git python3 python3-pip
```

### Ubuntu o Debian

```bash
sudo apt update
sudo apt install -y git python3 python3-pip python3-venv
```

Verifica las versiones:

```bash
git --version
python3 --version
python3 -m pip --version
```

## 3. Crear el entorno virtual

```bash
python3 -m venv .venv
```

Actívalo:

```bash
source .venv/bin/activate
```

La terminal debería mostrar algo parecido a:

```text
(.venv) opc@instancia:~/AgentBimBamBuy$
```

## 4. Instalar las dependencias

Actualiza `pip`:

```bash
python -m pip install --upgrade pip
```

Instala las dependencias definidas en `requirements.txt`:

```bash
python -m pip install -r requirements.txt
```

Las dependencias principales del proyecto son:

```text
streamlit
groq
pypdf
```

Puedes validarlas con:

```bash
python -m pip show streamlit groq pypdf
```

## 5. Configurar la API Key de Groq

La aplicación utiliza la variable de entorno:

```text
GROQ_API_KEY
```

Créala para la sesión actual:

```bash
export GROQ_API_KEY='TU_CLAVE_REAL_DE_GROQ'
```

Valida que exista sin mostrar su contenido:

```bash
if [ -n "$GROQ_API_KEY" ]; then
    echo "GROQ_API_KEY configurada correctamente"
else
    echo "GROQ_API_KEY no está configurada"
fi
```

También puedes validarla desde Python:

```bash
python -c "import os; print('Clave configurada:', bool(os.getenv('GROQ_API_KEY')))"
```

### Hacer permanente la variable

```bash
echo "export GROQ_API_KEY='TU_CLAVE_REAL_DE_GROQ'" >> ~/.bashrc
source ~/.bashrc
```

> No publiques la clave en GitHub ni la escribas directamente en el código.

## 6. Configurar el firewall de Linux

La aplicación utiliza el puerto TCP `8501`.

En Oracle Linux con `firewalld`:

```bash
sudo firewall-cmd --permanent --add-port=8501/tcp
sudo firewall-cmd --reload
```

Comprueba la configuración:

```bash
sudo firewall-cmd --list-ports
```

Debe aparecer:

```text
8501/tcp
```

## 7. Permitir el puerto en OCI

También debes permitir el puerto en la red de OCI.

En la consola de OCI:

1. Abre la instancia.
2. Entra a la VCN asociada.
3. Abre la subred de la instancia.
4. Entra a la **Security List** o al **Network Security Group**.
5. Agrega una regla de entrada.

Configuración recomendada:

```text
Source CIDR: TU_IP_PUBLICA/32
IP Protocol: TCP
Destination Port Range: 8501
```

Para pruebas puedes usar `0.0.0.0/0`, pero eso expone el puerto a internet. Es más seguro limitarlo a tu IP pública.

## 8. Ejecutar la aplicación en primer plano

Primero valida que inicie correctamente:

```bash
python -m streamlit run App.py \
  --server.address 0.0.0.0 \
  --server.port 8501
```

Para detenerla:

```text
Ctrl + C
```

## 9. Ejecutar la aplicación en segundo plano

Para mantenerla activa aunque cierres la terminal SSH:

```bash
nohup .venv/bin/python -m streamlit run App.py \
  --server.address 0.0.0.0 \
  --server.port 8501 \
  > streamlit.log 2>&1 &
```

Espera unos segundos:

```bash
sleep 3
```

Revisa el log:

```bash
tail -n 50 streamlit.log
```

Para verlo en tiempo real:

```bash
tail -f streamlit.log
```

## 10. Verificar que la aplicación está ejecutándose

```bash
pgrep -af "streamlit run"
```

Comprueba el puerto:

```bash
sudo ss -ltnp | grep 8501
```

Deberías ver algo similar a:

```text
LISTEN 0 128 0.0.0.0:8501
```

## 11. Abrir la aplicación

Desde el navegador utiliza la IP pública de la instancia:

```text
http://IP_PUBLICA_DE_LA_INSTANCIA:8501
```

Ejemplo:

```text
http://150.230.20.30:8501
```

La IP privada, por ejemplo `10.0.0.70`, normalmente solo funciona dentro de la red privada de OCI.

# Preguntas de ejemplo

1. **Dime las políticas de devolución.**
2. **¿Qué hago si mi pago fue rechazado?**
3. **¿Cuál es la garantía que aplica?**

La respuesta dependerá de que esa información exista dentro de los PDF cargados en el proyecto.

# Detener la aplicación

```bash
pkill -f "streamlit run App.py"
```

Verifica que ya no esté activa:

```bash
pgrep -af "streamlit run"
```

# Reiniciar la aplicación

```bash
cd ~/AgentBimBamBuy

pkill -f "streamlit run App.py"

source .venv/bin/activate

nohup .venv/bin/python -m streamlit run App.py \
  --server.address 0.0.0.0 \
  --server.port 8501 \
  > streamlit.log 2>&1 &

sleep 3

tail -n 50 streamlit.log
```

# Actualizar el proyecto desde GitHub

```bash
cd ~/AgentBimBamBuy
git pull origin main
source .venv/bin/activate
python -m pip install -r requirements.txt
```

Reinicia la aplicación:

```bash
pkill -f "streamlit run App.py"

nohup .venv/bin/python -m streamlit run App.py \
  --server.address 0.0.0.0 \
  --server.port 8501 \
  > streamlit.log 2>&1 &
```

# Solución de problemas

## Streamlit no está instalado

```text
No module named streamlit
```

Solución:

```bash
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## pypdf no está instalado

```text
No module named pypdf
```

Solución:

```bash
source .venv/bin/activate
python -m pip install pypdf
```

## La clave de Groq no existe

```bash
python -c "import os; print(bool(os.getenv('GROQ_API_KEY')))"
```

Configúrala:

```bash
export GROQ_API_KEY='TU_CLAVE_REAL_DE_GROQ'
```

## No se puede abrir la aplicación

Comprueba:

```bash
pgrep -af "streamlit run"
sudo ss -ltnp | grep 8501
sudo firewall-cmd --list-ports
```

También valida la regla de entrada TCP `8501` en la Security List o NSG de OCI.

## Revisar errores

```bash
tail -n 100 streamlit.log
```

# Seguridad

- No publiques `GROQ_API_KEY`.
- No agregues claves directamente al código.
- Limita el puerto `8501` a tu IP pública.
- No publiques PDF privados o confidenciales.
- Mantén `.venv`, logs y archivos sensibles fuera del repositorio.

Ejemplo de `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc
*.log
.env
documentos/*.pdf
```

# Despliegue

Este agente fue desplegado en una instancia de **Oracle Cloud Infrastructure**, utilizando:

- Una máquina virtual de OCI.
- Sistema operativo Linux.
- Python y un entorno virtual.
- Streamlit como servidor web.
- Groq para generar las respuestas.
- pypdf para leer los documentos PDF.
- Puerto TCP `8501` para acceder a la interfaz.
- `nohup` para mantener la aplicación activa después de cerrar la sesión SSH.
