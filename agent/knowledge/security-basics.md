# Fundamentos de segurança

- **Vulnerabilidade** é uma fraqueza no código, na configuração ou no processo.
- **Ameaça** é uma circunstância ou ação capaz de causar dano.
- **Risco** combina o impacto e a probabilidade de dano em um contexto específico.
- **Confidencialidade** limita o acesso a quem tem autorização. **Integridade** preserva a exatidão dos dados. **Disponibilidade** mantém recursos acessíveis quando necessários.

## Avaliação

Considere exposição, autenticação, privilégios, sensibilidade dos dados e controles existentes. Impacto alto inclui acesso indevido amplo, alteração de dados críticos ou interrupção grave. Probabilidade alta pressupõe exposição relevante e pré-condições fáceis de satisfazer. Justifique avaliações intermediárias e use Indeterminado quando a evidência não sustentar uma classificação.

## Correções comuns

- Separe dados de comandos. Em SQL, use os parâmetros aceitos pelo driver para passar valores.
- Aplique privilégio mínimo e controle de acesso no servidor.
- Reduza a exposição de serviços e mantenha dependências atualizadas.
- Proteja credenciais e omita segredos dos logs.
- Valide correções com casos esperados e inesperados, usando dados fictícios.
