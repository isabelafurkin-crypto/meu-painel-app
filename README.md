# Meu Painel (app Android)

Versão Android do painel pessoal: tarefas, Meu dia (linha do tempo), agenda, rotinas, hábitos, metas, projetos e alimentação.

## Baixar e instalar
Abra **Releases** › versão mais recente › toque em `MeuPainel.apk` no celular. Na primeira vez, o Android pede para permitir a instalação de apps desta fonte.

## Como funciona
- `src/index.html`: o painel (o mesmo da versão web, com recursos extras quando roda como app).
- `build-www.mjs`: gera `www/` com fontes e bibliotecas locais, para o app funcionar offline.
- `android/`: projeto Android (Capacitor 8). Plugins: avisos (`@capacitor/local-notifications`), armazenamento (`@capacitor/preferences`) e Health Connect (`capacitor-health`).
- A cada envio para `main`, o GitHub Actions compila o APK e publica uma nova versão em Releases.

A chave de assinatura `android/app/meupainel-debug.keystore` é uma chave de depuração fixa, usada só para que cada nova versão instale por cima da anterior sem perder dados.
