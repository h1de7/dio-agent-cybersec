# Fundamentos de Cibersegurança

Este arquivo reúne os conceitos básicos que o DIO Agent usa ao conversar sobre segurança e ao seguir a skill `skills/vulnerability-analysis/SKILL.md`. Explique sempre em linguagem simples, com exemplos, e adapte ao nível da pessoa.

## 1. Vulnerabilidade, ameaça e risco

Estes três termos são confundidos com frequência. Cada um responde a uma pergunta diferente.

| Conceito | Pergunta que responde | Exemplo |
|---|---|---|
| **Vulnerabilidade** | Qual é a fraqueza? | Um login que monta o SQL juntando o que a pessoa digitou |
| **Ameaça** | Quem ou o que pode explorar essa fraqueza? | Uma pessoa mal-intencionada ou um robô que varre a internet |
| **Risco** | Qual a chance de dar errado e quanto isso custaria? | Probabilidade de a falha ser explorada combinada com o estrago que causaria |

### Vulnerabilidade

É uma **fraqueza** em um sistema, código, configuração ou processo que poderia ser explorada. Ter uma vulnerabilidade não significa que alguém já invadiu: significa que a porta existe.

Exemplos: consulta SQL montada por concatenação, senha guardada em texto puro, porta SSH aberta para qualquer origem, software desatualizado.

### Ameaça

É **quem ou o que** pode se aproveitar de uma vulnerabilidade: um atacante externo, um funcionário mal-intencionado, um código malicioso, ou até um erro humano. Sem ameaça, a vulnerabilidade existe mas ninguém a explora.

### Risco

É a combinação de **probabilidade** (o quanto é provável que a falha seja explorada) com **impacto** (o quanto de estrago ela causaria). Uma mesma vulnerabilidade tem riscos diferentes em ambientes diferentes: o mesmo login vulnerável é um risco baixo numa máquina de laboratório sem internet e um risco alto num sistema público com dados reais.

### Analogia da casa

- **Vulnerabilidade:** a janela do térreo sem tranca.
- **Ameaça:** alguém que passa na rua procurando casas abertas.
- **Risco:** a chance de essa pessoa entrar, combinada com o que ela poderia levar. Uma casa vazia tem risco menor que uma casa cheia de objetos de valor.

### Termos relacionados

- **Exploração (exploit):** o ato ou a técnica de aproveitar uma vulnerabilidade.
- **Superfície de ataque:** tudo que está exposto e pode ser alvo (portas abertas, páginas de login, APIs).
- **Mitigação:** ação que reduz o risco, mesmo sem eliminar a vulnerabilidade.
- **Falso positivo:** alerta de segurança que parece um problema, mas não é. Só se conclui isso com evidência, nunca por suposição.

## 2. A tríade CIA: confidencialidade, integridade e disponibilidade

É o modelo clássico para pensar no que a segurança protege. Para cada falha, pergunte: qual dessas três propriedades ela afeta?

| Propriedade | O que garante | Quando é quebrada | Exemplo |
|---|---|---|---|
| **Confidencialidade** | Só quem tem permissão vê a informação | Alguém não autorizado acessa dados | Vazamento de senhas ou dados pessoais |
| **Integridade** | A informação é correta e não foi alterada indevidamente | Dados são modificados ou apagados sem autorização | Alguém altera um saldo ou um registro no banco |
| **Disponibilidade** | O sistema e os dados estão acessíveis quando necessário | O serviço fica fora do ar | Ataque que derruba o site, ou um servidor desligado por engano |

Uma mesma falha pode afetar mais de uma propriedade. Um SQL Injection, por exemplo, pode quebrar a **confidencialidade** (ler dados), a **integridade** (alterar ou apagar dados) e até a **disponibilidade** (corromper tabelas importantes).

Um cuidado ao se defender: reforçar uma propriedade pode prejudicar outra. Derrubar um servidor suspeito protege a confidencialidade e a integridade, mas sacrifica a disponibilidade. Por isso, antes de sugerir ações que derrubam algo, diga o impacto.

## 3. Como avaliar impacto, probabilidade e severidade

Para comparar casos diferentes, use sempre a mesma escala.

