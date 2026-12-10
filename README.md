# QR Code Reader Stack

Microserviço local para ler QR Codes de imagens usando FastAPI e OpenCV.

## Subir no Portainer

Crie uma Stack usando este repositório Git:

```
https://github.com/leonardomnds/qr-code-reader-stack.git
```

O Portainer fará o build da imagem a partir do Dockerfile.

A rede externa `external_proxy` precisa existir no Docker host:

```bash
docker network create external_proxy
```

Se ela já existir, não execute o comando novamente.

## Endpoint

Health check:

```
GET http://qr-reader:8000/health
```

Leitura:

```
POST http://qr-reader:8000/read
```

Envie a imagem como multipart/form-data no campo `file`.

## Configuração no n8n

No node HTTP Request:

- Método: `POST`
- URL: `http://qr-reader:8000/read`
- Body: `Form-Data`
- Campo: `file`
- Tipo: `n8n Binary File`
- Input Data Field Name: `imagem`

Resposta esperada:

```json
{
  "success": true,
  "data": "conteúdo do QR Code"
}
```
