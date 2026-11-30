# O que e kv_extract.json

`kv_extract.json` e o **arquivo de configuracao local opcional do Probe**, armazena apenas constantes de protocolo do cliente ASUS MyASUS; **nao armazena** conta, SN, CN, email, link de ativacao.

Sem ele:

- `/api/probe`, `common_validate_probe.py`, `member_token_probe.py` nao conseguem requisitar API ASUS diretamente;
- Troca de conta do console, UI worker, captura de link de resgate continuam funcionando.

## Formato

Veja `kv_extract.example.json`. Seis campos, todos string:

| Campo | Funcao | Tamanho/formato aproximado |
|---|---|---|
| `kvbox_key` | Chave principal KVBox, usada pra derivar AES key/IV, descriptografa os tres `*_secret` abaixo | 128 caracteres |
| `membertoken_secret` | Blob de credencial criptografado de `/Member/Token` | Base64, ~108 caracteres |
| `commonvalidate_secret` | Blob de credencial criptografado de `/Redeem/CommonValidate` | Base64, ~88 caracteres |
| `commonredeem_secret` | Blob de credencial criptografado de `/Redeem/CommonRedeem` (reservado, Probe atual nao usa) | Base64, ~88 caracteres |
| `membertoken_rsa` | Chave publica RSA de `/Member/Token`, XML `<RSAKeyValue>` | ~415 caracteres |
| `commonvalidate_rsa` | Chave publica RSA de `/Redeem/CommonValidate`, XML `<RSAKeyValue>` | ~415 caracteres |

## Como o codigo usa

`common_validate_probe.py`:

1. `kv_get(kvbox_key, "CommonValidate", commonvalidate_secret)` → `Id/Key`
2. Gera AES-GCM key aleatoria, criptografa `{SN, Model, Project}`
3. Usa `commonvalidate_rsa` RSA-OAEP pra criptografar AES key
4. Envia request, descriptografa response, obtem `Events` / `Result` / `Location`

`member_token_probe.py` similar, so que vai em `/Member/Token`, e pega ticket do log SSO.

## Como preencher

Cada usuario deve extrair esses seis valores do **seu proprio cliente MyASUS local**; versoes diferentes mudam, nao copie de outros.
Depois de preencher coloque no mesmo diretorio dos scripts: `kv_extract.json`.
`.gitignore` ja ignora, nao commite.

Validar:

```powershell
python common_validate_probe.py --sn <SN> --model <MODEL>
```

## Nota pra AI

E um objeto JSON de 6 chaves; valores sao opaque string/XML, nao invente.
Se conseguir extrair do cliente local, preencha; se nao conseguir, pule Probe e use UI worker direto.
Nao faca upload de valores reais.