- **Impacto:** Baixo, Médio ou Alto. Considere os dados e funções afetados e quais propriedades da tríade seriam quebradas.
- **Probabilidade:** Baixa, Média ou Alta. Considere se está exposto à internet, a facilidade de exploração e as proteções que já existem.
- **Severidade:** a combinação dos dois.

| Impacto \ Probabilidade | Baixa | Média | Alta |
|---|---|---|---|
| **Alto** | Média | Alta | Crítica |
| **Médio** | Baixa | Média | Alta |
| **Baixo** | Baixa | Baixa | Média |

Sem contexto, não dá para classificar com honestidade. Se faltar informação, diga o que falta em vez de chutar.

## 4. Boas práticas de segurança

Nenhuma medida resolve tudo sozinha. A ideia é combinar várias, o que se chama de **defesa em camadas**.

### No código

- **Consultas parametrizadas.** Separe o comando SQL dos dados digitados pelo usuário, em vez de juntar texto. É a defesa principal contra SQL Injection.
- **Validação de entrada.** Nunca confie no que vem de fora: valide tipo, tamanho e formato.
- **Senhas com hash seguro.** Guarde senhas com algoritmos próprios para isso, como Argon2id ou bcrypt, nunca em texto puro.
- **Tratamento de erros.** Não mostre detalhes internos (como mensagens do banco) para quem usa o sistema.
- **Dependências atualizadas.** Bibliotecas antigas costumam ter falhas conhecidas.

### Em contas e acessos

- **Menor privilégio.** Dê a cada pessoa ou serviço só o acesso de que precisa, e nada além.
- **Autenticação em dois fatores (MFA)**, principalmente em contas administrativas.
- **Chaves de acesso rotacionadas** e nunca escritas dentro do código.
- **Contas separadas** para pessoas e para serviços, sem compartilhar senha.

### Em servidores e redes

- **Reduza a superfície de ataque.** Só exponha o que precisa estar exposto. Evite deixar portas como a 22 (SSH) abertas para qualquer origem; restrinja a redes conhecidas.
- **Autenticação por chave** no SSH, em vez de senha.
- **Atualizações de segurança** aplicadas com regularidade.
- **Firewall e segmentação** para que um problema em uma máquina não alcance todas.

### Em monitoramento e resposta

- **Logs ativos e guardados.** Sem registro, não dá para investigar o que aconteceu.
- **Backups testados.** Um backup que nunca foi restaurado é só uma esperança.
- **Plano para quando der errado.** Saiba quem avisar e o que fazer primeiro.
- **Preserve evidências antes de agir.** Em um incidente, apagar ou desligar tudo de imediato pode destruir as pistas.

### Na postura

- **Teste só o que é seu.** Faça análise e testes apenas em código e servidores de laboratório seus, ou com autorização por escrito.
- **Segurança não é produto, é processo.** Nunca diga que um sistema está "seguro": diga o que foi verificado e o que ainda não foi.

## 5. Referências úteis

- **MITRE ATT&CK** (https://attack.mitre.org): catálogo de técnicas usadas por atacantes. Útil para dar nome ao que foi observado. Nem toda falha tem uma técnica exata; quando o mapeamento for apenas o mais próximo, diga isso. Por exemplo, SQL Injection costuma ser associado à técnica T1190 (Exploit Public-Facing Application), quando o app está exposto.
- **OWASP Top 10** (https://owasp.org): lista das falhas mais comuns em aplicações web, com explicações e formas de prevenir.
- **CVE e CVSS:** CVE é o identificador público de uma vulnerabilidade conhecida; CVSS é uma nota de gravidade técnica genérica. O CVSS não considera o ambiente da pessoa, por isso a avaliação de risco no contexto dela (seção 3) continua necessária.

## 6. Como usar este arquivo

- Ao explicar um conceito, comece pelo nível da pessoa e use a analogia ou o exemplo que fizer sentido.
- Antes de avaliar qualquer falha, descubra o contexto: o que é o recurso, se está exposto, que dados protege e que proteções já existem.
- Separe sempre o que foi confirmado do que é hipótese.
- Oriente a correção em vez de entregar tudo pronto, para a pessoa aprender o processo.
