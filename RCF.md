# RCF · Site institucional do AppmiteUI

Este RCF especializado está subordinado ao [RCF global da organização Appmite](https://github.com/Appmite/RCF-transversal/blob/dev/RCF.md). Sua leitura, consulta e observância são obrigatórias em toda revisão. Em conflito prevalece o global. A revisão de impacto e as adaptações nos demais repositórios atingidos são condição de conclusão. Esta especificação define o destino e os critérios de aceite. O suporte comprovado depende das evidências indicadas.

## S1. Escopo

O site apresenta a organização, a proposta de cada produto, exemplos de uso independente e conjunto e os caminhos oficiais de documentação e aquisição. Recebe a comunicação institucional prevista em [Appmite #4](https://github.com/Appmite/Appmite/issues/4). A demonstração testável continua na biblioteca, o manual versionado em docs_site e os binários em cdn.

## S2. Contrato de publicação

O alvo é GitHub Pages no domínio planejado AppmiteUI.jcem.pro. Submeter o domínio a confirmação de DNS e titularidade antes do corte. Preservar rotas anteriores e testar URL raiz, acessos diretos, base path, refresh, redirecionamentos, links e recursos sem dependência de ambiente de desenvolvimento. A raiz publicada só recebe a saída estática validada.

Cada produto deve indicar titular, propósito, limites, requisitos, disponibilidade real, uso isolado, integração opcional, demonstração e versão do manual correspondente. Exibir pacote ou download somente com destino existente e compatível. Distinguir proposta, prévia e release homologada. O conteúdo essencial e os links permanecem acessíveis sem JS.

## S3. Aceite

Para cada cartão de produto, percorrer por teclado e toque o caminho até o manual e o recurso correto. Testar endereço indisponível, rede lenta, ausência de opcionais, temas e reflow segundo G5. Bloquear link falso, chamada de instalação sem artefato, anúncio sem prova ou regressão em rota antiga. Em falha manter a publicação anterior. A atualização do site não cria release de biblioteca.

## S4. Comunicação por estado de produto

O estado anunciado decorre da evidência disponível no titular. Verificar a navegação de cada ficha na ausência de dependências opcionais. Aplicar os [contratos globais](https://github.com/Appmite/RCF-transversal/blob/dev/CONTRATOS.md) conforme a [matriz local](CATALOGO.md).

### S4.1 Estado de disponibilidade

Aplicar o [protocolo de G5](https://github.com/Appmite/RCF-transversal/blob/dev/PROTOTIPACAO.md) às fichas e aos caminhos de retorno. A [matriz de endereços](PUBLICACAO.md) separa domínio planejado, configuração observada e destino utilizável. Um anúncio precisa de prova do último estado.

### S4.2 Percurso de descoberta

Cada ficha precisa responder primeiro o que se pode fazer hoje, em qual versão e com quais requisitos. Oferecer acesso direto ao exemplo compatível no manual. Com apenas esboço, usar ação de conhecer o protótipo e informar o que é simulado antes da saída. Se o canal falhar, preservar a ficha e a referência da versão, com alternativa verificável. Não redirecionar silenciosamente para outra versão nem expor diagnóstico técnico. Provar o percurso sem autenticação, sem script, por teclado e com tema do sistema.

### S4.3 Comunicação da cobertura

Informar separadamente total planejado no [catálogo](https://github.com/Appmite/componentes/blob/dev/CATALOGO.md) e total efetivamente publicado na versão e no formato indicados. Os termos essencial, básico e avançado descrevem uso. Não implicam licença, plano comercial ou instalação cumulativa. Contabilizar cada ID uma vez e encaminhar aliases para a documentação do titular.

### S4.4 Personalização sem confusão de oferta

Apresentar apenas os dois padrões internos, cada qual com modo claro e escuro. Explicar os níveis simples, avançado e pleno como limites de edição do [contrato de temas](https://github.com/Appmite/RCF-transversal/blob/dev/TEMAS.md). Um componente essencial pode participar de uma composição plena. Uma paleta simples pode cobrir um componente avançado. Não anunciar suporte antes das provas de cada versão.

Encaminhar ao [percurso de autoria](https://github.com/Appmite/docs_site/blob/dev/AUTORIA-TEMAS.md). Qualquer outro tema é fornecido em arquivo externo separado. Não criar galeria instalável, incluir folhas de terceiros em demonstrações ou apresentar o projeto como hospedagem desses arquivos.

### S4.5 Cobertura, disponibilidade e retirada

Separar no [ciclo de publicação](https://github.com/Appmite/RCF-transversal/blob/dev/ENGENHARIA.md) o catálogo planejado, a revisão de desenho aprovada, as operações comprovadas e a versão disponível no canal. Se divulgar cobertura, indicar versão, data, ambiente, formato, numerador e denominador fixado. No catálogo atual contar 180 IDs de produto. Em seleção menor, indicar também o conjunto solicitado. Não reduzir o denominador do catálogo para ocultar perdas.

Para cada recorte manter contagens distintas de total, parcial, incompatível e ainda sem conclusão. As três primeiras são classes G3. A última é apenas ausência de verificação suficiente. Não incluir parciais no total integral nem tratar ausência de evidência como zero funcionalidades do produto. Comparação com concorrente exige mesma tarefa, versão, formato, contexto e limites publicados.

Se a combinação anunciada perder validade ou o canal recuar, suspender imediatamente a alegação e a ação de instalação afetadas. Manter acesso ao manual de origem e ao estado verificável. Restaurar a oferta somente após reconferir a versão realmente recebida. Uma atualização editorial não aprova nem publica o produto.
