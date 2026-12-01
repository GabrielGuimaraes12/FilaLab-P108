# FilaLab P108

Calculadora Streamlit para Otimização II. Inclui M/M/s, M/M/s/K, M/M/s/N, M/G/1 e prioridades M/M/s com serviço idêntico. O [guia de revisão](REVISAO_P108.md) reúne os recálculos das quatro listas.

## Rodar no Windows

1. Extraia o ZIP. Se precisar instalar o Python, use o instalador do Python 3 para Windows.
2. Abra a pasta extraída `FilaLab` no Explorador de Arquivos. Digite `powershell` na barra de endereços e pressione Enter.
3. Execute os comandos abaixo, um de cada vez.

```powershell
py -m pip install -r requirements.txt
py -m streamlit run app.py
```

Se o Windows reconhecer apenas o comando `python`, substitua `py` por `python`. Caso o navegador não abra sozinho, acesse `http://localhost:8501`. Para encerrar, pressione Ctrl+C no PowerShell. Para rodar os testes, use `py -m pytest -q`.

A navegação preserva os campos por modelo durante a sessão. Confira a unidade antes de digitar as taxas. Para guardar comparações, exporte o CSV antes de fechar a aba.

## Prioridades M/M/s

Selecione **Com classes de prioridade** e clique em **Calcular resultados**. Em **Como exibir L e Lq**, escolha:

- **Por classe** para obter os valores da classe k, com Lₖ = λₖWₖ e Lqₖ = λₖWqₖ.
- **Acumulado correto** para obter o número médio de clientes das classes 1 até k, somando os valores de L e Lq de cada classe.
- **Convenção dos slides do professor** quando o enunciado pedir para multiplicar a taxa acumulada Λₖ = Σᵢ≤ₖ λᵢ pelos tempos da classe k. Essa convenção produz valores diferentes das médias acumuladas corretas em geral.

W e Wq são sempre da classe k. O CSV dos resultados acompanha a visualização selecionada. A comparação de cenários usa os valores por classe.

## Abrir em um computador da faculdade

Em um aplicativo público do Streamlit Community Cloud, abra o endereço publicado no navegador. O visitante precisa de acesso à internet e ao domínio do aplicativo. Teste em janela anônima na rede da faculdade antes da prova. Confirme com o professor se é permitido usar a ferramenta e se o navegador da prova pode abrir o endereço.

## Implantação

Use um repositório GitHub com o conteúdo desta pasta na raiz, inclua o arquivo de dependências e aponte o [Streamlit Community Cloud](https://docs.streamlit.io/deploy/streamlit-community-cloud/deploy-your-app) para a branch principal e o arquivo `app.py`. Valide a URL publicada abrindo o aplicativo em janela anônima e calculando um cenário. Para um teste simples, use M/M/1, λ=3 por hora e μ=4 por hora. A calculadora deve retornar Lq=2,25 e Wq=0,75 h.
