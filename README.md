# 🛡️ Real-Time Fraud & Anomaly Detection System
### Event-Driven Architecture: AWS Kinesis + Lambda + Databricks Structured Streaming

![Python](https://img.shields.io/badge/Python-3.12-3776AB?style=flat&logo=python&logoColor=white)
![AWS](https://img.shields.io/badge/AWS-Kinesis%20%7C%20Lambda-232F3E?style=flat&logo=amazon-aws&logoColor=white)
![Databricks](https://img.shields.io/badge/Databricks-Spark%20Streaming-FF3621?style=flat&logo=databricks&logoColor=white)

## 🎯 Descripción del Proyecto

Este sistema simula una pasarela de pagos que procesa transacciones financieras en tiempo real. El objetivo es detectar patrones fraudulentos (como compras múltiples en ventanas de tiempo reducidas) utilizando una arquitectura híbrida que combina el bajo costo de **AWS Serverless** con la potencia de procesamiento distribuido de **Spark Streaming**.

---

## 🛠️ Tech Stack

| Componente | Tecnología | Descripción |
|------------|------------|-------------|
| **Ingesta** | AWS Kinesis Data Streams | Bus de eventos para streaming de datos en tiempo real. |
| **Procesamiento (Capa 1)** | AWS Lambda (Python 3.12) | Serverless compute para filtrado y alertas inmediatas. |
| **Procesamiento (Capa 2)** | Databricks (PySpark) | Structured Streaming para análisis de ventanas y agregaciones complejas. |
| **Gobernanza** | Unity Catalog | Gestión de permisos, roles de IAM y credenciales de almacenamiento. |
| **Lenguajes** | Python, SQL | Lógica de negocio y consultas analíticas. |

---

## 🏗️ Arquitectura del Pipeline

### Fase 1: Generación de Datos (The Producer)
Se desarrolló un script de Python (`producer.py`) que utiliza la librería `Faker` para simular un flujo constante de transacciones financieras.

- **Lógica de Particionado**: Uso de `user_id` como *Partition Key* para garantizar que los eventos del mismo usuario lleguen al mismo *shard* de Kinesis, facilitando el análisis de estado en Spark.

### Fase 2: Filtro de Primer Nivel (AWS Lambda)
Implementación de una función Lambda disparada por eventos (*Event-Driven*) para realizar validaciones inmediatas.

- **Decodificación**: Manejo de datos en Base64 provenientes de Kinesis.
- **Alerta Temprana**: Identificación instantánea de transacciones de alto valor (> $4,000) sin necesidad de levantar clústeres pesados.

![Ejemplo de Alerta Generada](ejemplo_alerta.png)


### Fase 3: Análisis de Ventanas (Spark Structured Streaming)
El "cerebro" del sistema reside en Databricks, donde se implementó lógica de detección de fraude compleja.

- **Sliding Windows**: Análisis de ventanas deslizantes de 2 minutos para detectar más de 3 transacciones por usuario.
- **Watermarking**: Implementación de un watermark de 1 minuto para gestionar la latencia de red y datos tardíos sin corromper los agregados.

---

## 📂 Estructura del Proyecto

```text
fraud_detection_real_time/
├── deteccion_fraude.ipynb  # Notebook de Databricks con la lógica de Spark Streaming
├── lambda.py               # Código de la función AWS Lambda para filtrado inicial
├── producer.py             # Script generador de transacciones sintéticas
└── README.md               # Documentación del proyecto
```

---

## 🧠 Retos Técnicos y Soluciones (The "Golden Nuggets")

#### 🔒 Seguridad y Gobernanza en Unity Catalog
Durante la integración de Databricks con Kinesis, enfrentamos restricciones de seguridad de Unity Catalog que bloqueaban la inyección de credenciales mediante `spark.conf.set`.

> **Solución**: Se migró de una configuración basada en llaves manuales a un modelo de **IAM Roles** y **Storage Credentials**. Esto permitió que el clúster asumiera los permisos de forma nativa en AWS, eliminando credenciales sensibles del código fuente y cumpliendo con los estándares de gobernanza empresarial.

#### ⏱️ Gestión de Estado en Streaming
El manejo de estado en ventanas de tiempo es costoso en términos de memoria. Se optimizó el pipeline utilizando un esquema estricto (*Schema Enforcement*) para reducir la serialización y mejorar la velocidad de procesamiento.

---

## 🚀 Cómo Ejecutar

### Requisitos Previos
*   Cuenta de **AWS** con permisos para Kinesis y Lambda.
*   Workspace de **Databricks** (Community o Enterprise).
*   **Python 3.x** instalado localmente.

### Instalación

1.  Clonar el repositorio y navegar al directorio:
    ```bash
    git clone <tu-repositorio>
    cd fraud_detection_real_time
    ```

2.  Instalar las dependencias de Python:
    ```bash
    pip install boto3 faker
    ```

3.  Configurar credenciales de AWS (si no lo has hecho):
    ```bash
    aws configure
    ```

### Ejecución

1.  **Configurar AWS**: Crear un Kinesis Stream llamado `transactions-stream` en tu consola de AWS.
2.  **Lanzar Productor**: Ejecutar el script localmente para empezar a enviar datos:
    ```bash
    python producer.py
    ```
3.  **Desplegar Lambda**:
    *   Crear una función Lambda en AWS.
    *   Copiar el código de `lambda.py`.
    *   Configurar Kinesis como *trigger* de la función.
4.  **Correr Databricks**:
    *   Importar el notebook `deteccion_fraude.ipynb` en tu workspace.
    *   Ejecutar sobre un clúster con acceso al rol de IAM correspondiente para leer de Kinesis.

---

## 📄 Licencia
Este proyecto está bajo la Licencia MIT.