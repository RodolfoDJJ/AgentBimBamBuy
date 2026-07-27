# Agente de atención al cliente con IA
Agente conversacional desarrollado en **Python** y desplegado en una instancia de **Oracle Cloud Infrastructure (OCI)** con **Linux**.


![Pantalla principal del agente](AgentePantallaPrincipal.jpg)



La aplicación utiliza documentos PDF como fuente de conocimiento. La interfaz fue construida con **Streamlit**, las respuestas se generan mediante **Groq** y la lectura de los PDF se realiza con **pypdf**.

## Tecnologías utilizadas

- Oracle Cloud Infrastructure (OCI)
- Linux
- Python
- Streamlit
- Groq
- pypdf

## Flujo general


# Instalación y ejecución

## 1. Clonar el repositorio

```bash
git clone https://github.com/TU_USUARIO/TU_REPOSITORIO.git
cd cd ~/AgentBimBamBuy
```


## 2. Instalar los requisitos del sistema

### Oracle Linux

```bash
sudo dnf install -y git python3 python3-pip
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

## 5. Configurar la API Key de Groq

La aplicación utiliza la variable de entorno:

```text
GROQ_API_KEY
```

Créala para la sesión actual:

```bash
export GROQ_API_KEY='TU_CLAVE_REAL_DE_GROQ'
```

## 6. Configurar el firewall de Linux

```bash
sudo firewall-cmd --permanent --add-port=8501/tcp
sudo firewall-cmd --reload
```

## 7. Ejecutar la aplicación en segundo plano

Para mantenerla activa aunque cierres la terminal SSH:

```bash
nohup .venv/bin/python -m streamlit run App.py \
  --server.address 0.0.0.0 \
  --server.port 8501 \
  > streamlit.log 2>&1 &
```
## 8. Abrir la aplicación

Desde el navegador utiliza la IP pública de la instancia:

```text
http://129.146.64.251:8501/
```

# Preguntas de ejemplo

1. **Dime las políticas de devolución.**
2. **¿Qué hago si mi pago fue rechazado?**
3. **¿Cuál es la garantía que aplica?**

![Pantalla principal del agente](Garantia.jpg)
---

![Pantalla principal del agente](Pagos.jpg) 
---

![Pantalla principal del agente](Politicas.jpg) 
---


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
