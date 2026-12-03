# Port Exposure Audit (`port-exposure-audit`)

Esta skill especializa o DIO Agent para conduzir uma **auditoria preventiva de
portas abertas ou em escuta** em ambientes de laboratório autorizados. Em vez de
adivinhar o estado da máquina ou despejar comandos soltos, o agente pede o
contexto e as evidências de rede primeiro, identifica exposições desnecessárias
e orienta ações preventivas seguras.

## Por que essa skill existe
Em máquinas virtuais e ambientes de laboratório, serviços de sistema, painéis ou
aplicações de teste costumam ficar ouvindo em todas as interfaces de rede sem
necessidade, aumentando a superfície de ataque.

Com esta skill, o agente segue um fluxo estruturado:
1. **Coleta de evidência e contexto antes de agir:** Confirma que o ambiente é
   de laboratório autorizado, pergunta o papel da máquina e o alcance da rede e
   solicita a saída das portas em escuta.
2. **Identificação e avaliação de risco:** Separa o que é esperado para a
   função do host do que está exposto sem necessidade (como binds em `0.0.0.0`),
   classificando **Impacto**, **Probabilidade** e **Severidade**.
3. **Ações preventivas e validação:** Orienta medidas de endurecimento
   (desabilitar serviços ociosos, restringir escuta para `127.0.0.1` e
   manter regras de firewall restritivas) e pede validação pós-ajuste.

## Estrutura da pasta
- `SKILL.md`: Roteiro de decisão, regras defensivas e formato de resposta que o agente segue.
- `README.md`: Documentação humana explicando o propósito, o fluxo e como testar a skill.

## Como testar no laboratório
1. Abra o terminal do VS Code na raiz do repositório e inicie o `hermes`.
2. Peça ao agente para avaliar se existem portas abertas desnecessariamente em
   uma VM de laboratório (por exemplo, Windows 7 ou Ubuntu).
3. Confira se o agente solicita o contexto e a saída das portas em escuta antes
   de sugerir alterações.
4. Cole a saída de portas em escuta da sua VM e observe a separação entre
   portas esperadas e desnecessárias, a avaliação de risco e as ações
   preventivas recomendadas.
