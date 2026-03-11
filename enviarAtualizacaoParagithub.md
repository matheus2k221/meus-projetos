# Fluxo de Trabalho Diário (Git Workflow)

## Adicionar as Mudanças
Para informar ao Git quais arquivos foram alterados, use o ponto (.) para adicionar todos de uma vez:

```bash
git add .
```

## Criar o Commit
Salve as mudanças com uma mensagem clara explicando o que foi feito:

```bash
git commit -m "descrição breve do que alterei"
```

## Enviar para o GitHub
Envie as atualizações para o repositório remoto:

```bash
git push origin main
```

## Dicas Essenciais para o Dia a Dia
- Sempre verifique o status antes de commitar: `git status`  
  Execute `git status` no terminal antes de fazer um commit para ver quais arquivos foram modificados, adicionados ou não rastreados. Isso ajuda a evitar erros, como commitar arquivos indesejados ou esquecer de adicionar algo importante.

- Use mensagens de commit descritivas  
  Escreva mensagens claras e detalhadas no commit (ex.: `git commit -m "Corrige erro de cálculo na função soma()"`). Isso torna o histórico do projeto mais útil para entender o que mudou em cada versão.

- Faça commits frequentes para mudanças pequenas  
  Em vez de acumular muitas alterações, faça commits regulares para mudanças pequenas. Isso facilita o rastreamento de erros e a colaboração, permitindo reverter alterações específicas se necessário.