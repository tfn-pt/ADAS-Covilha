# Guia de anotação — v0 (rascunho para a equipa rever)

> Estado: **v0, proposta**. O que vem da Bíblia está marcado (B). O que é proposta nova está marcado (P) e tem de ser confirmado pela equipa antes de congelar a v1 (Dia 5).

## 1. As 8 classes (B)
| Classe | Entra | Fica de fora |
|---|---|---|
| person | pessoas / peões | ciclistas e motociclistas (rider: região a ignorar) |
| car, bus, truck | carros, autocarros, camiões | — |
| crosswalk | passadeiras pintadas | lombas e travessias sem pintura |
| lane_line | linhas de faixa, em caixas-segmento | setas, texto no chão, bordo da estrada |
| traffic_light | semáforos | demasiado pequenos (abaixo da caixa mínima) |
| traffic_sign | sinais verticais | publicidade e sinais ilegíveis |

## 2. Regras de caixa
- Caixa mínima: lado >= 8 px na imagem original (B: decisão do conversor, `MIN_BOX = 8`).
- A caixa envolve só a parte visível do objeto (P).
- Oclusão (objeto parcialmente tapado por outro) (P): anota-se se estiver visível pelo menos cerca de 30 % do objeto; abaixo disso, não se anota. **A equipa confirma este limiar.**
- Objetos cortados pelo bordo da imagem: anota-se a parte visível (P).

## 3. Rider (B)
Ciclistas e motociclistas **não são classe**: ficam como região a ignorar, não se anotam como `person`.

## 4. lane_line (B + P)
- Desenha-se em pequenos segmentos, não numa caixa gigante (B). Comprimento de segmento do conversor: 160 px (decisão pendente 160 vs 80, ver Dia 2 · Passo 8).
- Linhas gastas ou meio tapadas (P): anota-se o troço que se vê com clareza; troços que só se adivinham não se anotam.
- As marcas ficam fora do macro primário e avaliam-se à parte (AP@50) (B).

## 5. Cor do semáforo e tipo de sinal (B)
- Semáforo: vermelho, amarelo, verde ou apagado (classificador a seguir à deteção).
- Sinal: lista fechada de cerca de 12 classes, decidida antes de olhar para resultados.
- Na dúvida entre duas cores/tipos (P): marca-se como "incerto" e fica fora da avaliação da cor/tipo.

## 6. O que é risco (P — definição final por confirmar, ver "Por confirmar" da Bíblia)
Clip com objeto no corredor do veículo e a aproximar-se depressa, peão a atravessar, ou semáforo vermelho à frente.

## 7. Origem de cada caixa (B)
Cada caixa regista se é **sugerida e corrigida** ou **desenhada à mão**.
