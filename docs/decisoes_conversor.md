# Decisões de Engenharia - Conversor BDD100K

1. **Limite de 160 px para lane_lines**:
   Justificado analiticamente para evitar fragmentação excessiva de polilinhas longas, garantindo uma densidade equilibrada de caixas de delimitação para o modelo detector.

2. **Descarte de caixas menores que 8 px**:
   Remoção de ruído e caixas impossíveis de detetar ou avaliar visualmente (abaixo do limiar útil de resolução).

3. **Mapeamento de descarte por classe**:
   Registado de forma transparente no relatório estatístico de conversão.
