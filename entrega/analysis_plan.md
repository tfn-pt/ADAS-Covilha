# analysis_plan.md — RASCUNHO (congela no Dia 12 com hash)

> Escrito antes de olhar para qualquer resultado do teste. Depois de congelado, não se altera.

## Perguntas e deltas (Bíblia)
| Hipótese | Delta | Pergunta |
|---|---|---|
| H1 gap | E1 na Covilhã vs no BDD | Quanto se perde ao mudar de domínio? (perda combinada) |
| H2 adaptação | E2 - E1 | A adaptação melhora? |
| H3 pacote local | E2 - E2_ctrl | A melhoria vem das imagens locais + protocolo e não só de treinar mais? |
| H4 esquecimento | E2 no BDD - E1 no BDD | A adaptação faz esquecer o BDD? |

## Métrica primária
mAP@50:95 macro sobre classes-objeto com >=30 instâncias em >=3 vídeos. Marcas (lane_line, crosswalk) fora do macro, AP@50 à parte.
Semáforo (cor) e sinais (tipo): exatidão e F1 por classe, só com n >= 10 por classe.

## Estatística
- Unidade de análise: o vídeo (nunca a imagem nem a seed). Seeds são médias dentro do vídeo.
- Teste de sinais permutados exato por vídeo; IC t; LOVO.
- Regra de concordância: "efeito" só se p < 0,05 por vídeo E o delta macro tem o mesmo sinal. Com < 6 vídeos de teste: só descritivo. Caso contrário: "não distinguível".

## Regras operacionais
- Limiares (confiança, alertas) escolhidos só na validação. O teste corre uma única vez (eval_test.py), selado por hash + lockfile + ledger.
- Latência p50/p95: CPU, batch 1, threads fixas, 300 iterações após 30 de aquecimento.

## A decidir antes de congelar (preencher)
- Limiar de IAA considerado aceitável: ____
- Definição final de risco para os clips: ____
- Regra de inferência para n = 6/8/10 vídeos (resultado do test_coverage): ____
