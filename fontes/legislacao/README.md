# Originais normativos — preservação

O catálogo JSON identifica 27 atos públicos e suas URLs oficiais. As fichas estão em [docs/referencias/legislacao](../../docs/referencias/legislacao/). Os HTMLs integrais, quando recuperados, ficam nesta pasta, **fora de /docs** para evitar servir scripts ou conteúdo externo bruto no GitHub Pages e evitar colisão de nome entre o HTML original e o HTML gerado pelo Jekyll.

Nesta etapa as URLs foram localizadas, mas o ambiente de elaboração bloqueou o download direto. Não há cópias integrais confirmadas. Execute `python scripts/coletar_legislacao.py` na raiz do repositório, em ambiente com internet. O script não faz commit nem push. Revise os arquivos e o inventário gerado antes de publicar.

O script conserva os bytes recebidos e registra data UTC, URL final, tamanho, SHA-256 e erros. A validação é preliminar: conferir completude, ato, anexos e redação consolidada. A versão histórica não deve ser confundida com norma vigente. Não copie páginas de erro nem materiais restritos. O histórico Git preserva versões anteriores.
