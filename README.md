# Site institucional do AppmiteUI

Este repositório recebeu a responsabilidade pela apresentação pública do ecossistema. A demonstração de layout, a referência de API e os artefatos continuam nos projetos de origem, no portal e no canal de distribuição.

O site institucional usa https://appmite.jcem.pro/ e inclui a identidade Élitro. O domínio alternativo segue em estudo. A FT-035 permanece vinculada somente à parcela de apresentação pública correspondente.

Consultar o [RCF especializado](RCF.md) e a [matriz das issues e frentes de trabalho](https://github.com/Appmite/RCF-transversal/blob/dev/IMPACTO.md).

## Autoria

JeanCarloEM

## Repositório

[Appmite/site](https://github.com/Appmite/site)

## Licença

[Mozilla Public License 2.0](LICENSE)

Consulte o [catálogo](CATALOGO.md) e a [matriz de publicação](PUBLICACAO.md) antes de usar qualquer domínio como destino do produto.

## Publicação e identidade Élitro

O fluxo Pages roda em main. O site contém o desenho original e o favicon. Ele monta a saída em build/pages com a [distribuição de imagens](https://github.com/Appmite/cdn/tree/dev/public/elitro/2.0.0) e o [manual de marca](https://github.com/Appmite/docs_site/tree/dev/marca/2.0.0) nas revisões fixadas em .github/workflows/pages.yml. Somente a saída é publicada.

Para conferir localmente, com os três repositórios lado a lado nas revisões indicadas, execute `python tools/publicar.py` em uma cópia limpa e abra build/pages/index.html. A montagem usa a biblioteca padrão do Python 3.12 ou superior. Confira o manifesto, os links dos arquivos, a troca de composição com as setas e a aparência nos dois temas.

Para produzir uma nova edição, use `python tools/marca.py elitro` no Windows com Segoe UI e PyMuPDF 2.3. A geração fica em build. Atualize a versão e revise os arquivos antes de enviar o PDF ao portal e as imagens com manifesto ao canal. Preserve versões já publicadas. Atualize os hashes, os caminhos de consumo e as revisões do fluxo. Para reverter, restaure o conjunto anterior de referências e conteúdo em um novo commit.

A seção Histórico da marca mantém os downloads originais de Nexo 1.0.0, incluindo o favicon no ZIP arquivado. O comando `python tools/marca.py nexo` reproduz o desenho anterior localmente. A publicação usa os arquivos originais e verifica o hash do ZIP histórico.
