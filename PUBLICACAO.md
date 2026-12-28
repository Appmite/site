# Transição dos endereços públicos

Inventário da FT-035 para [Appmite #4](https://github.com/Appmite/Appmite/issues/4). O site mantém a relação editorial entre endereços. O produtor, o portal e o canal continuam responsáveis pelo aceite das respectivas saídas. Esta revisão não alterou DNS, GitHub Pages ou branches de publicação.

| Repositório | Configuração observada no GitHub | Destino solicitado e verificação pontual |
|---|---|---|
| site | Pages ativo, workflow, referência main na raiz, domínio appmite.jcem.pro, HTTPS obrigatório. A raiz HTTPS respondeu 404. | appmiteui.jcem.pro também respondeu 404. |
| docs_site | Pages ativo, workflow, referência main na raiz, domínio docs.appmite.jcem.pro, HTTPS obrigatório desativado. A raiz HTTPS respondeu 404. | docs.appmiteui.jcem.pro não resolveu no cliente da verificação. |
| cdn | Pages desativado. | cdn.appmiteui.jcem.pro não completou a negociação TLS no cliente. O resultado não permite afirmar disponibilidade, causa ou estado de um artefato individual. |
| Appmite | Pages desativado. A branch dev contém CNAME legado com calc.jcem.pro. | Preservar como evidência histórica da origem. Não transferir o endereço antigo para o site institucional. |

## Procedimento e alcance

Consultar no GitHub o repositório, a configuração Pages quando ativa e o inventário de workflows. Os três canais tinham zero workflows cadastrados na consulta. O campo de estado de Pages era nulo nos dois configurados. Consultar CNAME e enviar HEAD por HTTPS à raiz sem ignorar erros de certificado nem seguir destinos. Os dois domínios configurados apresentaram CNAME para jeancarloem.github.io. A presença desse valor não permite inferir titularidade ou promover uma troca de DNS.

Configuração, capacidade de publicar e conteúdo disponível são provas distintas. No modo de [publicação por fluxo personalizado](https://docs.github.com/en/pages/configuring-a-custom-domain-for-your-github-pages-site/troubleshooting-custom-domains-and-github-pages), o GitHub ignora o arquivo CNAME da árvore. Mover esse arquivo não efetuaria a migração. O [método de publicação](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site) precisa coincidir com os recursos reais do canal.

## Ordem de corte e retorno

1. Registrar domínio verificado pelo titular, conteúdo anterior recuperável, última revisão publicada, aliases, certificado e destinos de cada página. Uma raiz em 404 não constitui referência aceitável de restauração.
2. Validar em ambiente reservado o conteúdo gerado pelo produtor, os manuais versionados e os artefatos selecionados. Verificar rotas profundas e links externos sem sessão. No caso da CDN provar URL de arquivo, integridade e tipo de resposta. A raiz não precisa servir página HTML.
3. Liberar cada destino isoladamente apenas depois da prova de transporte e conteúdo. Preservar acessos anteriores quando válidos. Atualizar a ficha institucional por último, vinculando exemplo e versão corretos. Não anunciar o conjunto enquanto depender de um destino inválido.
4. Se a verificação falhar, retirar a indicação de disponibilidade, manter o caminho documental Git e restaurar a composição anterior comprovada quando houver. Não apontar automaticamente para o domínio de origem com erro. Uma execução nova exige evidência material de correção.

## Percurso sem publicação

Da [ficha de produto](CATALOGO.md), seguir a [referência por componente](https://github.com/Appmite/docs_site/blob/dev/ROTEIROS.md), o [protótipo do layout](https://github.com/Appmite/Appmite/blob/dev/docs/prototipos/estudio/README.md) e os [critérios de distribuição](https://github.com/Appmite/cdn/blob/dev/PROMOCAO.md). Os vínculos dão acesso ao material de revisão e não são URLs de instalação.

## Implantação institucional de 28/12/2026

O inventário inicial acima é histórico. A consulta ao GitHub Pages confirmou appmite.jcem.pro com HTTPS obrigatório, certificado aprovado e raiz em 404 antes do primeiro deploy. O fluxo pages.yml publica a saída estática desse domínio com cópias verificadas de Nexo 1.0.0. Não há mudança de DNS ou anúncio de disponibilidade da biblioteca. Os arquivos do kit são servidos na mesma origem do site. A promoção dos demais domínios permanece separada.

A [primeira publicação](https://github.com/Appmite/site/actions/runs/52314891800) entregou a página por HTTPS com status 200. O PDF, os ícones, o CSS, o mapa do site, os metadados sociais e as imagens apontadas foram conferidos na origem. O ZIP foi aberto após o download e todos os 212 hashes corresponderam ao manifesto. Uma imagem inexistente retornou 404.

## Élitro 2.0.0

O site usa /elitro/2.0.0/ para a identidade atual. Os endereços em /nexo/1.0.0/ mantêm a edição anterior. O fluxo verifica o ZIP histórico integral, incluindo o favicon anterior, além de conferir cada lote com seu manifesto. A troca do favicon na raiz acompanha a identidade atual. Para reverter a apresentação, preserve as duas rotas e altere as referências de HTML, manifesto e favicon em conjunto.
