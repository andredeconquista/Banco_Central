# Phantasy Luiz 2 - Banco Central

RPG de estudo para o concurso do Banco Central (Auditor, Perfil 3). **Jogo protegido por senha.**

- **Jogar:** https://andredeconquista.github.io/Banco_Central/ (depois que o GitHub Pages for ativado).
- O progresso fica no próprio navegador. Para levar a outro aparelho, use **Liri > Levar meu progresso**.

| Arquivo | Conteúdo |
|---|---|
| `index.html` | jogo criptografado (AES-256-GCM); só abre com a senha |
| `fonte.tar.gz.enc` | código e testes, criptografados com a mesma senha |
| `trancar.py` | gera o `index.html` protegido a partir do jogo aberto |

Para abrir o código (o comando pede a senha):

```
openssl enc -d -aes-256-cbc -pbkdf2 -iter 1000000 -in fonte.tar.gz.enc | tar xz
```

Depois de mudar o jogo, monte-o e proteja de novo antes de enviar. Nunca envie as pastas `src/` e `testes/` nem o jogo aberto.

Este projeto não tem vínculo com o Banco Central nem com a FGV.
