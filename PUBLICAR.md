# Publicar o site do SPACE

O site já traz o APK em `downloads/Space.apk` (versão 1.8.1, cerca de 1,4 MB), por isso site e app saem juntos.

## 1. Hospedar no GitHub Pages (grátis)
1. No GitHub, crie um repositório público chamado `Space`.
2. Envie para lá o conteúdo desta pasta (index.html, img, downloads, robots.txt, etc.).
3. Settings > Pages > Source: `main` / root. O site fica em `https://drgstudio.github.io/Space/`.
   (O ficheiro `.nojekyll` já está incluído. É preciso para o Pages servir tudo como está.)

## 2. Se o endereço for diferente
O site foi preparado para `https://drgstudio.github.io/Space/`. Se usar outro nome ou domínio:
`python3 definir_dominio.py https://OUTRO-ENDEREÇO`
Isto troca o endereço no canonical, sitemap, robots e dados estruturados.

## 3. Aparecer no Google
1. Abra https://search.google.com/search-console e adicione o site (propriedade "Prefixo do URL").
2. Verifique a propriedade (ficheiro HTML ou meta tag).
3. Em "Sitemaps", envie `sitemap.xml`.
4. Em "Inspeção de URL", cole o endereço do site e clique em "Solicitar indexação".
A indexação leva de alguns dias a semanas. O nome "Space" é muito comum; pesquisar "SPACE DRG STUDIO"
ou "SPACE bloqueador de anúncios Android" encontra o site mais depressa. Partilhar o link
(WhatsApp, redes sociais) também ajuda.

## 4. Nova versão do app
1. Aumente `versionCode` e `versionName` em `app/build.gradle.kts` e gere o APK assinado com a MESMA keystore.
2. Substitua `downloads/Space.apk`.
3. No fim do `index.html` (bloco CONFIG) e no `version.json`, atualize versão, data e tamanho.
A assinatura (fingerprint) não muda enquanto usar a mesma keystore. Nunca perca nem publique a keystore.

## Nota sobre instalação
O APK fora da Play Store mostra o aviso de "fonte desconhecida" e o Google Play Protect pode pedir
confirmação. O site explica o passo a passo e publica a assinatura para o utilizador confirmar o original.
