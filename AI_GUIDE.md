# Guia do Operador AI

Voce esta operando um Redeem Console **local**: `http://127.0.0.1:8765`.

Objetivo: dado `SN / modelo / CN`, determinar se e Plus ou Pro, acionar worker de resgate ASUS, obter link de ativacao Google e retornar ao usuario.

**Nunca** abra, clique, ative, assine ou compartilhe esse link; apenas capture e retorne.

## Pre-requisitos

- MyASUS rodando e logado.
- Daemon de injecao e console rodando.
- Se for usar Probe, `kv_extract.json` deve existir (chave do App ASUS, nao incluida neste repo, nao publique); formato em `kv_extract.example.json`, docs em `KV_EXTRACT.md`.

## Fluxo padrao

### 1) Consultar tipo de cupom (somente leitura)

```http
POST /api/probe
Content-Type: application/json

{"sn":"<SN>","model":"<MODEL>"}
```

Retorno:

```json
{"ok":true,"event_keys":["Gemini_AI_Pro"],"result":"1","location":"US","redeem_state":1}
```

- `Gemini_AI_Pro` = Pro
- `Google_AI_Plus` = Plus
- `redeem_state`: `1` = resgatavel; `2` = ja resgatado; `4` = erro/interrompido (pode retry); outros valores = bloqueado/erro.

### 2) Trocar alvo de injecao

```http
POST /api/switch
Content-Type: application/json

{"sn":"<SN>","model":"<MODEL>","cn":"<CN>"}
```

Aguarde `config` em `/api/status` mudar pro valor alvo, e observe `GET /api/logs?name=daemon` mostrar novo `engine started`.

### 3) Confirmar pagina de cupom

No MyASUS confirme que Member exclusive coupons mostra o cupom alvo.

Se mostrar "There are no events or coupons available":

- App pode ter criado novo `UserCenterPluginModel` com SN vazio;
- Rode `watch_all_models.py --pid <PID> --sn <SN> --model <MODEL>` ou reinicie engine e rescanneie;
- Confirme que pagina de cupom mostra alvo antes de continuar.

### 4) Iniciar worker de resgate

```http
POST /api/redeem/start
Content-Type: application/json

{"interval":0.3,"attempts":0,"submitDelay":1.0}
```

### 5) Polling de progresso

```http
GET /api/status
GET /api/logs?name=redeem&tail=50
```

Sinais de sucesso (qualquer um):

- `redeem_loop.log` contem `SUCCESS detected`;
- `redeem_loop.log` contem `ACTIVATION_LINK=https://...`;
- `GET /api/status` retorna `last_link` nao vazio.

Apos sucesso retorne `ACTIVATION_LINK` como esta pro usuario. Nao abra, nao copie pro browser, nao clique Subscribe.

### 6) Tratamento de falha

Se aparecer continuamente:

- `Redemption failed`
- `We're experiencing an issue on the backend`
- HTTP 429 / `Rate limit exceeded`

Entao:

```http
POST /api/redeem/stop
```

Retry depois; nao spam sem intervalo.

## Seguranca

- Console so escuta `127.0.0.1`, sem autenticacao; nao exponha pra rede local.
- Nao registre/transmita SN, CN, conta ASUS, link de ativacao, `kv_extract.json`, logs.
- Qualquer login Google, cartao, Subscribe deve ser confirmado pelo proprio usuario.
