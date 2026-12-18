<p align="center"><img src="assets/demo.gif" alt="ARA 1430 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1430 logo" width="120"></p>

# ARA 1430 — Mars Habitat Designer

**Uma cúpula, uma tripulação e água e oxigênio ISRU — dimensionados só na sua máquina.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1430/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1430 dimensiona uma cúpula de habitat pressurizada em Marte: área e volume de ar a partir do raio, necessidades líquidas de água/oxigênio/comida para tripulação × dias, quanto disso a produção ISRU cobre, a massa armazenada que ainda precisa pousar, um orçamento grosseiro de energia e o fator de dose de radiação após a blindagem de regolito.

- Corte da cúpula com arcos de blindagem, estufa e módulos ISRU
- Controles de tripulação, estadia, raio, blindagem, taxas ISRU e energia solar
- Linhas de balanço de massa e veredito em linguagem simples (pronto / parcial / lacuna)
- Gráfico de necessidades vs produção ISRU, gerado pelo código
- Interface trilíngue EN (padrão) / PT / ES com preferência salva
- CLI + local JSON API, deterministic offline demo

## Interface

![ARA 1430](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar

Sem dependências externas. Só biblioteca padrão. (Python 3, standard library only)

```bash
./bin/ara1430 demo
./bin/ara1430 design exemplo/habitat.json
./bin/ara1430 grafico assets/grafico.svg
./bin/ara1430 serve   # http://127.0.0.1:14300
make check
```

## Demo determinística

```text
ARA 1430 — Mars Habitat Designer (demo, 2026-12-18)
crew 6 · 500 days · dome r=10 m · shield 2 m
- Water: need / ISRU           12.0 t / 11.0 t
- Oxygen: need / ISRU          2.5 t / 2.5 t
- Food (all stored)            5.4 t
- Solar available / needed     80 kW / 41 kW
floor 314 m2 · volume 2094 m3 · 52.4 m2/person · ISRU coverage 92% · stored 6.4 t · power 41 kW · dose factor 26%
verdict: ready
```

## Entrada de exemplo

Veja [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Método | Rota | Descrição |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1430","porta":14300}` |
| GET | `/api/demo` | resultado da demo determinística |
| POST | `/api/design` | cálculo principal a partir de JSON |

## Testes

```bash
make check
```

Matemática do dimensionamento, intervalos de validação, determinismo da demo e do gráfico, dicionários trilíngues com chaves idênticas e os três READMEs se linkando.

## Privacidade

Local e privado: o servidor escuta só em `127.0.0.1:14300`, sem rede externa, sem CDN, sem telemetria, sem conta. Suas entradas nunca saem desta máquina.

## Limites honestos

Dimensionamento de guardanapo com taxas por pessoa declaradas (água líquida 4,0, oxigênio 0,84, comida 1,8 kg/pessoa/dia; fator de dose exp(-blindagem/1,5 m)). Não é projeto de engenharia, certificação de suporte de vida nem avaliação de segurança radiológica. Habitats reais exigem engenharia aeroespacial profissional e padrões oficiais de missão.

## Licença

MIT — Copyright (c) 2026 allyxzs. Veja [LICENSE](LICENSE).
