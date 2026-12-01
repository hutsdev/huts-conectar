# Página intermediária do retorno do Google (plano C)

Publicada no GitHub Pages em `https://conectar.huts.com.br/google/`.

**Por quê:** o ModSecurity da hospedagem barra (406) qualquer parâmetro de URL que comece
com `https://`, e o Google sempre devolve `iss=https://accounts.google.com` no retorno do
OAuth. Esta página recebe o retorno, repassa só `state`, `code` e `error` para
`https://atende.huts.com.br/google/retorno` (destino fixo) e descarta o resto.

**Segurança:** o `code` sozinho não serve (a troca exige a chave secreta, que fica só no
servidor) e é de uso único; o `state` continua conferido pelo sistema. A página não guarda
nada e não carrega nada de fora (CSP).

**Configuração:**
- DNS: `conectar.huts.com.br` CNAME → `<conta>.github.io`
- Google Cloud → Clientes → URI de redirecionamento: `https://conectar.huts.com.br/google/`
- `.env` do servidor: `GOOGLE_OAUTH_REDIRECT_URI=https://conectar.huts.com.br/google/`

**Para desfazer** (hospedagem sem esse bloqueio): apagar `GOOGLE_OAUTH_REDIRECT_URI` do
`.env` e rodar `php artisan config:cache`. O retorno volta direto para `/google/retorno`.

Ao mudar o script em `google/index.html`, atualize o hash `sha256-...` da CSP
(`python conectar/csp_hash.py`).
