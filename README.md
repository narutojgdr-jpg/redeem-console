# Redeem Console

Console local Windows: consulta tipo de cupom do dispositivo, troca SN/modelo injetado, executa worker de resgate, e captura link de ativacao Google apos sucesso.

> **Apenas para pesquisa/estudo local.** Spoofing de SN e automacao de cupons podem violar termos da ASUS/Google e leis locais.
> Use apenas em dispositivos **que voce possui**, respeitando os termos aplicaveis; nao publique ou compartilhe SN, CN, contas, links de ativacao, logs ou chaves.
> Este projeto nao tem qualquer afiliacao com ASUS/Google.

## Uso

Este projeto serve para, em **dispositivos que voce possui**, usar o `SN / modelo / CN` do dispositivo para consultar tipo de cupom e capturar link de ativacao no fluxo oficial de resgate; nao ativa assinatura automaticamente.

Nao use para impersonar dispositivos de terceiros, farm de cupons, burlar termos de servico ou qualquer uso ilegal.

## Componentes

| Arquivo | Funcao |
|---|---|
| `myasus_dashboard.py` | Console local (`127.0.0.1:8765`): status, Probe, troca de conta, iniciar/pausar resgate, logs, links recentes |
| `myasus_daemon.py` | Daemon de injecao: instancia unica, auto-start, monitora/reinicia engine de injecao |
| `auto_inject.py` | Engine de injecao: localiza `UserCenterPluginModel`, escreve `CurrentDeviceSN/Model` |
| `redeem_loop.ps1` | Worker de automacao UI: clica Redeem, preenche CN, submete; apos sucesso captura clipboard, salva link, para |
| `common_validate_probe.py` | Probe opcional: requisita `CommonValidate` direto, retorna Plus/Pro |
| `watch_all_models.py` | Watcher multi-instancia opcional: mantem todas instancias quando App cria novo `UserCenterPluginModel` |
| `KV_EXTRACT.md` / `kv_extract.example.json` | Documentacao e template do Probe opcional; `kv_extract.json` real nao vai pro repo |

## Ambiente

- Windows 10/11, MyASUS 4.0.82.0 (outras versoes podem ter layout de memoria/IDs de controle diferentes).
- Python 3.11, Windows PowerShell.
- Deve rodar na mesma sessao de login do MyASUS; nao e servico Windows.
- Console so escuta `127.0.0.1`, nao exponha pra rede local/publica.

## Instalacao

```powershell
python -m pip install -r requirements.txt

# Opcional: instalar auto-start e iniciar daemon de injecao
python myasus_daemon.py install

# Iniciar console
python myasus_dashboard.py --port 8765
```

Abra `http://127.0.0.1:8765`.

## Configuracao Probe (opcional)

`common_validate_probe.py` / `member_token_probe.py` precisam de `kv_extract.json`. O repo so fornece template sanitizado `kv_extract.example.json` e documentacao `KV_EXTRACT.md`; valores reais devem ser extraidos do seu proprio cliente MyASUS local, nao podem ser commitados.

Sem `kv_extract.json`, `/api/probe` falha, mas troca de conta, UI worker e captura de link continuam funcionando.

## Fluxo de trabalho

1. **Probe (opcional)**: Digite `SN + modelo`, clique "Consultar tipo de cupom".
   - `Gemini_AI_Pro` → Pro;
   - `Google_AI_Plus` → Plus;
   - `RedeemState=1` resgatavel; `2` ja resgatado; `4` erro/interrompido (pode retry); outros valores = bloqueado/erro.
2. **Trocar alvo**: Digite `SN + modelo + CN`, clique "Trocar alvo".
3. **Confirmar pagina de cupom**: MyASUS Member Center → Member exclusive coupons, confirme que mostra o cupom alvo.
4. **Iniciar resgate**: Configure intervalo, tentativas (0=infinito), delay antes de submit, clique "Iniciar resgate".
5. **Aguardar sucesso**: worker detecta `Redemption successful` e para automaticamente, e:
   - Escreve `ACTIVATION_LINK=...` em `redeem_loop.log`;
   - Salva `activation_link_<SN>.txt`;
   - Pagina "Links de ativacao recentes" mostra e permite copiar.
6. **Nao ativar automaticamente**: link so e capturado; login Google, cartao, Subscribe ficam por conta do usuario.

## API

| Metodo | Caminho | Descricao |
|---|---|---|
| GET | `/api/status` | Daemon/engine/App/worker/config/stats/links recentes |
| GET | `/api/logs?name=redeem&tail=100` | Logs (`redeem` / `daemon` / `dashboard`) |
| POST | `/api/probe` | `{sn, model}` → tipo cupom + `redeem_state` |
| POST | `/api/switch` | `{sn, model, cn}` → troca alvo de injecao |
| POST | `/api/redeem/start` | `{interval, attempts, submitDelay}` → inicia worker |
| POST | `/api/redeem/stop` | Pausa worker |
| POST | `/api/daemon/start` / `/api/daemon/stop` | Inicia/para daemon |
| POST | `/api/logs/clear` | Limpa `redeem_loop.log` |

## O que nao esta incluido

- `kv_extract.json`: KVBox/RSA/ApiSecret do App ASUS, usado pelo Probe; **nao incluido neste repo**. Formato em `kv_extract.example.json`, docs em `KV_EXTRACT.md`; sem ele `/api/probe` falha, resto do console funciona.
- `daemon_config.json`, logs, `activation_link_*.txt`, `appsettings*`, `member_token*`, tabelas de dispositivos pessoais/SN/CN/links.

## Limitacoes conhecidas

- MyASUS pode criar novo `UserCenterPluginModel` ao entrar no User Center (`CurrentDeviceSN` vazio); engine de injecao so monitora uma instancia, pagina de cupom pode mostrar "no events". Rode `watch_all_models.py` ou reinicie engine e rescanneie.
- Automacao UI depende de nomes de controles/AutomationId; pode quebrar apos update do MyASUS.
- `Member/Token` pode ter rate limit por conta/endpoint (429); nao spam sem intervalo, pause e retry se necessario.
- Probe depende de interfaces/chaves internas do App ASUS, pode quebrar com versoes diferentes.

## Links

- [LINUX DO](https://linux.do/): comunidade aberta de desenvolvedores, projeto publicado e discutido aqui.
